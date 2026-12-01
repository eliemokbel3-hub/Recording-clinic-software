#!/usr/bin/env python3
"""loop-spawn.py — the composer's spawn builder for /execute-loop (v50.0,
plan .cursor/plans/plan-loop-skill-size-group-3.md, D16 and D17).

WHY IT EXISTS: a spawn's parameters are LOOP_* environment variables, and a
composer's `export` does not persist between its shell calls. Until this
script a composer wrote a spawn script per leg by hand, from text. Here one
command computes every variable from where it is recorded, writes the prompt
file, and starts the spawn wrapper or the peer launcher itself.

INVOCATION (the composer only — a shell with neither LOOP_ROLE nor LOOP_SEAT):

  python3 scripts/loop-spawn.py spawn --base </abs main checkout>
          --plan </abs plan> --role <role> --phase <phase> --leg <leg>
          --runkey <stage-N> --task-file </abs file> [--iso <iso-id>]
          [--resume-session <uuid>] [--pass <p> --round <n> --cap <n>]
          [--peer-mode code|plan] [--print]
          [--claude-bin </abs>] [--codex-bin </abs>]
          [--route-bin </abs> | --no-route] [--allowed-tools <list>]
          [--read-root <name>=</abs> ...] [--profile-dir </abs>]
          [--sidecar </abs>] [--oauth-token-env <NAME>]
          [--survive on|off] [--role-log-rotate leg]
  python3 scripts/loop-spawn.py render-prompt <the same flags, less --print>

WHAT IT SERVES: a `claude -p` role (executor, architect, reviewer, peer,
advisor) through `bash scripts/loop-spawn-wrapper.sh`, on any isolation mode;
and a `codex` peer through `python3 -I scripts/loop-peer-launcher.py`, on a
run with a run worktree. Every other route keeps its present text — a codex
peer on a run with no run worktree among them (the launcher refuses a peer
whose working directory holds the launcher) — and for those `render-prompt`
writes the prompt file and nothing else.

WHAT `spawn` DOES, IN ORDER:
  1. the two guards below, before an argument is read;
  2. the settings check — the records helper's `config check --context
     spawn` on --plan, the helper's own function, run in this process. Any
     result but exit 0 stops here: `spawn: refused: config: <the check's
     line>`, nothing written, nothing started;
  3. where the run lives, from the EFFECTIVE `isolation=` — never from the
     absence of a journal. `isolation=worktree`: --iso and a usable journal
     `<base>/.cursor/loops/<iso>-isolation` are required, and the working
     directory, the plan and the log root come from it; a missing or unusable
     journal is `spawn: refused: journal: <reason>` and the composer follows
     the Resume contract's recovery — a worktree run is never given the base
     checkout. `isolation=branch|none`: no journal is expected, the working
     directory is --base and the log root is `<base>/.cursor/loops`;
  4. the route, from the role's group on the settings line;
  5. every variable, each from the source the VARIABLES table names. A
     required value whose source gives nothing is `spawn: refused:
     <variable>: <reason>`. It never guesses;
  6. the prompt file (D17), written under the log root;
  7. the launch: `bash scripts/loop-spawn-wrapper.sh` or `python3 -I
     scripts/loop-peer-launcher.py`, from --base, with no argument — the
     exact-path forms the wake card gives. On a POSIX host this process is
     REPLACED by the launcher's (exec), so the launcher's pid and parent are
     what they are when it is started by hand; on a Windows host the launcher
     runs as a child and its exit code is returned — and there the builder
     finds `bash` and `python3` along PATH itself, as a shell does, because a
     Windows process start looks in the system folder first, where `bash.exe`
     is WSL's launcher: that file, or a link that leads to it, is never
     started, Git for Windows' bash beside git serves where PATH holds no
     other, and with no bash of the host at all the spawn is an environment
     failure before the prompt is written.
     Its standard output and its exit code pass through unchanged, its own
     refusals included. The builder prints nothing of its own on standard
     output.
`--print` stops after step 5: it prints each computed name with its value and
source, and the prompt file's path, and writes and starts nothing.
`render-prompt` runs steps 1 to 4, renders, writes ONLY the prompt file, and
prints its path.

THE ENVIRONMENT IT STARTS THE LAUNCHER WITH: the caller's, minus every name of
the VARIABLES table that is not `passthrough`, plus the values it computed.
Everything else passes through untouched — PATH, CLAUDE_PID, the token
variables, the helper's own LOOP_JOURNAL_* names.

THE TWO GUARDS:
  * LOOP_ROLE set and non-empty marks a spawned role's shell: ONE stderr line
    and exit 2, whatever follows the script's name. As for the bounded runner
    (scripts/loop-run-bounded.py), this is a guard against accidental use,
    not a boundary — this script is never proposed as a role's grant.
  * LOOP_SEAT set and non-empty marks a watcher takeover's shell: `spawn:
    refused: takeover: a takeover does not start a role at this version`,
    exit 2, on every subcommand — nothing is rendered, written or started.

WHAT STAYS THE COMPOSER'S, OUTSIDE THIS SCRIPT: the committed-blob check
before a launch (now over this file as well as the wrapper, its shim and the
launcher); the launch mode and the wake arm; minting a fresh leg; the resume
rules that decide WHICH folder holds a transcript and which phase label a
routed identity keeps (the builder takes --profile-dir and --phase as given).

DIAGNOSTICS: standard error only. A refusal is `REFUSE: spawn: refused:
<what>: <reason>`, exit 2 (a usage error adds an `EXPECTED:` line); an
environment failure — the helper beside this file cannot be loaded, the plan
cannot be read, the prompt file cannot be written, the launcher cannot be
started — is `ENVFAIL: spawn: <what>`, exit 3. Before the launch nothing else
exits with a code of the builder's own; after it every code is the
launcher's.

TRUST: the helper, the wrapper's shim and the launcher are the files BESIDE
this one, and --base must be the checkout that holds this file — no launcher
path is taken from an argument, the environment or the settings line.
"""
import contextlib
import importlib.util
import io
import ntpath
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

HELPER_NAME = "loop-journal.py"
WRAPPER_ARGV = ("bash", "scripts/loop-spawn-wrapper.sh")
LAUNCHER_ARGV = ("python3", "-I", "scripts/loop-peer-launcher.py")
RUNTIME_NAMES = ("cmd_config", "_rc_parse_kv_lines", "journal_log_root", "now_iso")

ROLE_REFUSAL = ("REFUSE: loop-spawn is the composer's spawn builder — LOOP_ROLE is set in this environment, "
                "which marks a spawned role's shell; nothing was written or started")
SEAT_REFUSAL = "takeover: a takeover does not start a role at this version"
HAND_ROUTE_REFUSAL = "route: a codex peer without a run worktree keeps the hand route — use render-prompt"
HEADER_REFUSAL = "task-file: carries a control header"

USAGE = ("python3 scripts/loop-spawn.py spawn|render-prompt --base </abs main checkout> --plan </abs plan> "
         "--role <role> --phase <phase> --leg <leg> --runkey <stage-N> --task-file </abs file> [--iso <iso-id>] "
         "[--resume-session <uuid>] [--pass <p> --round <n> --cap <n>] [--peer-mode code|plan] [--print] "
         "[--claude-bin </abs>] [--codex-bin </abs>] [--route-bin </abs> | --no-route] [--allowed-tools <list>] "
         "[--read-root <name>=</abs> ...] [--profile-dir </abs>] [--sidecar </abs>] [--oauth-token-env <NAME>] "
         "[--survive on|off] [--role-log-rotate leg]")

# --- the variable table (T8.1) -------------------------------------------------
# (name, class, on the wrapper's route, on the launcher's route, source). The
# name set is every LOOP_* name the wrapper, the launcher and the helper read
# from their incoming environment — the suite recomputes it from the three
# scripts' read sites and fails when this table, or the table in
# docs/integrations/cross-agent-orchestration.md, differs from it by a name.
# Classes: settings | journal | flag | policy | never | passthrough. A route
# cell is `req` (the builder refuses without it), `opt` (set only when its
# source gives a value) or empty (the name does not reach that route).
VARIABLES = (
    ("LOOP_CLAUDE_BIN", "flag", "req", "", "--claude-bin"),
    ("LOOP_CODEX_BIN", "flag", "", "req", "--codex-bin"),
    ("LOOP_CWD", "journal", "req", "req", "the journal's worktree= on a worktree run; --base otherwise"),
    ("LOOP_PROBE_LOG", "journal", "req", "req", "<log root>/<runkey>-probe.log"),
    ("LOOP_ROLE_LOG", "journal", "req", "", "<log root>/<runkey>-<role>.log"),
    ("LOOP_PEER_LOG", "journal", "", "req", "<log root>/<runkey>-peer.log"),
    ("LOOP_IDENTITY_FILE", "journal", "req", "req", "<log root>/<runkey>-<role>-<leg>.identity"),
    ("LOOP_PROMPT_FILE", "journal", "req", "req", "<log root>/<runkey>-<role>-<leg>-prompt.txt"),
    ("LOOP_SPAWN_LOCK", "journal", "req", "", "<log root>/<runkey>-spawn.lock; <log root>/<iso>-<runkey>-spawn.lock in the flat root"),
    ("LOOP_PLAN", "journal", "", "req", "the journal's plan="),
    ("LOOP_ESCAPE_ROOTS", "journal", "req", "req", "base, the journal's worktree=, each --read-root"),
    ("LOOP_RUNKEY", "flag", "req", "req", "--runkey"),
    ("LOOP_ROLE", "flag", "req", "", "--role"),
    ("LOOP_PHASE", "flag", "req", "req", "--phase"),
    ("LOOP_LEG", "flag", "req", "req", "--leg"),
    ("LOOP_ISO", "flag", "req", "req", "--iso"),
    ("LOOP_MODEL", "settings", "req", "req", "the role group's model="),
    ("LOOP_EFFORT", "settings", "opt", "opt", "the role group's effort="),
    ("LOOP_PROFILE_DIR", "settings", "opt", "", "the role group's profile_dir=; --profile-dir on a resume or a pinned leg"),
    ("LOOP_PERMS", "settings", "req", "", "perms= (absent reads scoped)"),
    ("LOOP_LIVENESS", "settings", "req", "req", "liveness= (absent reads off)"),
    ("LOOP_EDIT_SURFACE", "settings", "opt", "", "isolation=worktree and the role"),
    ("LOOP_ALLOW_PATH", "journal", "opt", "req", "the plan relative to the working directory; --sidecar"),
    ("LOOP_ROUTE_BIN", "flag", "opt", "opt", "--route-bin under router=on"),
    ("LOOP_ALLOWED_TOOLS", "flag", "opt", "", "--allowed-tools under perms=scoped"),
    ("LOOP_ADD_DIRS", "flag", "opt", "", "the paths of --read-root"),
    ("LOOP_RESUME_SESSION", "flag", "opt", "", "--resume-session"),
    ("LOOP_PASS", "flag", "opt", "req", "--pass"),
    ("LOOP_PEER_ROUND", "flag", "opt", "req", "--round"),
    ("LOOP_CAP", "flag", "opt", "req", "--cap"),
    ("LOOP_OAUTH_TOKEN_ENV", "flag", "opt", "", "--oauth-token-env"),
    ("LOOP_SURVIVE", "flag", "opt", "", "--survive"),
    ("LOOP_ROLE_LOG_ROTATE", "flag", "opt", "", "--role-log-rotate"),
    ("LOOP_NOTIFY", "policy", "req", "req", "rendered from notify= (absent or malformed reads all)"),
    ("LOOP_PROMPT", "never", "", "", "never set: the builder passes LOOP_PROMPT_FILE"),
    ("LOOP_SPAWN_ENV", "never", "", "", "never set: the wrapper's closed parameter-file check keeps its default path"),
    ("LOOP_SEAT", "never", "", "", "never set: a watcher takeover's seat nonce"),
    ("LOOP_JOURNAL_NOTICE_CMD", "passthrough", "", "", "the helper's own; untouched"),
    ("LOOP_JOURNAL_GH", "passthrough", "", "", "the helper's own; untouched"),
)
VARIABLE_INDEX = dict((row[0], row) for row in VARIABLES)
SPAWN_PARAMETERS = frozenset(row[0] for row in VARIABLES if row[1] != "passthrough")

ROLES = ("executor", "architect", "reviewer", "peer", "advisor")
ROLE_GROUP = {"executor": "executor", "architect": "executor", "reviewer": "executor", "peer": "peer", "advisor": "advisor"}
EDIT_ROLES = ("executor", "architect", "reviewer")
PEER_HEADERS = {"code": "PEER_LOOP_NONINTERACTIVE", "plan": "PEER_LOOP_NONINTERACTIVE PEER_LOOP_PLAN_REVIEW"}
HEADER_TOKENS = ("PEER_LOOP_NONINTERACTIVE", "PEER_LOOP_PLAN_REVIEW")
HEADER_WORDS = tuple(tok.encode("ascii") for tok in HEADER_TOKENS)   # as a task file's bytes hold them

VALUE_FLAGS = ("--base", "--plan", "--role", "--phase", "--leg", "--runkey", "--task-file", "--iso",
               "--resume-session", "--pass", "--round", "--cap", "--peer-mode", "--claude-bin", "--codex-bin",
               "--route-bin", "--allowed-tools", "--profile-dir", "--sidecar", "--oauth-token-env", "--survive",
               "--role-log-rotate")
REPEAT_FLAGS = ("--read-root",)
BOOL_FLAGS = ("--print", "--no-route")
REQUIRED_FLAGS = ("--base", "--plan", "--role", "--phase", "--leg", "--runkey", "--task-file")
# the flags that name a variable of ONE route: given on the other, the spawn is refused
WRAPPER_ONLY_FLAGS = (("--claude-bin", "LOOP_CLAUDE_BIN"), ("--allowed-tools", "LOOP_ALLOWED_TOOLS"),
                      ("--profile-dir", "LOOP_PROFILE_DIR"), ("--resume-session", "LOOP_RESUME_SESSION"),
                      ("--oauth-token-env", "LOOP_OAUTH_TOKEN_ENV"), ("--survive", "LOOP_SURVIVE"),
                      ("--role-log-rotate", "LOOP_ROLE_LOG_ROTATE"))
LAUNCHER_ONLY_FLAGS = (("--codex-bin", "LOOP_CODEX_BIN"),)

TOKEN_RE = re.compile(r"\A[A-Za-z0-9][A-Za-z0-9._-]*\Z")
ROOT_NAME_RE = re.compile(r"\A[a-z0-9-]+\Z")
CONFIG_LINE_RE = re.compile(r"\A([A-Za-z_][\w.-]*)=(.*)\Z")
# The journal states in which a role may be started: the states "between spawn
# and close", word for word the set the helper's delegation fold admits (its
# `does not admit a delegation fold` refusal) — a run that was paused, crashed
# or closed green and is being worked again keeps its recorded state, since
# only a close writes one. intent, merging, merged and cleaned refuse. The
# suite binds this tuple to the helper's.
JOURNAL_SPAWN_STATES = ("created", "active", "paused", "crashed/recovery-needed", "retained-green", "merge-failed")
# a recorded value that will reach a command or a prompt and holds one of these is ambiguous (Run isolation)
AMBIGUOUS_CHARS = "'\"\\$`"
TASK_FILE_CAP = 8 << 20
JOURNAL_CAP = 4 << 20

# --- the prompt's fixed text (D17) ---------------------------------------------
# ONE statement of what every spawned role is told, worded from the wake
# card's section 5 (references/c02-spawn.md) and the skill's spawn paragraph
# (loop step 1) as they stand at v49.0. It holds no value of a run or a leg:
# those follow it under THIS RUN and THIS LEG.
ROLE_FIXED_TEXT = """\
You are a spawned role of an /execute-loop run. The composer started you through the spawn builder; everything down to THE TASK is the builder's text, and the task below it is the composer's.

RULES OF EVERY SPAWNED ROLE
1. Paths. Every path below is absolute. Your working directory is the one named under THIS RUN — on a worktree run it is the run worktree, for every role, peers included: read and edit there, never in the base checkout. The log root is the one base-side folder you are given; an append to a base-side log may be denied to a scoped role, and a record that then lands in a file under your working directory's own .cursor/loops/ folder is expected, not an error to probe. A folder listed as a read-only reference root is for reading only.
2. Skill files. A spawned role does not load slash skills by itself: read the skill files named under THIS RUN and follow them.
3. Scope and settings. Your task is the text under THE TASK, and nothing beyond it. The settings rows under THIS RUN are the run's own. A peer row appears there only on a run where the executor drives the peer pass; with no peer row the composer drives every peer round, and you start no peer.
4. Turn end. Never end your turn, and never write your final message, while anything you started is still running — a child process, a shell job, or a command or subagent the harness runs in the background. A headless role may never be woken again, and its children die when its turn ends: run the command in the foreground, or wait for it in the same turn in bounded polls of at most about two minutes each, never one long call.
5. The exit. Immediately before your final message make ONE validated declaration — the command under THIS LEG, with your own count of still-live children in place of <n>; any count above 0 means keep waiting, never exit. Then your literal last output line is the handoff line: ROLE: handoff ts=<a real clock read> run=<the run key> reason=<phase-complete|composer-run|must-pause> [gate="<one line>"]
6. Granted commands. Under scoped permissions the shell commands you may run are the grant shapes listed under THIS RUN, verbatim. Run each as the plain single command its grant shows, in the grant's own spelling — a relative path where the grant has one, an absolute path only where the grant or this prompt gives one. A cd in front, a pipe, a loop, a shell variable or an environment assignment makes a different shape, which is refused: do not try variants — use the granted shape, or hand the step back once.
7. The probe log's path. It is under THIS LEG as literal text: wherever the footer at the end of this prompt says $LOOP_PROBE_LOG, type that path.
8. Timestamps. Every timestamp you write, the handoff line's included, is a real clock read — date -Iseconds, local time with its offset — never composed, rounded, future-dated or UTC. The wall clock at spawn is under THIS LEG as your anchor.
9. Commits. You never run git commit and you never advance any repository ref: the composer commits, and its snapshot of the repository fails the phase on any commit of yours, even one hidden by a reset.
10. Gates. A gate you cannot settle — a decision that is the operator's, a check that fails twice, a scope expansion, anything you are unsure of — is recorded in the plan's handoff note and in your final message, and then you END. You do not wait for an answer.
11. The brief. Your final assessment and handoff brief is written INTO the plan's Current State / Handoff Note — or into <log root>/<run key>-handoff.md when it outgrows the note — because the composer relays that file; a brief that exists only in your final message is lost.
"""

# The card's section-5 bullets (references/c02-spawn.md), each by its opening
# words, with the words of ROLE_FIXED_TEXT that state it. The suite binds
# this table to the card (ten bullets, these openings, in this order) and to
# the constant above (every phrase is there).
ROLE_INVARIANTS = (
    ("paths", "- Absolute paths:", ("Every path below is absolute", "it is the run worktree, for every role, peers included")),
    ("scope", "- The phase's task scope;", ("Your task is the text under THE TASK", "The settings rows under THIS RUN")),
    ("peer-topology", "- Peer topology:", ("the composer drives every peer round",)),
    ("exit-rules", "- The two exit rules a headless role cannot infer:",
     ("Never end your turn", "ONE validated declaration", "your literal last output line is the handoff line")),
    ("plain-shapes", "- Plain shapes:", ("the plain single command its grant shows", "do not try variants")),
    ("literal-log-path", "- The literal log path:", ("wherever the footer at the end of this prompt says $LOOP_PROBE_LOG, type that path",)),
    ("timestamps", "- Every artifact timestamp the role writes", ("is a real clock read",)),
    ("no-commit", "- The executor NEVER commits", ("You never run git commit and you never advance any repository ref",)),
    ("must-pause", "- MUST-PAUSE record-and-end:", ("is recorded in the plan's handoff note and in your final message, and then you END",)),
    ("brief", "- The operator-facing final brief is an ARTIFACT:", ("is written INTO the plan's Current State / Handoff Note",)),
)

# A peer's fixed text: the five structural invariants of /peer-loop step 2 —
# (a) the pinned review surface, (b) the not-reading-material line, (c) prose
# framing, (d) record currency, (e) the sandbox suites line — and no duty of
# an executor.
PEER_FIXED_TEXT = """\
RULES OF THIS REVIEW
(a) The review surface is pinned. What you review is the diff and the explicit file list the scope below names — on a re-review round, the current round's fix notes too — and the code they name.
(b) Not reading material. Closed historical rounds of the plan's Review Findings Log, and audit bookkeeping, are changelog prose: they are not review scope, and you do not read them as material to review.
(c) Prose framing. Where the scope carries security-shaped or grammar-quoting content — validation code, escape or symlink findings, fenced control-byte or record-grammar examples — describe each defect and its reproduction path in words, with file and line references. Never author or run a payload string, and treat quoted grammar as text under review.
(d) Record currency. Run records are current as of the round they closed in. The finishing seat writes Last-reviewed, and the currency of records the current fix leg has just refreshed is not a finding; a wrong fact or a broken locator in a record still is.
(e) Sandbox suites. A sandboxed peer does not run the suites the scope below names as not to be run — the ones that open sockets, start subprocesses, use a test client or render. The composer runs them outside the sandbox and pastes their results into the scope: review the code, not failures the sandbox made.
"""
PEER_INVARIANTS = (
    ("a", "The review surface is pinned"),
    ("b", "Not reading material"),
    ("c", "Prose framing"),
    ("d", "Record currency"),
    ("e", "Sandbox suites"),
)


# --- diagnostics -----------------------------------------------------------------

def _configure_std_streams():
    """UTF-8 + LF on this script's own text streams, at its entry point — the
    helper's guarded form (a Windows pipe is the console code page until
    Python 3.15, and would refuse the dash `--print` writes). A stream with no
    `reconfigure`, or one that refuses it, is left as the host set it."""
    for name in ("stdout", "stderr"):
        s = getattr(sys, name, None)
        if s is None or not hasattr(s, "reconfigure"):
            continue
        try:
            s.reconfigure(encoding="utf-8", newline="\n")
        except Exception:
            pass


def _stderr_line(line):
    """One line to stderr as UTF-8 bytes with LF, whatever the stream's own
    encoding and newline mode are."""
    try:
        sys.stderr.flush()
        sys.stderr.buffer.write((line + "\n").encode("utf-8", "replace"))
        sys.stderr.buffer.flush()
    except (OSError, ValueError, AttributeError):
        pass


def refuse(what, expected=None):
    """The builder's own refusal: `REFUSE: spawn: refused: <what>`, exit 2,
    nothing written, nothing started."""
    _stderr_line("REFUSE: spawn: refused: %s" % what)
    if expected:
        _stderr_line("EXPECTED: %s" % expected)
    sys.exit(2)


def envfail(what):
    """An environment failure: `ENVFAIL: spawn: <what>`, exit 3."""
    _stderr_line("ENVFAIL: spawn: %s" % what)
    sys.exit(3)


def _clean(value):
    """Does a value hold nothing that could end or split a line, an
    environment entry or an argument?"""
    return not any(ord(ch) < 0x20 or ord(ch) == 0x7f for ch in value)


def _show(value):
    return value if len(value) <= 120 else value[:120] + "..."


# --- the helper beside this file ---------------------------------------------------

def load_helper(helper_path):
    """Load the records helper by path under a module name that is not
    `__main__`, writing no bytecode beside it — the bounded runner's form."""
    saved = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec = importlib.util.spec_from_file_location("loop_journal_runtime", helper_path)
        if spec is None or spec.loader is None:
            raise ImportError("no import spec")
        rt = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(rt)
    except (Exception, SystemExit) as e:
        sys.dont_write_bytecode = saved
        envfail("%s: the records helper could not be loaded (%s: %s)"
                % (helper_path, type(e).__name__, " ".join(str(e).split())[:160]))
    sys.dont_write_bytecode = saved
    missing = [n for n in RUNTIME_NAMES if not callable(getattr(rt, n, None))]
    if missing:
        envfail("%s: the records helper lacks %s — it is not the version this script was installed with"
                % (helper_path, ", ".join(missing)))
    return rt


def config_check(rt, plan):
    """The settings check (D15), by the helper's own function: returns the
    effective settings {key: value} and the `warn:` lines. Any exit but 0 is
    refused here, before anything is rendered: one line per line the check
    gave for the stop."""
    out, err = io.StringIO(), io.StringIO()
    code = 0
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            rt.cmd_config("check", {"--plan": plan, "--context": "spawn"})
        except SystemExit as e:
            code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    lines = [l for l in out.getvalue().split("\n") if l]
    if code != 0:
        if code == 4:
            stops = [l for l in lines if l.startswith(("config: conflict: ", "config: unresolved: "))]
        else:
            stops = []
            for l in err.getvalue().split("\n"):
                for prefix in ("REFUSE: ", "ENVFAIL: "):
                    if l.startswith(prefix + "config: "):
                        stops.append(l[len(prefix):])
        if not stops:
            stops = ["config: the check exited %d and named no line" % code]
        if code == 3:
            for l in stops[:-1]:
                _stderr_line("ENVFAIL: spawn: refused: %s" % l)
            envfail("refused: %s" % stops[-1])
        for l in stops[:-1]:
            _stderr_line("REFUSE: spawn: refused: %s" % l)
        refuse(stops[-1])
    settings, warns = {}, []
    for l in lines:
        if l.startswith("warn: "):
            warns.append(l)
            continue
        m = CONFIG_LINE_RE.match(l)
        if m is None:
            continue
        value = m.group(2)
        if len(value) >= 2 and value.startswith('"') and value.endswith('"'):
            value = value[1:-1]
        settings[m.group(1)] = value
    return settings, warns


# --- the command line -------------------------------------------------------------

def parse_argv(argv):
    """(subcommand, {flag: value}, [read roots]) — every flag at most once
    (--read-root repeats), every token accounted for."""
    # a request for the usage stands where a subcommand or a flag's NAME can — never where a flag's value does
    if any(a in ("--help", "-h") for a in argv[:2]):
        sys.stdout.write("usage: %s\n" % USAGE)
        sys.exit(0)
    if not argv or argv[0] not in ("spawn", "render-prompt"):
        refuse("usage: the first argument is `spawn` or `render-prompt`", USAGE)
    sub, flags, roots, i = argv[0], {}, [], 1
    while i < len(argv):
        tok = argv[i]
        if tok in BOOL_FLAGS:
            if tok in flags:
                refuse("usage: %s is given twice" % tok, USAGE)
            flags[tok] = True
            i += 1
            continue
        if tok in VALUE_FLAGS or tok in REPEAT_FLAGS:
            if i + 1 >= len(argv):
                refuse("usage: %s takes a value" % tok, USAGE)
            value = argv[i + 1]
            if not _clean(value):
                refuse("usage: the value of %s holds a control character" % tok, USAGE)
            if tok in REPEAT_FLAGS:
                roots.append(value)
            elif tok in flags:
                refuse("usage: %s is given twice" % tok, USAGE)
            else:
                flags[tok] = value
            i += 2
            continue
        refuse("usage: unknown argument %s" % _show(repr(tok)), USAGE)
    if sub == "render-prompt" and "--print" in flags:
        refuse("usage: --print belongs to `spawn`", USAGE)
    for name in REQUIRED_FLAGS:
        if not flags.get(name):
            refuse("usage: %s is required" % name, USAGE)
    return sub, flags, roots


def _abs_flag(flags, name, what):
    value = flags[name]
    if not os.path.isabs(value):
        refuse("%s: %s must be an absolute path" % (what, name))
    return value.rstrip("/") or "/"


def _same_path(a, b):
    return os.path.normcase(os.path.realpath(a)) == os.path.normcase(os.path.realpath(b))


def _inside(path, folder):
    """`path` relative to `folder`, with forward slashes, when it lies inside
    it by resolved paths; else None."""
    real, root = os.path.realpath(path), os.path.realpath(folder)
    try:
        rel = os.path.relpath(real, root)
    except ValueError:
        return None
    if rel == os.curdir or rel == os.pardir or rel.startswith(os.pardir + os.sep) or os.path.isabs(rel):
        return None
    return rel.replace(os.sep, "/")


# --- where the run lives (D16) ----------------------------------------------------

def read_journal(rt, base, iso, plan):
    """A worktree run's journal, or a refusal. Returns (worktree, plan, log
    root) as the journal spells them."""
    path = "%s/.cursor/loops/%s-isolation" % (base, iso)
    recovery = " — a worktree run is never given the base checkout: follow the Resume contract's recovery for a journal-less worktree run"
    try:
        with open(path, "rb") as f:
            data = f.read(JOURNAL_CAP + 1)
    except FileNotFoundError:
        refuse("journal: no journal at %s%s" % (path, recovery))
    except OSError as e:
        refuse("journal: %s cannot be read (%s)%s" % (path, e.strerror or type(e).__name__, recovery))
    if len(data) > JOURNAL_CAP:
        refuse("journal: %s is larger than %d bytes%s" % (path, JOURNAL_CAP, recovery))
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        refuse("journal: %s is not UTF-8 text%s" % (path, recovery))
    # the helper's own reading of a journal: its lines as splitlines() gives them, first occurrence of a key wins
    jkv, _ = rt._rc_parse_kv_lines(text.splitlines())
    if jkv.get("iso") != iso:
        refuse("journal: %s does not record iso=%s%s" % (path, iso, recovery))
    if jkv.get("mode") != "worktree":
        refuse("journal: %s records mode=%s, not worktree" % (path, _show(jkv.get("mode", "<none>"))))
    if jkv.get("state") not in JOURNAL_SPAWN_STATES:
        refuse("journal: %s records state=%s — a role is started between a run's spawn and its close only (%s)%s"
               % (path, _show(jkv.get("state", "<none>")), " | ".join(JOURNAL_SPAWN_STATES), recovery))
    for key in ("base", "worktree", "plan"):
        value = jkv.get(key, "")
        if not value or not os.path.isabs(value) or not _clean(value) or any(ch in AMBIGUOUS_CHARS for ch in value):
            refuse("journal: %s records no usable %s= (absent, not absolute, or holding a quote, a backslash, a $ or a backtick)%s"
                   % (path, key, recovery))
    if not _same_path(jkv["base"], base):
        refuse("journal: %s records another base checkout than --base" % path)
    worktree = jkv["worktree"].rstrip("/") or "/"
    if not os.path.isdir(worktree):
        refuse("journal: the recorded worktree %s is not an existing folder%s" % (worktree, recovery))
    if _same_path(worktree, base):
        refuse("journal: the recorded worktree is the base checkout itself%s" % recovery)
    if not _same_path(jkv["plan"], plan):
        refuse("journal: --plan is not the plan the journal records (plan=%s)" % jkv["plan"])
    log_root, how = rt.journal_log_root(jkv, "%s/.cursor/loops/%s" % (base, iso))
    if how == "unusable" or any(ch in AMBIGUOUS_CHARS for ch in log_root):
        refuse("journal: %s records a log_root= that cannot be used%s" % (path, recovery))
    return worktree, jkv["plan"], log_root


# --- the prompt (D17) ---------------------------------------------------------------

def read_task(path):
    """The task file's bytes, or a refusal: a regular file, within the cap,
    holding text, whose first nonblank line is not a control header."""
    try:
        if not os.path.isfile(path):
            refuse("task-file: %s is not a regular file" % path)
        with open(path, "rb") as f:
            data = f.read(TASK_FILE_CAP + 1)
    except OSError as e:
        envfail("the task file %s cannot be read (%s)" % (path, e.strerror or type(e).__name__))
    if len(data) > TASK_FILE_CAP:
        refuse("task-file: %s is larger than %d bytes" % (path, TASK_FILE_CAP))
    if not data.strip():
        refuse("task-file: %s holds no text" % path)
    # A control header — one of the two accepted shapes, or a malformed form of
    # one (the plan token alone or first; a token with words after it) — OPENS
    # its line with a mode token. A token further along the line, or one that is
    # quoted, is prose: /peer-review calls token text that is discussed inert.
    for line in data.splitlines():
        words = line.split()
        if words:
            if words[0] in HEADER_WORDS:
                refuse(HEADER_REFUSAL)
            break
    return data


def render_role_head(c):
    """Everything of a role's prompt above the task: the fixed text, then the
    values of the run, then the values of the leg."""
    s, cwd = c["settings"], c["cwd"]
    skills = {"executor": ("execute", "review-loop"), "architect": ("execute", "review-loop"),
              "reviewer": ("review-loop", "review", "fix"), "advisor": ()}[c["role"]]
    opt_in = s.get("peer-seat") == "executor" and c["role"] in ("executor", "architect")
    if opt_in:
        skills += ("peer-loop",)
    run = ["THIS RUN",
           "- Working directory: %s" % cwd,
           "- Plan (the copy to read and to edit): %s" % c["plan"],
           "- Log root (base side): %s" % c["log_root"]]
    if skills:
        run.append("- Skill files to read: %s" % "; ".join("%s/.agents/skills/%s/SKILL.md" % (cwd, n) for n in skills))
    run.append("- Settings: %s" % _group_row(s, "executor", ("model", "effort")))
    if s.get("architect") == "on" and c["role"] in ("executor", "architect"):
        run.append("- Settings: architect=on; %s; delegation=%s — the delegation rails, and what each posture delegates: "
                   "%s/.agents/skills/execute-loop/references/s06-architect-and-advisor.md"
                   % (_group_row(s, "delegate", ("model", "effort", "subagent_type", "agent_loc")),
                      s.get("delegation", "conservative"), cwd))
    if opt_in:
        run.append("- Settings: %s; caps=%s — this run's executor drives the peer pass"
                   % (_group_row(s, "peer", ("model", "effort", "profile_dir")), s.get("caps", "")))
    if "advisor" in s and c["role"] in ("executor", "architect", "advisor"):
        run.append("- Settings: %s — the advisor's contract: %s/.agents/skills/execute-loop/references/s06-architect-and-advisor.md"
                   % (_group_row(s, "advisor", ("model", "effort", "profile_dir")), cwd))
    if c["perms"] == "bypass":
        run.append("- Permissions: bypass — run verification directly; no grant-shape restriction applies")
    elif c["grants"]:
        run.append("- Permissions: scoped — your granted shell commands are exactly these shapes: %s" % c["grants"])
    else:
        run.append("- Permissions: scoped — no command grant list was confirmed for this role")
    if c["read_roots"]:
        run.append("- Read-only reference roots: %s" % "; ".join(p for _, p in c["read_roots"]))
    leg = ["THIS LEG",
           "- Run key: %s" % c["runkey"],
           "- Role: %s" % c["role"],
           "- Phase: %s" % c["phase"],
           "- Leg: %s" % c["leg"],
           "- Probe log (literal path): %s" % c["probe_log"],
           # a command the role runs as written: the path is ONE shell argument whatever it holds (a log root may hold
           # a blank); a path of safe characters is left as it is. The run key and the role are tokens and need none.
           "- The exit declaration: python3 scripts/loop-journal.py emit VERIFY_OK --run %s --role %s --log %s children=<n>"
           % (c["runkey"], c["role"], shlex.quote(c["probe_log"])),
           "- Wall clock at spawn: %s" % c["now"]]
    return "%s\n%s\n\n%s\n\nTHE TASK (the composer's text, unchanged from here to the end of the task file)\n" % (
        ROLE_FIXED_TEXT, "\n".join(run), "\n".join(leg))


def _group_row(settings, group, keys):
    row = "%s=%s" % (group, settings.get(group, "<none>"))
    for key in keys:
        value = settings.get("%s.%s" % (group, key))
        if value is not None:
            row += " %s=%s" % (key, value)
    return row


def render_peer_head(c):
    """Everything of a peer's prompt above the scope. Its first line is the
    control header and nothing precedes it."""
    sigil = "$peer-review" if c["route"] == "launcher" or c["backend"] == "codex" else "/peer-review"
    lines = [PEER_HEADERS[c["peer_mode"]],
             "Run %s as an independent cross-family peer — the skill file is %s/.agents/skills/peer-review/SKILL.md."
             % (sigil, c["cwd"]),
             "Plan: %s" % c["plan"],
             "Append your findings as a new Round block to that plan's Review Findings Log, then exit.",
             "",
             PEER_FIXED_TEXT.rstrip("\n"),
             "",
             "THIS ROUND",
             "- Run key: %s" % c["runkey"],
             "- Working directory: %s" % c["cwd"]]
    if c.get("pass"):
        lines.append("- Peer round %s of at most %s, pass %s" % (c["round"], c["cap"], c["pass"]))
    if c["route"] == "wrapper":
        lines.append("- Probe log (literal path — wherever the footer at the end of this prompt says $LOOP_PROBE_LOG, type this path): %s"
                     % c["probe_log"])
    lines += ["", "THE SCOPE (the composer's text, unchanged from here to the end of the task file)", ""]
    return "\n".join(lines)


def render_prompt(c, task):
    head = render_peer_head(c) if c["role"] == "peer" else render_role_head(c)
    return head.encode("utf-8") + task


def write_prompt(path, data):
    """The prompt file, by a new temporary file in the same folder renamed
    into place: a link standing at the name is replaced, never written
    through."""
    tmp = "%s.tmp.%d" % (path, os.getpid())
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
    try:
        fd = os.open(tmp, flags, 0o600)
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, path)
        except BaseException:
            try:
                os.unlink(tmp)
            except OSError:
                pass
            raise
    except OSError as e:
        envfail("the prompt file %s cannot be written (%s)" % (path, e.strerror or type(e).__name__))


# --- the context and the variables ----------------------------------------------------

def build_context(rt, sub, flags, roots):
    """Steps 2 to 4: the settings, where the run lives, the route — and the
    values a prompt needs. Refuses; writes nothing."""
    here = Path(__file__).resolve().parent
    base = _abs_flag(flags, "--base", "--base")
    if not os.path.isdir(base) or not _same_path(base, str(here.parent)):
        refuse("--base: %s is not the checkout that holds this script (%s) — the builder starts the wrapper and the launcher beside itself"
               % (base, here.parent))
    plan = _abs_flag(flags, "--plan", "--plan")
    role, runkey, leg, phase = flags["--role"], flags["--runkey"], flags["--leg"], flags["--phase"]
    if role == "delegate":
        refuse("route: a delegate is started by its architect, never by the composer's builder")
    if role not in ROLES:
        refuse("LOOP_ROLE: --role must be one of %s" % " | ".join(ROLES))
    for name, value in (("--runkey", runkey), ("--leg", leg)):
        if not TOKEN_RE.match(value):
            refuse("%s: %s must be a [A-Za-z0-9._-] token — it names the leg's files"
                   % ("LOOP_RUNKEY" if name == "--runkey" else "LOOP_LEG", name))
    iso = flags.get("--iso")
    if iso is not None and not TOKEN_RE.match(iso):
        refuse("LOOP_ISO: --iso must be a [A-Za-z0-9._-] token")
    mode = flags.get("--peer-mode")
    if role == "peer":
        if mode not in PEER_HEADERS:
            refuse("usage: --peer-mode code|plan is required for a peer", USAGE)
    elif mode is not None:
        refuse("usage: --peer-mode belongs to a peer", USAGE)
    passes = [flags.get(n) for n in ("--pass", "--round", "--cap")]
    if role == "peer":
        if not all(passes):
            refuse("LOOP_PASS: a peer round carries --pass, --round and --cap, all three")
    elif any(p is not None for p in passes):
        refuse("LOOP_PASS: --pass, --round and --cap belong to a peer")

    settings, warns = config_check(rt, plan)

    isolation = settings.get("isolation")
    if isolation == "worktree":
        if iso is None:
            refuse("journal: isolation=worktree needs --iso — the run's journal is <base>/.cursor/loops/<iso>-isolation")
        cwd, plan, log_root = read_journal(rt, base, iso, plan)
    elif isolation in ("branch", "none"):
        if iso is not None and os.path.lexists("%s/.cursor/loops/%s-isolation" % (base, iso)):
            refuse("journal: the settings line reads isolation=%s and a journal exists for %s — the two disagree about where the run lives"
                   % (isolation, iso))
        cwd, log_root = base, "%s/.cursor/loops" % base
    else:
        refuse("config: isolation has no value the builder can read (%s)" % _show(repr(isolation)))
    if not os.path.isdir(log_root):
        refuse("LOOP_PROBE_LOG: the log root %s is not an existing folder" % log_root)

    group = ROLE_GROUP[role]
    backend = settings.get(group)
    if backend is None:
        refuse("LOOP_MODEL: the settings line has no %s group" % group)
    if role == "architect" and settings.get("architect") != "on":
        refuse("LOOP_ROLE: --role architect on a run whose settings line does not read architect=on")
    if backend == "claude-p":
        route = "wrapper"
    elif backend == "codex" and role == "peer":
        route = "launcher" if isolation == "worktree" else "hand"
    else:
        route = "hand"
    if sub == "spawn":
        if route == "hand" and backend == "codex" and role == "peer":
            refuse(HAND_ROUTE_REFUSAL)
        if route == "hand":
            refuse("route: the builder starts a claude -p role and a codex peer on a run with a run worktree — a %s %s keeps its present text; use render-prompt"
                   % (backend, role))

    read_roots, seen = [], set(("base", "worktree"))
    for item in roots:
        name, sep, path = item.partition("=")
        if not sep or not ROOT_NAME_RE.match(name) or name in seen:
            refuse("LOOP_ESCAPE_ROOTS: --read-root %s is not <name>=</abs path> with a new lowercase [a-z0-9-] name" % _show(repr(item)))
        if not os.path.isabs(path) or any(ch in path for ch in ";|") or (os.name != "nt" and ":" in path):
            refuse("LOOP_ESCAPE_ROOTS: --read-root %s must name an absolute path holding no ; | or (off Windows) :" % name)
        seen.add(name)
        read_roots.append((name, path.rstrip("/") or "/"))

    perms = settings.get("perms", "scoped")
    grants = flags.get("--allowed-tools")
    if route == "wrapper":
        if perms == "scoped" and grants is None:
            refuse("LOOP_ALLOWED_TOOLS: perms=scoped needs the confirmed grant list — pass --allowed-tools (an empty value says the role has none)")
        if perms == "bypass" and grants is not None:
            refuse("LOOP_ALLOWED_TOOLS: --allowed-tools on a perms=bypass run — the tier's flag is rendered instead of any grant list")

    return {"sub": sub, "base": base, "plan": plan, "cwd": cwd, "log_root": log_root, "isolation": isolation, "iso": iso,
            "role": role, "group": group, "backend": backend, "route": route, "runkey": runkey, "leg": leg, "phase": phase,
            "peer_mode": mode, "pass": flags.get("--pass"), "round": flags.get("--round"), "cap": flags.get("--cap"),
            "settings": settings, "warns": warns, "perms": perms, "grants": grants or "", "read_roots": read_roots,
            "probe_log": "%s/%s-probe.log" % (log_root, runkey),
            "prompt_file": "%s/%s-%s-%s-prompt.txt" % (log_root, runkey, role, leg),
            "now": rt.now_iso()}


def compute_variables(c, flags):
    """Step 5: [(name, value, source)] in table order, for the wrapper's or
    the launcher's route. Refuses a required value whose source gives
    nothing; writes nothing."""
    s, route, role, group = c["settings"], c["route"], c["role"], c["group"]
    log_root, runkey, leg, iso = c["log_root"], c["runkey"], c["leg"], c["iso"]
    worktree_run = c["isolation"] == "worktree"
    v = {}

    def put(name, value, source):
        if not _clean(value):
            refuse("%s: its value holds a control character" % name)
        v[name] = (value, source)

    for flag, name in (LAUNCHER_ONLY_FLAGS if route == "wrapper" else WRAPPER_ONLY_FLAGS):
        if flag in flags:
            refuse("%s: %s names no parameter of %s" % (name, flag, "the spawn wrapper" if route == "wrapper" else "the peer launcher"))

    def abs_flag(flag, name):
        if flag not in flags:
            refuse("%s: no recorded source — pass %s </abs path>" % (name, flag))
        if not os.path.isabs(flags[flag]):
            refuse("%s: %s must be an absolute path" % (name, flag))
        return flags[flag]

    if route == "wrapper":
        put("LOOP_CLAUDE_BIN", abs_flag("--claude-bin", "LOOP_CLAUDE_BIN"), "--claude-bin")
        put("LOOP_ROLE_LOG", "%s/%s-%s.log" % (log_root, runkey, role), "<log root>/<runkey>-<role>.log")
        put("LOOP_ROLE", role, "--role")
        if iso is None:
            refuse("LOOP_SPAWN_LOCK: a run with no run worktree names its lock by the run's iso-id — pass --iso")
        put("LOOP_SPAWN_LOCK", "%s/%s-spawn.lock" % (log_root, runkey) if worktree_run
            else "%s/%s-%s-spawn.lock" % (log_root, iso, runkey),
            "<log root>/<runkey>-spawn.lock" if worktree_run else "<log root>/<iso>-<runkey>-spawn.lock (the flat root)")
        put("LOOP_PERMS", c["perms"], "perms=" if "perms" in s else "perms= absent, which reads scoped")
        if c["perms"] == "scoped" and c["grants"]:
            put("LOOP_ALLOWED_TOOLS", c["grants"], "--allowed-tools")
        if c["read_roots"]:
            put("LOOP_ADD_DIRS", (";" if os.name == "nt" else ":").join(p for _, p in c["read_roots"]), "the paths of --read-root")
        resume = flags.get("--resume-session")
        group_dir = s.get(group + ".profile_dir")
        given_dir = flags.get("--profile-dir")
        if given_dir is not None and not os.path.isabs(given_dir):
            refuse("LOOP_PROFILE_DIR: --profile-dir must be an absolute path")
        if resume is not None:
            put("LOOP_RESUME_SESSION", resume, "--resume-session")
            if group_dir is not None and given_dir is None:
                refuse("LOOP_PROFILE_DIR: a resume runs on the folder that holds the transcript, never on the settings line's value — pass --profile-dir (the resume-root rule names the folder)")
            if group_dir is None and given_dir is not None:
                refuse("LOOP_PROFILE_DIR: --profile-dir on a resume of a role with no profile on the settings line — such a role passes none")
            if given_dir is not None:
                put("LOOP_PROFILE_DIR", given_dir, "--profile-dir (a resume)")
        elif given_dir is not None:
            if "--route-bin" in flags:
                refuse("LOOP_PROFILE_DIR: --profile-dir beside --route-bin on a fresh spawn — a routed spawn's fallback is the settings line's folder; a pinned leg passes --no-route")
            put("LOOP_PROFILE_DIR", given_dir, "--profile-dir (a pinned leg)")
        elif group_dir is not None:
            put("LOOP_PROFILE_DIR", group_dir, "%s.profile_dir=" % group)
        for flag, name, words in (("--oauth-token-env", "LOOP_OAUTH_TOKEN_ENV", None), ("--survive", "LOOP_SURVIVE", ("on", "off")),
                                  ("--role-log-rotate", "LOOP_ROLE_LOG_ROTATE", ("leg",))):
            if flag in flags:
                if words is not None and flags[flag] not in words:
                    refuse("%s: %s takes %s" % (name, flag, " | ".join(words)))
                put(name, flags[flag], flag)
        if worktree_run and role in EDIT_ROLES:
            put("LOOP_EDIT_SURFACE", "worktree", "isolation=worktree and --role %s" % role)
    else:
        put("LOOP_CODEX_BIN", abs_flag("--codex-bin", "LOOP_CODEX_BIN"), "--codex-bin")
        put("LOOP_PEER_LOG", "%s/%s-peer.log" % (log_root, runkey), "<log root>/<runkey>-peer.log")
        put("LOOP_PLAN", c["plan"], "the journal's plan=")

    put("LOOP_CWD", c["cwd"], "the journal's worktree=" if worktree_run else "--base (isolation=%s)" % c["isolation"])
    put("LOOP_PROBE_LOG", c["probe_log"], "<log root>/<runkey>-probe.log")
    put("LOOP_IDENTITY_FILE", "%s/%s-%s-%s.identity" % (log_root, runkey, role, leg), "<log root>/<runkey>-<role>-<leg>.identity")
    put("LOOP_PROMPT_FILE", c["prompt_file"], "<log root>/<runkey>-<role>-<leg>-prompt.txt")
    roots = ["base=%s" % c["base"]] + (["worktree=%s" % c["cwd"]] if worktree_run else []) + ["%s=%s" % nr for nr in c["read_roots"]]
    put("LOOP_ESCAPE_ROOTS", ";".join(roots), "base, the journal's worktree=, each --read-root" if worktree_run else "base, each --read-root")
    put("LOOP_RUNKEY", runkey, "--runkey")
    put("LOOP_PHASE", c["phase"], "--phase")
    put("LOOP_LEG", leg, "--leg")
    if iso is not None:
        put("LOOP_ISO", iso, "--iso")
    if s.get(group + ".model") is not None:
        put("LOOP_MODEL", s[group + ".model"], "%s.model=" % group)
    effort = s.get(group + ".effort")
    if effort is not None and effort != "inherit":
        put("LOOP_EFFORT", effort, "%s.effort=" % group)
    put("LOOP_LIVENESS", s.get("liveness", "off"), "liveness=" if "liveness" in s else "liveness= absent, which reads off")
    put("LOOP_NOTIFY", s.get("notify", "all"), "rendered from notify=")
    if role == "peer":
        root_name = "worktree" if worktree_run else "base"
        rel = _inside(c["plan"], c["cwd"])
        if rel is None:
            refuse("LOOP_ALLOW_PATH: the plan %s is not inside the peer's working directory %s" % (c["plan"], c["cwd"]))
        members, source = [rel], "the plan relative to the working directory"
        if "--sidecar" in flags:
            side = _inside(flags["--sidecar"], c["cwd"]) if os.path.isabs(flags["--sidecar"]) else None
            if side is None:
                refuse("LOOP_ALLOW_PATH: --sidecar must be an absolute path inside the peer's working directory")
            members.append(side)
            source += "; --sidecar"
        if any(";" in m for m in members):
            refuse("LOOP_ALLOW_PATH: a path holding a ; cannot be carried — the members are ;-separated")
        put("LOOP_ALLOW_PATH", ";".join("%s:%s" % (root_name, m) for m in members), source)
        put("LOOP_PASS", c["pass"], "--pass")
        put("LOOP_PEER_ROUND", c["round"], "--round")
        put("LOOP_CAP", c["cap"], "--cap")
    elif "--sidecar" in flags:
        refuse("LOOP_ALLOW_PATH: --sidecar belongs to a peer")
    router_on = s.get("router") == "on"
    if router_on:
        if ("--route-bin" in flags) == ("--no-route" in flags):
            refuse("LOOP_ROUTE_BIN: router=on needs exactly one of --route-bin </abs path> and --no-route (a pinned leg, an unrouted codex round)")
        if "--route-bin" in flags:
            put("LOOP_ROUTE_BIN", abs_flag("--route-bin", "LOOP_ROUTE_BIN"), "--route-bin (router=on)")
    elif "--route-bin" in flags or "--no-route" in flags:
        refuse("LOOP_ROUTE_BIN: --route-bin and --no-route belong to a run whose settings line reads router=on")

    cell = 2 if route == "wrapper" else 3
    out = []
    for row in VARIABLES:
        name = row[0]
        if name in v:
            if not row[cell]:
                raise AssertionError("%s computed for a route the table does not give it" % name)
            out.append((name, v[name][0], v[name][1]))
        elif row[cell] == "req":
            refuse("%s: required and its source gave no value" % name)
    return out


def launch_environment(variables):
    env = dict((k, val) for k, val in os.environ.items() if k not in SPAWN_PARAMETERS)
    env.update((name, value) for name, value, _ in variables)
    return env


# --- the launch's program on a Windows host --------------------------------------------
# By hand the wrapper's shim is started from a shell, which finds `bash` along
# PATH. A Windows process start does not: given a bare name it looks in the
# starting program's own folder, the current folder and the Windows system
# folder BEFORE PATH — and `bash.exe` in the system folder is WSL's launcher,
# not a shell of this host (PC1, T8.7; the suites met it at v45.0 and never
# take it). So on a Windows host the builder finds the program itself, as a
# shell does, and starts that file.
WSL_LAUNCHER_FOLDERS = ("system32", "sysnative", "syswow64", "windowsapps")


def _is_wsl_launcher(path, realpath):
    """Is this `bash.exe` WSL's launcher — by where it STANDS or by where it
    LEADS? The ONE test of a bash candidate, for one found on PATH and for one
    beside git. Both the path as found and the path the resolver gives for it
    are read: a link or a junction under an innocent name can lead to the
    system folder, while Sysnative and the app aliases are known by their own
    names (a resolver does not follow those). A folder name is compared as
    Windows opens it — any case, trailing dots and blanks dropped. A target
    that cannot be read is not shown to be a shell of this host. Nothing is
    run."""
    try:
        forms = (path, realpath(path))
    except (OSError, ValueError):
        return True
    return any(part.rstrip(". ") in WSL_LAUNCHER_FOLDERS
               for form in forms for part in ntpath.normcase(ntpath.dirname(form)).split("\\"))


def _windows_path_search(name, path_value, isfile, realpath):
    """(the first `name`.exe along PATH, [each WSL launcher passed over]).
    Only an absolute PATH entry is searched — never the current folder — and,
    for bash, never a file that is WSL's launcher (_is_wsl_launcher): such a
    candidate is passed over and the search goes on."""
    passed = []
    for folder in path_value.split(";"):
        folder = folder.strip().strip('"')
        if not folder or not ntpath.isabs(folder):
            continue
        for ext in (".exe", ".com"):
            cand = ntpath.join(folder, name + ext)
            if not isfile(cand):
                continue
            if name == "bash" and _is_wsl_launcher(cand, realpath):
                passed.append(cand)
                continue
            return cand, passed
    return None, passed


def launch_argv(route, path_value, windows, isfile=os.path.isfile, realpath=os.path.realpath):
    """(the launch's argument list, None) — or (None, why not). Off Windows
    it is the bare form the wake card gives, and the exec's own PATH lookup
    is a shell's. On a Windows host the program is the first one along PATH;
    for bash, never WSL's launcher nor a path that leads to it, and where
    PATH holds no other, Git for Windows' bash beside the resolved git (the
    suites' rule), judged the same way — and where there is none, no
    launch. `python3` not found along PATH is left to the host's own lookup,
    as it was. The file test and the resolver are parameters so the decision
    can be read on any host."""
    argv = list(WRAPPER_ARGV if route == "wrapper" else LAUNCHER_ARGV)
    if not windows:
        return argv, None
    found, passed = _windows_path_search(argv[0], path_value, isfile, realpath)
    if found is None and argv[0] == "bash":
        git, _ = _windows_path_search("git", path_value, isfile, realpath)
        try:
            root = None if git is None else ntpath.dirname(ntpath.dirname(realpath(git)))
        except (OSError, ValueError):
            root = None   # a git whose own target cannot be read points at no folder
        if root is not None:
            for cand in (ntpath.join(root, "bin", "bash.exe"), ntpath.join(root, "usr", "bin", "bash.exe")):
                if not isfile(cand):
                    continue
                if _is_wsl_launcher(cand, realpath):   # the same test as on PATH: a bash beside git can be a link too
                    passed.append(cand)
                    continue
                found = cand
                break
        if found is None:
            return None, ("no bash of this host: %s, and no other stands on PATH or beside a git on PATH — a Windows host "
                          "runs the wrapper's shim under Git for Windows' bash; put its folder on PATH"
                          % ("%s is WSL's launcher, or leads to it or to nothing that can be read, and is not a shell of this host"
                             % ", ".join(passed) if passed
                             else "PATH holds no bash"))
    if found is not None:
        argv[0] = found
    return argv, None


# --- the entry point ---------------------------------------------------------------

def main(argv):
    # the role guard: first, whatever follows the script's name
    if os.environ.get("LOOP_ROLE"):
        _stderr_line(ROLE_REFUSAL)
        return 2
    # the seat guard (Constraint 18): a takeover's shell gets nothing from this script
    if os.environ.get("LOOP_SEAT"):
        refuse(SEAT_REFUSAL)
    _configure_std_streams()
    sub, flags, roots = parse_argv(argv)
    rt = load_helper(str(Path(__file__).resolve().parent / HELPER_NAME))
    c = build_context(rt, sub, flags, roots)
    task_file = _abs_flag(flags, "--task-file", "task-file")
    if sub == "render-prompt":
        data = render_prompt(c, read_task(task_file))
        write_prompt(c["prompt_file"], data)
        sys.stdout.write("%s\n" % c["prompt_file"])
        return 0
    variables = compute_variables(c, flags)
    data = render_prompt(c, read_task(task_file))
    launch = WRAPPER_ARGV if c["route"] == "wrapper" else LAUNCHER_ARGV
    if "--print" in flags:
        out = ["%s=%s\t# %s: %s" % (name, value, VARIABLE_INDEX[name][1], source) for name, value, source in variables]
        removed = sorted(k for k in os.environ if k in SPAWN_PARAMETERS)
        out.append("removed: %s" % (" ".join(removed) if removed else "none"))
        out.append("prompt-file: %s (%d bytes; not written under --print)" % (c["prompt_file"], len(data)))
        out.append("launch: %s — from %s (not started under --print)" % (" ".join(launch), c["base"]))
        out += c["warns"]
        sys.stdout.write("".join(l + "\n" for l in out))
        return 0
    env = launch_environment(variables)
    started, problem = launch_argv(c["route"], env.get("PATH", ""), os.name == "nt")
    if started is None:
        envfail("%s could not be started from %s (%s)" % (" ".join(launch), c["base"], problem))
    write_prompt(c["prompt_file"], data)
    try:
        os.chdir(c["base"])
        sys.stdout.flush()
        sys.stderr.flush()
        if os.name == "posix":
            os.execvpe(started[0], started, env)
        return subprocess.call(started, env=env)
    except OSError as e:
        envfail("%s could not be started from %s (%s)" % (" ".join(launch), c["base"], e.strerror or type(e).__name__))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
