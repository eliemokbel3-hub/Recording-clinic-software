#!/usr/bin/env python3
"""loop-setup.py — the setup commands of /execute-loop (v50.0, plan
.cursor/plans/plan-loop-skill-size-group-3.md, D18).

WHY IT EXISTS: six entries of a loop host were added by hand, from text — three
permission lines of a Claude Code composer (the bounded runner's, the spawn
builder's, the watcher script's), the `SessionStart` rehydrate hook, the
watcher's start line and its service. Here each is one command to copy and
paste, and `list` says which of them this host has. A seventh entry came with
the start script (plan .cursor/plans/plan-loop-fast-start.md, D12): its
permission line, `start-permission`, beside the other three.

INVOCATION (the composer or the operator — never a spawned role):

  python3 scripts/loop-setup.py list --base </abs main checkout>
          [--state-dir </abs dir>]
  python3 scripts/loop-setup.py add runner-permission|builder-permission|
          watcher-permission|start-permission|hook --base </abs main checkout>
  python3 scripts/loop-setup.py watcher-line --base </abs main checkout>
          [--state-dir </abs dir>] [--profile-dir </abs> ...] [--exec </abs> ...]
  python3 scripts/loop-setup.py watcher-service --base </abs main checkout>
          [--install]

WHAT IT WRITES AND STARTS: nothing, except
  * `add` — ONE file, the per-machine `<base>/.claude/settings.local.json`;
  * `watcher-service` (v50.3) — with `--install`, ONE file, the template unit
    `loop-watchdog@.service` under the systemd user folder
    (`$XDG_CONFIG_HOME/systemd/user`, else `~/.config/systemd/user`), created
    when it does not exist; and, with or without the flag, the `systemctl
    --user` calls that enable and start THIS checkout's instance of it (with
    `--install`, also the one that stops and disables the old single unit).
`list` and `watcher-line` only print; `list` asks `systemctl --user
is-active` of this checkout's instance — and, where a file of the old single
unit's name is there, `is-enabled` and `is-active` of that unit — and changes
nothing. No subcommand runs `watch` itself.

`list` prints one row per entry — `<name>: <status>[ (<detail>)] — <command>`:
its name; `present`, `missing` or `not-applicable` on this host; and the
command that adds it, with this host's real paths: the checkout by its real
path, and that checkout's own copy of this script.
  * A permission entry is `present` when the `permissions.allow` array of
    `<base>/.claude/settings.json` or of `<base>/.claude/settings.local.json`
    holds its line, the same line spelled with a blank before the `*`, or a
    rule that covers it (`Bash`, `Bash(*)`, `Bash(python3:*)`,
    `Bash(python3 *)`). `runner-permission` is `not-applicable` on a host
    that makes no runner call: a Windows host, and a host with no
    `claude-switch-route` on PATH.
  * `hook` is `present` when `hooks.SessionStart` of either file holds an
    entry with the matcher `compact|resume` and the command hook
    `bash .claude/hooks/loop-rehydrate.sh --session`.
  * `watcher-line` is `present` when the watcher script beside this one
    reads its own heartbeat for this base as fresh (its `heartbeat_line` —
    the one reader). The row's command is the start command ITSELF — the
    line `watcher-line` prints — for the operator to run outside any agent
    session, on a host with no service (macOS, Windows) or by choice;
    `list` starts nothing. THE STATE FOLDER: the heartbeat is read in the
    watcher's default folder — or, with `--state-dir <dir>`, in that one,
    for a watcher the operator started with a folder of its own, and the
    start command then carries `--state-dir <dir>` (the watcher's own
    `watcher:` line prints this `list` command with the folder it read
    when that is not the default). `watcher-line` takes the flag the same
    way. The service is not touched by it: its template names no folder,
    and an instance writes the default one.
  * `watcher-service` reports the service AS IT IS: `present` when the
    template unit is this script's and systemd reads this checkout's
    instance `active`; `missing` otherwise, the detail saying which — no
    template on this computer, a file at its path that is not this
    script's, the instance and systemd's word for it (`inactive`, `failed`,
    …; `unknown` when `systemctl` could not be asked), the old single unit
    while systemd still reads it enabled or running (its file, left in
    place once it is stopped and disabled, is then not mentioned) — with
    the words `it is THIS checkout's watcher` when that unit's own
    `ExecStart=` line names this checkout after `--base`: such a unit
    starts the checkout's own watcher script, so after an update it writes
    a fresh heartbeat and nothing but this row says it is still the old
    unit. `not-applicable` in TWO cases, whose commands differ: on a host
    without systemd the row's command is still `watcher-service --base
    <M>`, which there prints one line with the start command and does
    nothing else; for a checkout whose path no instance can carry (a `$`,
    a unit name over 255 characters) — asked FIRST, with a template or
    with none — the row's command is the start command itself, as
    `watcher-line`'s is, so no install is offered that the command could
    only refuse. Otherwise the row's command is `watcher-service` for
    where the host stands: with `--install` while no template is there,
    and while the old unit is this checkout's watcher and still does
    something — stopping and disabling it is the operator's yes, and that
    form does it before the instance is started.
A settings file that cannot be read is no hit, and the row names it. On a
host whose Python cannot open a file without following a link (Windows) the
five `add` rows give the text to add by hand in place of a command.
THE SHELL A PRINTED COMMAND IS FOR: bash, on every host — each path is one
word in that shell's own quoting (`shell_word`), and so are the start line
`watcher-line` prints and the hints a refusal gives. On a Windows host that
shell is Git for Windows' bash (Git Bash), and the detail of `list`'s two
watcher rows ends `paste into Git for Windows' bash (Git Bash)`: cmd.exe
and PowerShell do not read quotes as bash does.

`add` (the contract of the inline add command it replaced, as changed by plan
.cursor/plans/plan-loop-fast-start.md, D2 — PRESENT FIRST and THE ONE GRANT
THAT REFUSES are that plan's):
  * PRESENT FIRST: an entry that is already in force by `list`'s own rule — a
    permission entry's line, its blank spelling or a covering rule in either
    settings file; the hook's entry in either — is answered `<entry>: already
    present`, exit 0, BEFORE every check below, whatever else is true of the
    checkout or of the host. Nothing is written. The read is `list`'s: it
    follows a link, and a settings file it cannot read is no hit. The line
    says where the entry is in force unless that is its own line in
    `.claude/settings.local.json`: `hook: already present
    (.claude/settings.json)`, `runner-permission: already present
    (.claude/settings.json: Bash(python3:*))`. The SAME rule judges the two
    reads the write makes afterwards — the hook's read of the tracked file,
    and the read of the local file that is about to be changed: one of them
    that succeeds where the first read failed (a file caught mid-rewrite)
    and finds the entry in force is `already present` too, by the same
    line, and nothing is written.
  * WHERE IT RUNS: a host whose Python has no O_NOFOLLOW or no O_NONBLOCK gets
    ONE refusal for every call that would write, before anything is read
    for the write — a missing flag is never treated as zero — and that line
    carries the text to add by hand: the value, its key and the file, as
    `list` prints them.
  * WHOSE FILE IT IS: --base is its own real path, is not the home directory
    (whose `.claude` holds the user-level settings), holds this copy of the
    script, and is the MAIN checkout of its repository; the CALLER stands in
    that checkout — `git rev-parse --show-toplevel` in the folder the
    command is run in is --base (a subfolder passes; a session in a worktree,
    or a shell in no checkout, does not write the main checkout's file,
    whichever copy it runs); git does not track
    `.claude/settings.local.json` and does ignore it.
  * THE ONE GRANT THAT REFUSES: the caller's OWN. A composer that is itself
    away writes no settings line — nobody is present to confirm it. The test
    is a positive match, made when CLAUDE_CODE_SESSION_ID is set and
    `<base>/.cursor/loops` exists: the calling session's id is the
    `session=` of a run's composer identity record (the watcher script's
    `composed_by`, its own reader), AND the records helper's `away census`
    (its own function) does not read that run's policy log `absent` or
    `ended` — `bound` is this session's own bound grant, and a log the
    census cannot read or cannot decide (`unreadable`, `malformed`,
    `wrong-identity`) is one that cannot be ruled out. EVERY run whose
    record names the session is tested — the run it is working on and any
    earlier one alike — and the refusal names each run that refuses and
    says to end the grant with "back". The grant of a run the caller does
    NOT compose, bound or unreadable, refuses nothing (once the caller
    composes any run the census reads every log of the checkout; only the
    refusal is limited to the caller's runs), and a caller with no session
    id — the operator's own shell — is never refused by this test (so, like
    the two guards below, it stops accidental use and is no boundary: a
    session that clears the variable is not stopped by it). Where a session
    id IS set and the identity records cannot be read at all (no watcher
    script beside this one; a loops folder that cannot be looked at, that
    cannot be listed, or whose listed records cannot be looked up in it —
    only a folder that is NOT THERE means no run has a record, and only a
    record that IS reached and cannot be read, or names another session, is
    no match), or the census cannot be read for a run this session
    composes, nothing is written.
    WHAT THE TEST DOES NOT SEE — there the skill's own rule binds (nothing is
    asked or written under a composer's own bound grant): a composer with no
    identity record, or whose record reads `session=none` (a host that
    exposes no session id); a composer still at release work after its run's
    final close retired the record; a resumed session that has not rewritten
    its identity; a grant this session holds in another checkout.
  * THE DESTINATION IS THE FILE IT IS NAMED AS: `<base>/.claude` is a real
    directory; the file is opened without following a link and without
    blocking, and the open descriptor is checked before anything is read from
    it — a regular file with exactly one link. Only a path that does not
    exist counts as an empty object.
  * THE SHAPE: UTF-8, a JSON object in which no object repeats a key. For a
    permission entry `permissions` is absent or an object and
    `permissions.allow` absent or an array; the entry is ONE exact string,
    appended. For the hook `hooks` is absent or an object and
    `hooks.SessionStart` absent or an array; the entry is ONE object,
    appended — and an entry with that matcher and command already in either
    settings file means nothing is written (PRESENT FIRST); where the local
    file does not hold it, a tracked `settings.json` that cannot be read
    leaves that unknown, and is refused.
  * THE CHANGE: the whole object is serialised (two-space indentation,
    non-ASCII text kept) BEFORE any temporary file exists — a value that
    cannot be written back (a lone surrogate in a string; `NaN` or a float
    that overflows) is refused, never altered or dropped; the bytes go to a
    new temporary file in the same folder, with the old file's mode, which
    is renamed over the path: a replacement, never a write in place. Key
    order and every other value are kept.
  * ITS OWN READ-BACK: the path is re-read the same way; the parsed object
    must equal what was written and hold the entry exactly once.
  * TWO FAILURE LINES, AND NOTHING ELSE: every failure — a refused state, a
    filesystem error, any other exception — ends with exit 3 and ONE stderr
    line, never a traceback: `<entry>: not written: <reason>` before the
    rename (the settings file untouched, the temporary file removed — or
    named on the line when it cannot be), `<entry>: written but not
    verified: <reason>` after it. No restore and no delete of the settings
    file, ever.
  * WHAT IT CANNOT PROMISE: the checks and the rename are not one atomic
    step, so a file another process swaps in between them is replaced by
    the new content.
On success it prints `<entry>: added`, or the `already present` line of
PRESENT FIRST, exit 0.

`watcher-line` prints the watcher's start command; `--profile-dir` and
`--exec` are the watcher's own flags, passed on as given.

`watcher-service` (v50.3, plan .cursor/plans/plan-loop-fast-start.md, D4 —
Linux with systemd; it replaces `watcher-unit`, whose single unit this script
no longer writes):
  * WHAT THE SERVICE IS: ONE template unit for the computer, ONE instance per
    repository — `loop-watchdog@<the main checkout's path, as systemd-escape
    --path writes it>.service` — which runs THAT checkout's own
    `scripts/loop-watchdog.py watch --base <that checkout>
    --exit-on-script-change`. The template's text is the same for every
    repository of the host. It passes no profile folder and no `claude`
    program, so the service's watcher notifies and takes no run over. It
    restarts the watcher after any exit but exit 2, 30 seconds later: the
    watcher ends itself between rounds when its script file changes, and
    the manager starts it again on the new one. An instance runs whatever
    copy of the watcher script its main checkout holds.
  * ONE YES PER COMPUTER — THE TWO FORMS. With `--install` (the operator's
    yes, given in that session): the template is written if it is absent and
    the user manager reloaded; an old single unit `loop-watchdog.service`, if
    a file of that name is there, is stopped and disabled (`systemctl --user
    disable --now`) and its file left in place; this checkout's instance is
    enabled and started; and it is read back. WITHOUT the flag the command
    starts this checkout's instance ONLY when the template is already there
    — the template's presence is the record of the yes, and removing the
    file withdraws it; with no template it refuses and names the `--install`
    form. Without the flag an old single unit that systemd still reads
    enabled or running (or cannot be asked about) is reported and left as it
    is; one that is stopped and disabled is not mentioned.
  * WHO MAY RUN IT: `add`'s two tests, shared — WHOSE FILE IT IS (--base is
    the main checkout, by its real path, holding this copy of the script,
    and the caller's shell stands in it) and THE ONE GRANT THAT REFUSES (a
    composer that is itself away installs and starts no service, with or
    without the flag) — and THE TWO GUARDS below.
  * WHAT IT PRINTS: one stdout line for each thing it did, as it is done,
    each beginning `watcher-service: ` — `template written (<file>)` |
    `template present (<file>)` | `template present (<file>), written at
    template <n> where this script writes template <m> — left as it is`;
    `old unit loop-watchdog.service stopped and disabled (<file> left in
    place)` | `old unit … is still enabled or running (<file>) and was left
    as it is — …`;
    `instance <name> enabled and started`; `instance active — heartbeat
    fresh (<n> s)`; `to stop and disable this instance later (this script
    never does): systemctl --user disable --now <name>` — after a start
    that verified, the instance's name as ONE literal shell word
    (`shell_word`: in quotes wherever it needs them); and, where the user's services stop at logout, `linger
    is off — …: loginctl enable-linger <user>` (the command is printed, never
    run; `linger could not be read (loginctl) — …` when it cannot be asked).
    Exit 0 only when the instance reads `active` AND the watcher's own
    reading of this checkout's heartbeat is fresh (waited for, up to ten
    seconds) AND THE INSTANCE WROTE IT: the heartbeat's `pid=` is the
    instance's main process as systemd reports it (`systemctl --user show
    --property=MainPID`, asked once) or a process that one started. A fresh
    heartbeat another process wrote — the old unit's watcher, stopped a
    moment ago by this very call; a watcher started by hand — verifies
    nothing, and with only that through the wait the command ends `started
    but not verified`. An instance that was already running verifies at
    once by its own heartbeat.
  * EVERY OTHER CASE is ONE stderr line and exit 3, nothing after it done —
    `watcher-service: not started: <reason>`: either shared test's reason;
    a checkout whose path no instance can carry (a `$`, or a unit name over
    255 characters — `--base` is normalised first, on every subcommand, so
    a `.` or `..` component in it is resolved and is no refusal: `<M>/.` is
    `<M>`, and the instance is `<M>`'s); no watcher script in the
    checkout; no `systemctl` on PATH; a file at the template's path that is
    not this script's — a link, a file with other bytes under this script's
    mark at ITS OWN template number, anything without the mark: never
    replaced, never started from; no template and no `--install`; no
    `/usr/bin/env`, which the template starts python3 through; a `systemctl`
    call that failed, with what it said; any other failure, named with the
    step it came at. And `watcher-service: started but not verified:
    <reason>` when the instance was started and does not read `active` with
    a fresh heartbeat. A template whose first line is this script's mark
    with ANOTHER template number was written by this script at another
    version: it is left as it is and the instance is started from it.
  * ON A HOST WITHOUT SYSTEMD: one stdout line, `watcher-service:
    not-applicable: this host has no systemd — start the watcher by hand,
    outside any agent session: <the start line>`, exit 0, nothing written
    and nothing run.
  * WHAT IT DOES NOT DO: it never deletes or rewrites a file it did not
    write, and never rewrites one it did; it runs no `loginctl
    enable-linger`; it does not stop or disable an instance — withdrawing
    one is the operator's: `systemctl --user disable --now <instance>`,
    the command WHAT IT PRINTS names. The instance's name is ONE literal
    shell word there, which is why it is copied from the printed line and
    not typed: a name that holds backslashes (a `-` in a folder's name is
    `\\x2d`) is printed in quotes, since a shell takes them away from a
    bare word and the command then names another unit and reports nothing. The operator's
    too is the instance of a checkout that was moved or deleted (that instance
    ends itself when its script is gone, and exit 2 keeps the manager from
    starting it again). READ LIVE ONCE: the suite drives a stand-in
    `systemctl`. On one Linux host (2026-11-23, after v50.3 was released —
    plan .cursor/plans/plan-loop-fast-start.md, T5.4) a real instance was
    installed for a checkout whose path holds a blank and a `-`: systemd put
    `%f` into the command line as ONE argument, the heartbeat's `pid=` was
    the unit's main process, and the instance ended itself and was started
    again when its script changed. No other host has been read.

THE TWO GUARDS:
  * LOOP_ROLE set and non-empty marks a spawned role's shell: ONE stderr line
    and exit 2, whatever follows the script's name. A guard against
    accidental use, not a boundary — this script is never proposed as a
    role's grant.
  * LOOP_SEAT set and non-empty marks a watcher takeover's shell: `setup:
    refused: takeover: …`, exit 2, on every subcommand.

DIAGNOSTICS: standard error only. A usage error is `REFUSE: setup: refused:
<reason>` with an `EXPECTED:` line, exit 2; an entry that could not be
written is its own `<entry>: not written: …` line, exit 3; a service that
was not started, or was started and could not be read back, is its own
`watcher-service: not started: …` / `… started but not verified: …` line,
exit 3.
"""
import contextlib
import copy
import errno
import importlib.util
import io
import json
import os
import re
import shlex
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HELPER_NAME = "loop-journal.py"
WATCHER_NAME = "loop-watchdog.py"
SETTINGS_NAMES = ("settings.json", "settings.local.json")
READ_CAP = 4 << 20

# --- the watcher service (plan-loop-fast-start D4): ONE template unit, one instance per repository ---
TEMPLATE_NAME = "loop-watchdog@.service"
INSTANCE_NAME = "loop-watchdog@%s.service"
OLD_UNIT_NAME = "loop-watchdog.service"     # the single unit of v48.0 to v50.2 (`watcher-unit --install` wrote it from v50.0): never written now
TEMPLATE_VERSION = 1                        # raised whenever the template's text changes
TEMPLATE_MARK = "# execute-loop watcher: the systemd user TEMPLATE unit, written by scripts/loop-setup.py watcher-service (template %d)."
TEMPLATE_MARK_RE = re.compile(r"\A# execute-loop watcher: the systemd user TEMPLATE unit, written by scripts/loop-setup\.py "
                              r"watcher-service \(template ([0-9]{1,6})\)\.\Z")
SERVICE_ENV = "/usr/bin/env"                # what the template starts python3 through
SERVICE_EXIT_FLAG = "--exit-on-script-change"   # the watcher's own flag for its unit (its EXIT_ON_CHANGE_FLAG; the suite holds the two equal)
SERVICE_RESTART_S = 30                      # the template's RestartSec=
UNIT_NAME_MAX = 255                         # systemd's own limit on a unit's name
HEARTBEAT_TRIES = 40                        # the read-back waits this many times ...
HEARTBEAT_WAIT_S = 0.25                     # ... this long for the new instance's first heartbeat

ROLE_REFUSAL = ("REFUSE: loop-setup is the composer's and the operator's setup tool — LOOP_ROLE is set in this environment, "
                "which marks a spawned role's shell; nothing was read or written")
SEAT_REFUSAL = "takeover: a takeover's shell changes no setup entry at this version"

USAGE = ("python3 scripts/loop-setup.py list --base </abs main checkout> [--state-dir </abs dir>] | "
         "add runner-permission|builder-permission|watcher-permission|start-permission|hook --base </abs main checkout> | "
         "watcher-line --base </abs main checkout> [--state-dir </abs dir>] [--profile-dir </abs> ...] [--exec </abs> ...] | "
         "watcher-service --base </abs main checkout> [--install]")

# (entry, the ONE exact string `add` appends to permissions.allow, the script the line allows)
PERMISSIONS = (
    ("runner-permission", "Bash(python3 scripts/loop-run-bounded.py:*)", "the bounded runner"),
    ("builder-permission", "Bash(python3 scripts/loop-spawn.py:*)", "the spawn builder"),
    ("watcher-permission", "Bash(python3 scripts/loop-watchdog.py:*)", "the watcher script"),
    # plan-loop-fast-start D12: the start script's line — the composer's set-up call at every start; like the three above
    # it is composer-only (the script refuses under LOOP_ROLE and LOOP_SEAT) and is never proposed as a role's grant
    ("start-permission", "Bash(python3 scripts/loop-start.py:*)", "the start script"),
)
PERMISSION_RULE = dict((row[0], row[1]) for row in PERMISSIONS)
COVERING_RULES = ("Bash", "Bash(*)", "Bash(python3:*)", "Bash(python3 *)")
HOOK_MATCHER = "compact|resume"
HOOK_COMMAND = "bash .claude/hooks/loop-rehydrate.sh --session"
ADD_ENTRIES = tuple(row[0] for row in PERMISSIONS) + ("hook",)
ROUTER_COMMAND = "claude-switch-route"
# the variable an agent session's id is in — the one the watcher script writes an identity record's `session=` from
SESSION_VARIABLE = "CLAUDE_CODE_SESSION_ID"

# flags per subcommand: one value, repeatable, boolean
GRAMMAR = {
    "list": (("--base", "--state-dir"), (), ()),
    "add": (("--base",), (), ()),
    "watcher-line": (("--base", "--state-dir"), ("--profile-dir", "--exec"), ()),
    "watcher-service": (("--base",), (), ("--install",)),
}
GIT_PLACE_NAMES = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY",
                   "GIT_NAMESPACE", "GIT_PREFIX")
SYSTEMD_NAME_PLAIN = frozenset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:_.")


def _configure_std_streams():
    """UTF-8 + LF on this script's own text streams (a Windows pipe is the
    console code page otherwise, and would refuse the dash `list` writes)."""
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


def _out(lines):
    sys.stdout.write("".join(l + "\n" for l in lines))
    sys.stdout.flush()


def refuse(what):
    """A usage error: `REFUSE: setup: refused: <what>`, exit 2, nothing read
    past the command line and nothing written."""
    _stderr_line("REFUSE: setup: refused: %s" % what)
    _stderr_line("EXPECTED: %s" % USAGE)
    sys.exit(2)


def _clean(value):
    return not any(ord(ch) < 0x20 or ord(ch) == 0x7f for ch in value)


def _same(a, b):
    return os.path.normcase(os.path.realpath(a)) == os.path.normcase(os.path.realpath(b))


PASTE_SHELL = "paste into Git for Windows' bash (Git Bash)"


def shell_word(value, windows=(os.name == "nt")):
    """A value as ONE word of a command the operator pastes into bash: that
    shell's own quoting, on every host. On a Windows host the shell is Git for
    Windows' bash (Git Bash) — the one such a host already runs the spawn
    wrapper's shim under — and `list` names it there (`paste_detail`). The
    rule does not differ by host, so `windows` changes nothing: it stays so
    that a Windows host's rendering can be asked for by name, on any host,
    and held to the same words. What a Windows program start encodes its
    argument list with (list2cmdline) is no shell's quoting — it leaves `&`,
    `%`, `$`, `;` and an apostrophe bare — and is not used."""
    return shlex.quote(value)


def paste_detail(detail, windows=(os.name == "nt")):
    """The detail of a `list` row whose command is one to paste: on a Windows
    host it ends with the shell the command is quoted for; on any other host
    it is the detail as given."""
    if not windows:
        return detail
    return "%s; %s" % (detail, PASTE_SHELL) if detail else PASTE_SHELL


# --- the command line -------------------------------------------------------------

def parse_argv(argv):
    # the usage is printed only where a subcommand or the first flag's name stands — never for a flag's value
    if (argv[:1] in (["--help"], ["-h"])) or (argv[:1] and argv[0] in GRAMMAR and argv[1:2] in (["--help"], ["-h"])):
        sys.stdout.write(__doc__)
        sys.exit(0)
    if not argv or argv[0] not in GRAMMAR:
        refuse("the first word is one of list, add, watcher-line, watcher-service")
    sub, rest = argv[0], list(argv[1:])
    entry = None
    if sub == "add":
        if not rest or rest[0] not in ADD_ENTRIES:
            refuse("add takes one entry: %s" % ", ".join(ADD_ENTRIES))
        entry, rest = rest[0], rest[1:]
    single, multi, boolean = GRAMMAR[sub]
    flags = {}
    i = 0
    while i < len(rest):
        tok = rest[i]
        if tok in boolean:
            if tok in flags:
                refuse("%s is given twice" % tok)
            flags[tok] = True
            i += 1
            continue
        if tok not in single and tok not in multi:
            refuse("%s takes no %r" % (sub, tok[:60]))
        if i + 1 >= len(rest):
            refuse("%s needs a value" % tok)
        value = rest[i + 1]
        if not value or not _clean(value):
            refuse("%s is empty or holds a control character" % tok)
        if tok in single:
            if tok in flags:
                refuse("%s is given twice" % tok)
            flags[tok] = value
        else:
            flags.setdefault(tok, []).append(value)
        i += 2
    if "--base" not in flags:
        refuse("--base </abs main checkout> is required")
    for tok in ("--base", "--state-dir") + multi:
        for value in (flags.get(tok, []) if tok in multi else [flags[tok]] if tok in flags else []):
            if not os.path.isabs(value):
                refuse("%s must be an absolute path" % tok)
    base = os.path.normpath(flags["--base"])
    if not os.path.isdir(base):
        refuse("--base %s is not a directory" % base)
    flags["--base"] = base
    if "--state-dir" in flags:
        flags["--state-dir"] = os.path.normpath(flags["--state-dir"])       # it need not exist: the watcher creates its folder
    return sub, entry, flags


# --- reading a settings file (list; the hook's look at the tracked file) ----------

def read_settings(path):
    """(object, None) | (None, problem) | (None, None) for a path that does
    not exist. A read for `list`: it follows a link, never blocks on a special
    file, and reads at most READ_CAP bytes."""
    try:
        fd = os.open(path, os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_BINARY", 0))
    except FileNotFoundError:
        return None, None
    except OSError:
        return None, "could not be opened"
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode):
            return None, "is not a regular file"
        if st.st_size > READ_CAP:
            return None, "is larger than this script reads"
        with os.fdopen(fd, "rb") as fh:
            fd = None
            raw = fh.read(READ_CAP + 1)
    except OSError:
        return None, "could not be read"
    finally:
        if fd is not None:
            os.close(fd)
    try:
        obj = json.loads(raw.decode("utf-8"))
    except (ValueError, RecursionError):
        return None, "is not valid JSON"
    if not isinstance(obj, dict):
        return None, "is not a JSON object"
    return obj, None


def permission_hit(obj, rule):
    """The element of `permissions.allow` that allows the rule's command, or
    None: the rule, the rule spelled with a blank before `*`, or a covering
    rule."""
    perms = obj.get("permissions")
    allow = perms.get("allow") if isinstance(perms, dict) else None
    if not isinstance(allow, list):
        return None
    for accepted in (rule, rule[:-len(":*)")] + " *)") + COVERING_RULES:
        if accepted in allow:
            return accepted
    return None


def is_hook_entry(e):
    return (isinstance(e, dict) and e.get("matcher") == HOOK_MATCHER and isinstance(e.get("hooks"), list)
            and any(isinstance(h, dict) and h.get("type") == "command" and h.get("command") == HOOK_COMMAND
                    for h in e["hooks"]))


def hook_count(obj):
    hooks = obj.get("hooks")
    entries = hooks.get("SessionStart") if isinstance(hooks, dict) else None
    return sum(1 for e in entries if is_hook_entry(e)) if isinstance(entries, list) else 0


def hook_entry():
    return {"matcher": HOOK_MATCHER, "hooks": [{"type": "command", "command": HOOK_COMMAND}]}


def settings_read(base):
    """([(file name, object)], [problem]) for the checkout's two settings
    files, in SETTINGS_NAMES order: the ones that were read, and one `<name>
    <problem>` text for each that is there and could not be."""
    read, unread = [], []
    for name in SETTINGS_NAMES:
        obj, problem = read_settings(os.path.join(base, ".claude", name))
        if obj is not None:
            read.append((name, obj))
        elif problem is not None:
            unread.append("%s %s" % (name, problem))
    return read, unread


def in_force(entry, read):
    """Where an entry is in force: [(settings file name, covering element)],
    empty when it is in neither file. ONE rule — `list`'s `present`, and the
    first question `add` asks. The covering element is None for the entry
    itself (a permission entry's own line; the hook's entry), else the other
    element of `permissions.allow` that allows the command."""
    if entry == "hook":
        return [(name, None) for name, obj in read if hook_count(obj)]
    rule = PERMISSION_RULE[entry]
    hits = [(name, permission_hit(obj, rule)) for name, obj in read]
    return [(name, None if hit == rule else hit) for name, hit in hits if hit is not None]


def where_in_force(hits, folder=""):
    return "; ".join(folder + name if hit is None else "%s%s: %s" % (folder, name, hit) for name, hit in hits)


def by_hand(entry, local):
    """The text that adds an entry by hand — the value, its key and the file.
    ONE renderer: `list` prints it where `add` cannot write, and `add` says it
    in that refusal."""
    if entry == "hook":
        return "add %s to hooks.SessionStart in %s" % (json.dumps(hook_entry()), local)
    return 'add "%s" to permissions.allow in %s' % (PERMISSION_RULE[entry], local)


# --- the files beside this one ------------------------------------------------------

def load_beside(name, module_name):
    """A script beside this one, loaded by path under a module name that is
    not `__main__`, writing no bytecode beside it. Raises on any failure."""
    path = str(Path(__file__).resolve().parent / name)
    saved = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec = importlib.util.spec_from_file_location(module_name, path)
        if spec is None or spec.loader is None:
            raise ImportError("no import spec")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    except SystemExit:
        raise ImportError("the script exited while it was loaded")
    finally:
        sys.dont_write_bytecode = saved
    return mod


GRANT_FREE_STATES = ("absent", "ended")   # the policy log was read whole and no grant is open


def grant_census(base):
    """[(iso-id, state)] for every run of this checkout whose policy log does
    NOT show that no grant is bound — by the records helper's own `away
    census`, run in this process, its output read. The census is advisory (a
    log it cannot read is one `state=unreadable` row and exit 0); `add`'s test
    of the runs the caller composes (own_grant) is not: only a row that reads
    `absent` or `ended` clears its run — `bound`
    is a bound grant, and `unreadable`, `malformed`, `wrong-identity` or any
    other word is a grant that cannot be ruled out. Raises when the census
    itself cannot be read."""
    rt = load_beside(HELPER_NAME, "loop_journal_runtime")
    if not callable(getattr(rt, "cmd_away_census", None)):
        raise ImportError("the records helper has no away census")
    out, err = io.StringIO(), io.StringIO()
    code = 0
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            rt.cmd_away_census({"--base": base})
        except SystemExit as e:
            code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    lines = [l for l in out.getvalue().split("\n") if l]
    if code != 0 or not lines or not lines[-1].startswith("census: logs="):
        said = " ".join(err.getvalue().split())
        raise OSError("the census exited %d%s" % (code, ": %s" % said[:160] if said else ""))
    held = []
    for l in lines[:-1]:
        words = l.split(" ")
        if not l.startswith("census: iso="):
            continue        # a `recipe:` line
        states = [w[len("state="):] for w in words[2:3] if w.startswith("state=")]
        state = states[0] if states and states[0] else "no state"
        if state not in GRANT_FREE_STATES:
            held.append((words[1][len("iso="):], state))
    total = lines[-1].rsplit("bound=", 1)[-1]
    if not total.isdigit() or int(total) != len([1 for _iso, state in held if state == "bound"]):
        raise OSError("the census summary and its lines disagree")
    return held


def _git(base, *args):
    """(exit code, standard output) of one read-only git query in the
    checkout; (None, "") when git could not be run or did not answer."""
    env = dict((k, v) for k, v in os.environ.items() if k not in GIT_PLACE_NAMES)
    try:
        p = subprocess.run(["git", "-C", base] + list(args), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.DEVNULL, timeout=30, env=env)
    except (OSError, subprocess.SubprocessError):
        return None, ""
    return p.returncode, p.stdout.decode("utf-8", "replace")


# --- the two tests `add` and `watcher-service` share: whose checkout, and the caller's own grant ---

def checkout_refusal(base):
    """WHOSE FILE IT IS (the module docstring): None when --base is its own
    real path, is not the home directory, holds this copy of the script, is
    the MAIN checkout of its repository, and the caller's shell stands in
    that checkout — else the reason, as ONE text. The test of `add`, and of
    `watcher-service` (a service instance is one repository's main checkout,
    started from a session in it)."""
    if os.path.realpath(base) != base:
        return "--base %s is not the checkout's real path (%s); pass the real path" % (base, os.path.realpath(base))
    if _same(os.path.expanduser("~"), base):
        return "--base is the home directory, whose .claude folder holds the user-level settings; this script never writes those"
    own = str(Path(__file__).resolve().parent.parent)
    if not _same(own, base):
        return ("this copy of the script belongs to the checkout %s, not to --base; run the main checkout's own copy "
                "(a session in another checkout does not write the main checkout's file)" % own)
    code, out = _git(base, "rev-parse", "--path-format=absolute", "--git-common-dir")
    common = out.rstrip("\r\n").rstrip("/\\")
    if code is None:
        return "git could not be run; the checks on the main checkout were not made"
    if code != 0 or not common:
        return "--base %s is not a git checkout" % base
    if not _clean(common):
        return ("git did not name the checkout's git folder on one line (a git older than 2.31 does not); "
                "the checks on the main checkout were not made")
    if os.path.basename(common) != ".git" or not _same(os.path.dirname(common), base):
        return ("--base %s is not the main checkout of its repository (its git folder is %s); "
                "a per-machine entry belongs in the main checkout's file" % (base, common))
    # the CALLER's checkout — where the command is run, whichever copy runs and whatever --base says
    here = os.getcwd()
    code, out = _git(here, "rev-parse", "--show-toplevel")
    top = out.rstrip("\r\n")
    if code is None:
        return "git could not be run; the checks on the main checkout were not made"
    if code != 0 or not top or not _clean(top):
        return ("this shell stands in %s, which is in no git checkout; a session whose checkout is not the main one "
                "does not write its file — run the command from the main checkout: cd %s" % (here, shell_word(base)))
    if not _same(top, base):
        return ("this shell stands in the checkout %s, not in --base; a session whose checkout is not the main one "
                "does not write its file — run the command from the main checkout: cd %s" % (top, shell_word(base)))
    return None


def own_grant_refusal(base, act="writes no settings line"):
    """THE ONE GRANT THAT REFUSES (the module docstring): the caller's own.
    None when the calling session is the recorded composer of no run of this
    checkout whose away grant cannot be ruled out — else the reason, as ONE
    text. The grant of a run the caller does not compose, bound or
    unreadable, refuses nothing. `act` is what a composer that is away does
    not do — the words of the bound-grant refusal: `add` writes no settings
    line, `watcher-service` installs and starts no service."""
    def said(e):
        return " ".join(str(e).split())[:200] or type(e).__name__

    session = os.environ.get(SESSION_VARIABLE, "")
    if not session:
        return None      # the operator's own shell
    loops = os.path.join(base, ".cursor", "loops")
    try:
        try:
            os.lstat(loops)
        except (FileNotFoundError, NotADirectoryError):
            return None      # the folder is not there: no run of this checkout has a record, so none has a grant
        # any OTHER failure of that look (no permission to search `.cursor`, say) is not "no folder": it is a
        # folder that could not be read, and it leaves through the refusal below
        mine = load_beside(WATCHER_NAME, "loop_watchdog_runtime").composed_by(loops, session)
    except Exception as e:
        return ("the composer identity records of this checkout could not be read (%s), so whether this session composes "
                "a run under an away grant is not known and nothing is written" % said(e))
    if not mine:
        return None      # this session is the recorded composer of no run here
    try:
        held = dict(grant_census(base))
    except Exception as e:
        return ("this session is the composer of run %s, and the away census of this checkout could not be read (%s), "
                "so a bound away grant of its own cannot be ruled out" % (", ".join(mine), said(e)))
    bound = [iso for iso in mine if held.get(iso) == "bound"]
    if bound:
        return ("this session is the composer of run %s, whose away grant is bound; a composer that is away %s "
                "— end the grant with \"back\" first" % (", ".join(bound), act))
    undecided = ["%s, whose policy log reads `%s`" % (iso, held[iso]) for iso in mine if iso in held]
    if undecided:
        return ("this session is the composer of run %s, so a bound away grant of its own cannot be ruled out and nothing "
                "is written — end the grant with \"back\", or repair that log; "
                "`python3 scripts/loop-journal.py away census --run stage-1 --role composer --base %s` shows why"
                % ("; and of run ".join(undecided), shell_word(base)))
    return None


# --- add ------------------------------------------------------------------------------

def add_entry(entry, base):
    """One `add`: the contract of the module docstring. Returns the exit code
    on success; every failure leaves through `stop` — ONE stderr line, exit 3."""
    path = os.path.join(base, ".claude", "settings.local.json")
    folder = os.path.dirname(path)
    rel = ".claude/settings.local.json"
    missing = object()
    state = {"stage": "reading the settings files", "tmp": None, "replaced": False}

    def stop(why):
        head = "written but not verified" if state["replaced"] else "not written"
        _stderr_line("%s: %s: %s" % (entry, head, why))
        sys.exit(3)

    def one_key_each(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            stop("the settings file repeats a key")
        return obj

    def load():
        try:
            fd = os.open(path, os.O_RDONLY | nofollow | nonblock)
        except FileNotFoundError:
            return missing, None
        except OSError:
            stop("the settings file is a link or cannot be opened")
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode) or st.st_nlink != 1:
            os.close(fd)
            stop("the settings file is not a regular file with one name")
        with os.fdopen(fd, "rb") as fh:
            raw = fh.read()
        try:
            return json.loads(raw.decode("utf-8"), object_pairs_hook=one_key_each), st
        except ValueError:
            stop("the settings file is not valid JSON")

    def unless(why):
        """One of the shared tests (checkout_refusal, own_grant_refusal): its reason, when it has one, is this write's refusal."""
        if why is not None:
            stop(why)

    def git_checks():
        code, _ = _git(base, "ls-files", "--error-unmatch", "--", rel)
        if code == 0:
            stop("%s is tracked by git; a per-machine entry is never written to a tracked file" % rel)
        if code != 1:
            stop("git could not say whether %s is tracked" % rel)
        code, _ = _git(base, "check-ignore", "-q", "--", rel)
        if code == 1:
            stop("git does not ignore %s; a file git does not ignore is one `git add -A` from every worktree — "
                 "add the path to an ignore file first" % rel)
        if code != 0:
            stop("git could not say whether %s is ignored" % rel)

    def change(data):
        """Put the entry into the object. Called only for an object that
        in_force has read as not holding it."""
        if entry == "hook":
            hooks = data.setdefault("hooks", {})
            if not isinstance(hooks, dict):
                stop("hooks is not an object")
            entries = hooks.setdefault("SessionStart", [])
            if not isinstance(entries, list):
                stop("hooks.SessionStart is not an array")
            entries.append(hook_entry())
            return
        perms = data.setdefault("permissions", {})
        if not isinstance(perms, dict):
            stop("permissions is not an object")
        allow = perms.setdefault("allow", [])
        if not isinstance(allow, list):
            stop("permissions.allow is not an array")
        allow.append(PERMISSION_RULE[entry])

    def holds_once(obj):
        if entry == "hook":
            return hook_count(obj) == 1
        return obj["permissions"]["allow"].count(PERMISSION_RULE[entry]) == 1

    def main():
        state["stage"] = "checking the main checkout"
        unless(checkout_refusal(base))
        state["stage"] = "checking the settings file"
        try:
            if not stat.S_ISDIR(os.lstat(folder).st_mode):
                stop("the settings folder is a link or not a directory")
        except FileNotFoundError:
            stop("the settings folder does not exist")
        git_checks()
        unless(own_grant_refusal(base))
        # The two reads below are the write's own, and each is judged by the SAME rule as present()'s: a read that
        # succeeds here where the first one failed (a file caught mid-rewrite, say) and finds the entry in force is
        # `already present` too — its result is never thrown away, and nothing is written.
        if entry == "hook":
            tracked, problem = read_settings(os.path.join(folder, SETTINGS_NAMES[0]))
            if problem is not None:
                stop(".claude/settings.json %s, so whether it already holds the hook is not known; repair it first" % problem)
            if say_present(in_force(entry, [] if tracked is None else [(SETTINGS_NAMES[0], tracked)])):
                return
        before, st = load()
        data = {} if before is missing else copy.deepcopy(before)
        if not isinstance(data, dict):
            stop("the settings file is not a JSON object")
        if say_present(in_force(entry, [(SETTINGS_NAMES[1], data)])):
            return
        change(data)
        try:
            payload = (json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")
        except (ValueError, RecursionError):
            stop("the settings file holds a value that cannot be written back as UTF-8 JSON")
        state["stage"] = "writing a temporary file beside the settings file"
        fd, state["tmp"] = tempfile.mkstemp(dir=folder, prefix=".settings.local.", suffix=".tmp")
        with os.fdopen(fd, "wb") as fh:
            fh.write(payload)
        if st is not None:
            os.chmod(state["tmp"], stat.S_IMODE(st.st_mode))
        os.replace(state["tmp"], path)
        state["tmp"] = None
        state["replaced"] = True
        state["stage"] = "reading the settings file back"
        after, _ = load()
        if after is missing or after != data or not holds_once(after):
            stop("the settings file was replaced and its content is not what was written; look at it")
        _out(["%s: added" % entry])

    def say_present(hits):
        """The ONE `already present` line, for every read that finds the entry
        in force: printed when `hits` (in_force's answer) is not empty, with
        where the entry is in force unless that is its own line in the local
        file. Returns whether it was printed."""
        if not hits:
            return False
        own_line = hits == [(SETTINGS_NAMES[1], None)]
        _out(["%s: already present%s" % (entry, "" if own_line else " (%s)" % where_in_force(hits, ".claude/"))])
        return True

    def present():
        """PRESENT FIRST (the module docstring): `list`'s own rule, asked
        before every other check. True when the entry is in force — the line
        is printed and nothing else is looked at."""
        return say_present(in_force(entry, settings_read(base)[0]))

    nofollow = getattr(os, "O_NOFOLLOW", None)
    nonblock = getattr(os, "O_NONBLOCK", None)
    try:
        if present():
            return 0
        if nofollow is None or nonblock is None:
            stop("this host cannot open a file without following a link; add the %s by hand: %s"
                 % ("entry" if entry == "hook" else "line", by_hand(entry, path)))
        main()
    except Exception as e:
        left = ""
        if state["tmp"] is not None:
            try:
                os.unlink(state["tmp"])
            except OSError:
                left = "; a temporary file may remain: %s" % os.path.basename(state["tmp"])
        what = errno.errorcode.get(e.errno, "an operation") if isinstance(e, OSError) else type(e).__name__
        stop("%s failed while %s%s" % (what, state["stage"], left))
    return 0


# --- the watcher's start line and its service -----------------------------------------------

def has_systemd(posix=(os.name == "posix"), platform=sys.platform, isdir=os.path.isdir):
    """Is this a host whose service manager is systemd? Its own test
    (sd_booted): the folder /run/systemd/system exists."""
    return bool(posix and platform.startswith("linux") and isdir("/run/systemd/system"))


def unit_dir(environ=None, home=None):
    """The systemd user folder: `$XDG_CONFIG_HOME/systemd/user` when that
    variable is an absolute path, else `~/.config/systemd/user`."""
    environ = os.environ if environ is None else environ
    root = environ.get("XDG_CONFIG_HOME", "")
    if not os.path.isabs(root):
        root = os.path.join(os.path.expanduser("~") if home is None else home, ".config")
    return os.path.join(root, "systemd", "user")


def template_path(environ=None, home=None):
    return os.path.join(unit_dir(environ, home), TEMPLATE_NAME)


def old_unit_path(environ=None, home=None):
    return os.path.join(unit_dir(environ, home), OLD_UNIT_NAME)


def watch_argv(flags):
    base = flags["--base"]
    argv = [os.path.join(base, "scripts", WATCHER_NAME), "watch", "--base", base]
    if flags.get("--state-dir"):
        # a state folder of the operator's own choosing is kept by the start command (peer round 22 PR-LOW-002) — the
        # watcher's heartbeat, and its notice reservations, are in the folder it is started with
        argv += ["--state-dir", flags["--state-dir"]]
    for d in flags.get("--profile-dir", []):
        argv += ["--profile-dir", d]
    for p in flags.get("--exec", []):
        argv += ["--exec", p]
    return argv


def start_line(flags, windows=(os.name == "nt")):
    return " ".join(["python3"] + [shell_word(a, windows) for a in watch_argv(flags)])


def systemd_path_escape(path):
    """A path as an instance name, the way `systemd-escape --path` writes it
    (systemd's unit_name_path_escape): doubled, leading and trailing `/`
    dropped; `/` becomes `-`; an ASCII letter, a digit, `:`, `_` and `.` stay
    — a `.` in FIRST place does not; every other byte (a `-`, a blank, a `\\`,
    each byte of a non-ASCII character) becomes `\\x` and its two lower-case
    hex digits; the root alone is `-`.
    ITS INPUT IS A NORMALISED PATH — this function's own precondition, not a
    statement about systemd (peer round 21 PR-LOW-004): a path that still
    holds a `.` or `..` component is refused HERE (ValueError), whatever
    `systemd-escape` itself would do with such a path — that is not claimed
    and not relied on. No caller reaches the refusal: the command line normalises
    `--base` before anything reads it (parse_argv), so `<M>/.` arrives as
    `<M>` and gets `<M>`'s instance."""
    parts = [p for p in path.split("/") if p]
    if any(p in (".", "..") for p in parts):
        raise ValueError("the path is not normalised: it holds a `.` or `..` component")
    if not parts:
        return "-"
    out = []
    for i, b in enumerate("/".join(parts).encode("utf-8", "surrogateescape")):
        ch = chr(b)
        if ch == "/":
            out.append("-")
        elif ch in SYSTEMD_NAME_PLAIN and not (i == 0 and ch == "."):
            out.append(ch)
        else:
            out.append("\\x%02x" % b)
    return "".join(out)


def instance_name(base):
    """The service instance of one repository: `loop-watchdog@<its main
    checkout's path, escaped>.service` — the name whose `%f` in the template
    is that path again. ValueError, with the reason, for a path no instance
    can carry: one that makes the name longer than a unit's name may be, and
    one holding a `$` — which the unit's command line would read as a
    variable after `%f` is put in (and for one that is not normalised, the
    escape's own precondition, which no caller passes)."""
    if "$" in base:
        raise ValueError("the checkout's path holds a `$`, which a unit's command line reads as a variable")
    name = INSTANCE_NAME % systemd_path_escape(base)
    if len(name) > UNIT_NAME_MAX:
        raise ValueError("the checkout's path makes a unit name of %d characters, and systemd takes %d" % (len(name), UNIT_NAME_MAX))
    return name


def template_text():
    """The template unit — the SAME text for every repository on the host: it
    names no path, no interpreter of one checkout and no flag that differs
    between repositories (`%f` is the instance's own path). While takeover is
    off (plan-loop-fast-start D6) it passes no profile folder and no `claude`
    program, so its watcher notifies and takes nothing over. `Restart=always`
    with a delay: the watcher ends itself between rounds when its script
    changes, and an end during an update never uses up the manager's start
    limit; exit 2 — a refused argument, a guard, or a script that is not
    there — is not started again."""
    return "\n".join([
        TEMPLATE_MARK % TEMPLATE_VERSION,
        "# One instance per repository: " + INSTANCE_NAME % "<the main checkout's path, as `systemd-escape --path` writes it>",
        "# The text is the same for every repository of this host. To withdraw the service: disable its instances, then remove this file.",
        "[Unit]",
        "Description=execute-loop watcher for %f",
        "",
        "[Service]",
        "ExecStart=%s python3 %%f/scripts/%s watch --base %%f %s" % (SERVICE_ENV, WATCHER_NAME, SERVICE_EXIT_FLAG),
        "Restart=always",
        "RestartSec=%d" % SERVICE_RESTART_S,
        "RestartPreventExitStatus=2",
        "KillMode=process",
        "",
        "[Install]",
        "WantedBy=default.target",
        "",
    ])


def template_reading(path):
    """What stands at the template's path: (`absent`, "") | (`identical`, "")
    | (`other-version`, <its number>) — a file whose first line is this
    script's mark with ANOTHER template number: written by this script at
    another version, and left as it is — | (`foreign`, <why>) — anything
    else: a link, a file that is not regular or cannot be read, bytes this
    script did not write (the mark at this script's own number over other
    bytes included). Read without following a link and without blocking."""
    want = template_text().encode("utf-8")
    try:
        fd = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))
    except FileNotFoundError:
        return "absent", ""
    except OSError:
        return "foreign", "it is a link or cannot be opened"
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            return "foreign", "it is not a regular file"
        with os.fdopen(fd, "rb") as fh:
            fd = None
            data = fh.read(READ_CAP + 1)
    except OSError:
        return "foreign", "it cannot be read"
    finally:
        if fd is not None:
            os.close(fd)
    if data == want:
        return "identical", ""
    m = TEMPLATE_MARK_RE.match(data.split(b"\n", 1)[0].decode("utf-8", "replace"))
    if m is not None and int(m.group(1)) != TEMPLATE_VERSION:
        return "other-version", "%d" % int(m.group(1))
    return "foreign", "its bytes are not this script's template"


def systemctl(*args):
    """`systemctl --user <args>`: (exit code, its standard output, its
    standard error as one line) — (None, "", <what>) when it could not be run
    or did not answer."""
    try:
        p = subprocess.run(["systemctl", "--user"] + list(args), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, timeout=60)
    except (OSError, subprocess.SubprocessError) as e:
        return None, "", "systemctl could not be run (%s)" % type(e).__name__
    return p.returncode, p.stdout.decode("utf-8", "replace").strip(), " ".join(p.stderr.decode("utf-8", "replace").split())[:200]


def instance_word(instance):
    """systemd's one word for an instance — `active`, `inactive`, `failed`,
    `activating`, … (`is-active`) — or `unknown` when it could not be asked.
    Only `active` is a running watcher."""
    code, out, _err = systemctl("is-active", instance)
    word = out.split("\n", 1)[0].strip()
    return word if code is not None and word and all(ch.isalnum() or ch == "-" for ch in word) and len(word) <= 24 else "unknown"


def instance_pid(instance):
    """The instance's main process as systemd reports it (`show
    --property=MainPID`), or None when it has none (0) or could not be asked."""
    code, out, _err = systemctl("show", "--property=MainPID", "--value", instance)
    word = out.split("\n", 1)[0].strip()
    if word.startswith("MainPID="):
        word = word[len("MainPID="):]
    return int(word) if code == 0 and word.isascii() and word.isdigit() and 0 < int(word) <= 2147483647 else None


def heartbeat_pid(base, w):
    """The process that wrote this base's heartbeat in the watcher's default
    state folder — the watcher script's own reading (`heartbeat_writer`) — or
    None when it cannot be said."""
    try:
        return w.heartbeat_writer(w.default_state_dir(), base)
    except Exception:
        return None


def started_by(pid, main, depth=8):
    """Is `pid` the process `main`, or one `main` started? The template starts
    python3 through `/usr/bin/env`, which replaces itself, so the watcher IS
    the instance's main process; a launcher that runs the interpreter as its
    child instead (a version manager's `python3`) is still that instance, and
    is followed up its parents — read from `/proc`, which a host with systemd
    has. Where a parent cannot be read, only `pid == main` counts."""
    if not isinstance(pid, int) or not isinstance(main, int):
        return False
    for _i in range(depth):
        if pid == main:
            return True
        try:
            with open("/proc/%d/stat" % pid, "rb") as fh:
                pid = int(fh.read().rsplit(b")", 1)[1].split()[1])      # the field after the state letter: the parent
        except (OSError, ValueError, IndexError):
            return False
        if pid <= 1:
            return False
    return False


def old_unit_word():
    """Whether the old single unit still DOES anything — its file is left in
    place when it is stopped and disabled, so the file being there says
    nothing: `off` when systemd reads it neither enabled (`is-enabled`) nor
    active or on its way (`is-active`); `live` when it reads either; and
    `unknown` when systemctl could not be asked — what cannot be read is not
    "off"."""
    e_code, e_out, _e = systemctl("is-enabled", OLD_UNIT_NAME)
    a_code, a_out, _a = systemctl("is-active", OLD_UNIT_NAME)
    if e_code is None or a_code is None:
        return "unknown"
    enabled = e_out.split("\n", 1)[0].strip().startswith("enabled")
    active = a_out.split("\n", 1)[0].strip() in ("active", "activating", "reloading", "deactivating")
    return "live" if enabled or active else "off"


OLD_UNIT_HERE = " — it is THIS checkout's watcher"       # `list`'s words for an old unit that watches the checkout asked about
OLD_UNIT_READ_CAP = 1 << 16


def old_unit_base(path):
    """WHICH checkout the old single unit watches (peer round 22 PR-MED-003):
    the value after `--base` on its `ExecStart=` line, as v50.0–v50.2's
    `watcher-unit` wrote that line — systemd's own quoting: double quotes
    with `\\` escapes round a word that is not plain, a doubled `%` and `$`.
    None when the file is no regular file, cannot be read, or its line says
    nothing of the kind: an old unit is never taken for this checkout's on a
    guess. Read only; the file is never changed."""
    try:
        if not os.path.isfile(path):
            return None
        with open(path, "rb") as fh:
            text = fh.read(OLD_UNIT_READ_CAP).decode("utf-8", "replace")
        for line in text.splitlines():
            if line.startswith("ExecStart="):
                words = [w.replace("%%", "%").replace("$$", "$") for w in shlex.split(line[len("ExecStart="):])]
                if "--base" in words[:-1]:
                    return words[words.index("--base") + 1]
    except (OSError, ValueError):
        return None
    return None


def linger_reading():
    """(`yes` | `no` | `unknown`, this user's name) — whether the user's
    services outlive a logout (`loginctl show-user <name> --property=Linger`)."""
    try:
        import pwd
        name = pwd.getpwuid(os.getuid()).pw_name
        p = subprocess.run(["loginctl", "show-user", name, "--property=Linger"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.DEVNULL, timeout=30)
    except Exception:
        return "unknown", ""
    word = p.stdout.decode("utf-8", "replace").strip()
    return {"Linger=yes": "yes", "Linger=no": "no"}.get(word if p.returncode == 0 else "", "unknown"), name


def warn_watch_flags(sub, flags):
    if not os.path.isfile(os.path.join(flags["--base"], "scripts", WATCHER_NAME)):
        _stderr_line("%s: warn: %s holds no scripts/%s — the line will not start until the watcher is installed there"
                     % (sub, flags["--base"], WATCHER_NAME))
    for d in flags.get("--profile-dir", []):
        if not os.path.isdir(d):
            _stderr_line("%s: warn: --profile-dir %s is not a directory on this host" % (sub, d))
    for p in flags.get("--exec", []):
        if not os.path.isfile(p):
            _stderr_line("%s: warn: --exec %s is not a file on this host" % (sub, p))
    if not flags.get("--profile-dir"):
        _stderr_line("%s: warn: with no --profile-dir the watcher notifies and never takes a run over" % sub)


def service_command(base, install=False):
    """The `watcher-service` command for a checkout, as `list` and a refusal
    print it: that checkout's own copy of this script, each path one shell
    word; `--install` for the form that is the operator's yes."""
    script = os.path.join(base, "scripts", os.path.basename(__file__))
    return " ".join(["python3", shell_word(script), "watcher-service", "--base", shell_word(base)] + (["--install"] if install else []))


def service_reading(base):
    """What stands on this host for the watcher service of one checkout — read
    only, for `list` and for the command itself: the template's path, what is
    at it (template_reading), the checkout's instance name or why it can have
    none, and — when a file of the old single unit's name is there — its path
    and whether that unit still does anything (old_unit_word)."""
    tpath, old = template_path(), old_unit_path()
    tstate, tdetail = template_reading(tpath)
    try:
        instance, problem = instance_name(base), None
    except ValueError as e:
        instance, problem = None, str(e)
    there = os.path.lexists(old)
    watched = old_unit_base(old) if there else None
    return {"tpath": tpath, "tstate": tstate, "tdetail": tdetail, "instance": instance, "problem": problem,
            "old": old if there else None, "old_word": old_unit_word() if there else "off",
            "old_here": watched is not None and _same(watched, base)}


def write_template(path):
    """Write the template unit — only where no file is, never through a link;
    a write that fails leaves no partial file."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0), 0o644)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(template_text().encode("utf-8"))
    except Exception:
        try:
            os.unlink(path)
        except OSError:
            pass
        raise


def cmd_service(flags):
    """`watcher-service` — the module docstring's section. Every line it
    prints begins `watcher-service: `; what it did goes to stdout, one line
    each, as it is done; a refusal or a failure is ONE stderr line and exit
    3, and the stdout lines before it say what had been done by then."""
    base, install = flags["--base"], "--install" in flags
    state = {"stage": "reading this host"}

    def stop(why, head="not started"):
        _stderr_line("watcher-service: %s: %s" % (head, why))
        sys.exit(3)

    def say(line):
        _out(["watcher-service: %s" % line])

    by_hand_line = "start the watcher by hand, outside any agent session: %s" % start_line({"--base": base})
    if not has_systemd():
        say("not-applicable: this host has no systemd — %s" % by_hand_line)
        return 0
    try:
        state["stage"] = "checking the main checkout"
        # the two tests `add` makes: whose checkout this is, and the caller's OWN grant (D2) — a composer that is itself
        # away installs and starts nothing, with or without --install
        why = checkout_refusal(base) or own_grant_refusal(base, "installs and starts no service")
        if why is not None:
            stop(why)
        state["stage"] = "reading the service's files"
        r = service_reading(base)
        if r["problem"] is not None:
            stop("%s, so no service instance can carry it — %s" % (r["problem"], by_hand_line))
        if not os.path.isfile(os.path.join(base, "scripts", WATCHER_NAME)):
            stop("%s holds no scripts/%s for an instance to start" % (base, WATCHER_NAME))
        if shutil.which("systemctl") is None:
            stop("this host has systemd and no `systemctl` on PATH — %s" % by_hand_line)
        tpath, inst = r["tpath"], r["instance"]
        if r["tstate"] == "foreign":
            stop("%s exists and is not this script's template (%s); it is never replaced — move it away, then run this command again"
                 % (tpath, r["tdetail"]))
        if r["tstate"] == "absent":
            if not install:
                stop("the template unit %s is not there — the watcher service has not been set up on this computer, and setting it up "
                     "is the operator's yes: %s" % (tpath, service_command(base, True)))
            if not os.path.isfile(SERVICE_ENV):
                stop("this host has no %s, which the template starts python3 through — %s" % (SERVICE_ENV, by_hand_line))
            state["stage"] = "writing %s" % tpath
            write_template(tpath)
            say("template written (%s)" % tpath)
            state["stage"] = "reloading the user manager"
            code, _o, err = systemctl("daemon-reload")
            if code != 0:
                stop("`systemctl --user daemon-reload` failed (%s); the template is written — run this command again"
                     % (err or "exit %s" % code))
        elif r["tstate"] == "identical":
            say("template present (%s)" % tpath)
        else:
            say("template present (%s), written at template %s where this script writes template %d — left as it is"
                % (tpath, r["tdetail"], TEMPLATE_VERSION))
        if r["old"] is not None and install:
            state["stage"] = "stopping the old unit"
            code, _o, err = systemctl("disable", "--now", OLD_UNIT_NAME)
            if code != 0:
                stop("the old unit %s could not be stopped and disabled (%s) — the instance was not started" % (OLD_UNIT_NAME, err or "exit %s" % code))
            say("old unit %s stopped and disabled (%s left in place)" % (OLD_UNIT_NAME, r["old"]))
        elif r["old_word"] != "off":
            # only an old unit that still DOES something is worth a line: its file stays where it was after the yes
            say("old unit %s %s (%s) and was left as it is — this command with --install, on the operator's yes, stops and disables it"
                % (OLD_UNIT_NAME, "is still enabled or running" if r["old_word"] == "live" else "could not be read as stopped", r["old"]))
        state["stage"] = "starting the instance"
        code, _o, err = systemctl("enable", "--now", inst)
        if code != 0:
            stop("`systemctl --user enable --now %s` failed (%s)" % (shell_word(inst), err or "exit %s" % code))
        say("instance %s enabled and started" % inst)
        # THE READ-BACK: the instance's first heartbeat (the watcher's own reading, waited for briefly), then systemd's word.
        # The heartbeat that verifies is one THE INSTANCE wrote (peer round 23 PR-MED-003): a fresh heartbeat of this base
        # that another process wrote — the old unit's watcher, stopped a moment ago on this very call; a watcher started by
        # hand — says nothing of the instance, and at a migration such a heartbeat is the expected state.
        state["stage"] = "reading the instance back"
        status, detail = "missing", "not read"
        try:
            watcher = load_beside(WATCHER_NAME, "loop_watchdog_runtime")     # ONE load for the whole wait
        except Exception:
            watcher = None                    # watcher_reading then says the script could not be asked
        main_pid = instance_pid(inst)         # asked ONCE: an instance that has no main process by now is not verified
        for _i in range(HEARTBEAT_TRIES):
            status, detail = watcher_reading(base, watcher)
            if status == "present":
                if main_pid is not None and started_by(heartbeat_pid(base, watcher), main_pid):
                    break
                status, detail = "missing", ("fresh, but not written by the instance" if main_pid is not None
                                             else "fresh, but the instance's main process could not be read")
            time.sleep(HEARTBEAT_WAIT_S)
        word = instance_word(inst)
        if word != "active" or status != "present":
            stop("the instance reads `%s` and the watcher's heartbeat `%s` — look at it: systemctl --user status %s"
                 % (word, detail, shell_word(inst)), head="started but not verified")
        say("instance active — %s" % detail)
        # the command that withdraws the instance, printed READY TO PASTE (peer round 24 PR-LOW-001): its name holds
        # backslashes — a `-` in a folder's name is `\x2d` — which a shell takes away from a bare word, and the command
        # would then name another unit and say nothing. Printed, never run.
        say("to stop and disable this instance later (this script never does): systemctl --user disable --now %s" % shell_word(inst))
        linger, name = linger_reading()
        if linger == "no":
            say("linger is off — this user's services stop at logout, the watcher among them; to keep them running (this script does "
                "not run it): loginctl enable-linger %s" % shell_word(name))
        elif linger == "unknown":
            say("linger could not be read (loginctl) — whether this user's services outlive a logout is not known")
    except Exception as e:
        what = errno.errorcode.get(e.errno, "an operation") if isinstance(e, OSError) else type(e).__name__
        stop("%s failed while %s" % (what, state["stage"]))
    return 0


def cmd_line(flags):
    warn_watch_flags("watcher-line", flags)
    _out([start_line(flags)])
    return 0


# --- list ---------------------------------------------------------------------------------

def watcher_reading(base, w=None, state_dir=None):
    """(`present` | `missing`, detail) — the watcher script's own reading of
    its heartbeat for this base (`heartbeat_line`, the one reader). `w` is
    the watcher script already loaded, for a caller that reads more than
    once (the service's read-back); left out, it is loaded here. `state_dir`
    is the state folder to read, for a watcher started with one of its own
    (`list --state-dir`); left out, the watcher's default folder — the one
    the service's instance writes."""
    try:
        if w is None:
            w = load_beside(WATCHER_NAME, "loop_watchdog_runtime")
        line = w.heartbeat_line(state_dir or w.default_state_dir(), base)
    except Exception as e:
        return "missing", "scripts/%s could not be asked (%s)" % (WATCHER_NAME, type(e).__name__)
    words = line[len("watcher: "):] if line.startswith("watcher: ") else line
    return ("present" if words.startswith("heartbeat fresh") else "missing"), words.split(" — ", 1)[0]


def default_watch_flags(environ=None):
    """The flags `list` puts on the watcher's start line: the config folder
    this shell's Claude Code uses, when it is a folder."""
    environ = os.environ if environ is None else environ
    folder = environ.get("CLAUDE_CONFIG_DIR", "")
    if not os.path.isabs(folder):
        folder = os.path.join(os.path.expanduser("~"), ".claude")
    return ["--profile-dir", folder] if os.path.isdir(folder) and _clean(folder) else []


def row_text(name, status, detail, command):
    """One row of `list` as it is printed: `<name>: <status>[ (<detail>)] — <command>`."""
    return "%s: %s%s — %s" % (name, status, " (%s)" % detail if detail else "", command)


def cmd_list(flags):
    _out([row_text(*entry) for entry in list_entries(flags)])
    return 0


def list_entries(flags):
    """The rows of `list`, each as its four fields — (name, status, detail,
    command) — before they are printed. For a caller in this process (the
    start script, scripts/loop-start.py), which must not take a printed row
    apart: a detail and a checkout's own path may both hold the ` — ` that
    separates a row's command (plan-loop-fast-start, peer round 41
    PR-LOW-002). `list` prints exactly these rows, through `row_text`."""
    # the commands name the checkout by its real path and run ITS copy of this script — what `add` asks for
    base = os.path.realpath(flags["--base"])
    script = os.path.join(base, "scripts", os.path.basename(__file__))
    can_add = hasattr(os, "O_NOFOLLOW") and hasattr(os, "O_NONBLOCK")
    local = os.path.join(base, ".claude", "settings.local.json")
    read, unread = settings_read(base)

    def me(*words):
        return " ".join(["python3", shell_word(script)] + [shell_word(w) for w in words])

    def row(name, status, detail, command):
        return (name, status, detail or "", command)

    def how(entry):
        return me("add", entry, "--base", base) if can_add else "by hand: %s" % by_hand(entry, local)

    rows = []
    for entry, _rule, _what in PERMISSIONS:
        hits = in_force(entry, read)
        if hits:
            status, detail = "present", where_in_force(hits)
        elif entry == "runner-permission" and os.name == "nt":
            status, detail = "not-applicable", "a Windows host makes no runner call"
        elif entry == "runner-permission" and shutil.which(ROUTER_COMMAND) is None:
            status, detail = "not-applicable", "no %s on PATH, so the loop makes no runner call" % ROUTER_COMMAND
        else:
            status, detail = "missing", "; ".join(unread)
        rows.append(row(entry, status, detail, how(entry)))
    hits = in_force("hook", read)
    rows.append(row("hook", "present" if hits else "missing", where_in_force(hits) if hits else "; ".join(unread), how("hook")))
    watch = default_watch_flags()
    # a state folder given to `list` (peer round 22 PR-LOW-002 — the `watcher:` line prints it when the folder it read is
    # not the default one) is the folder THIS row reads, and the start command keeps it
    state_dir = flags.get("--state-dir")
    status, detail = watcher_reading(base, state_dir=state_dir)
    # the row's command IS the start command — what `watcher-line` prints — for the operator to run outside any
    # agent session; `list` starts nothing
    start = start_line(dict([("--base", base)] + ([("--state-dir", state_dir)] if state_dir else [])
                            + ([("--profile-dir", watch[1:])] if watch else [])))
    rows.append(row("watcher-line", status, paste_detail(detail), start))
    # THE SERVICE AS IT IS (plan-loop-fast-start D4): the template, this checkout's instance, active or not — and the
    # command for where it stands: with --install while no template is there, and while the old single unit is THIS
    # checkout's watcher and still does something (that form is the operator's yes)
    install, start_only = False, False
    if not has_systemd():
        # (the row's command here is the `watcher-service` command, which on such a host prints the start command and does
        # nothing else — not the start command itself; that is the next branch's)
        status, detail = "not-applicable", "this host has no systemd; the watcher is started by its start line"
    else:
        r = service_reading(base)
        old = ("; the old unit %s %s%s, and --install stops and disables it"
               % (OLD_UNIT_NAME, "is still enabled or running" if r["old_word"] == "live" else "could not be read as stopped",
                  OLD_UNIT_HERE if r["old_here"] else "")
               if r["old_word"] != "off" else "")
        if r["problem"] is not None:
            # A CHECKOUT NO INSTANCE CAN CARRY IS ASKED FIRST, template or none (peer round 21 PR-LOW-001: with no template
            # the row offered an install that `watcher-service` — which asks this first — could only refuse): the service
            # is not for this checkout, and the row's command is the start command ITSELF, as the `watcher-line` row's is
            status, detail = "not-applicable", "%s, so no service instance can carry it; the watcher is started by its start line" % r["problem"]
            start_only = True
        elif r["tstate"] == "absent":
            status, detail, install = "missing", "no template unit on this computer; installing it is the operator's yes" + old, True
        elif r["tstate"] == "foreign":
            status, detail = "missing", "%s is not this script's template: %s" % (r["tpath"], r["tdetail"])
        else:
            word = instance_word(r["instance"])
            version = ", written at template %s" % r["tdetail"] if r["tstate"] == "other-version" else ""
            status = "present" if word == "active" else "missing"
            detail = "template present%s; instance %s %s%s" % (version, r["instance"], word, old)
            # the old unit is THIS checkout's watcher and still does something (peer round 22 PR-MED-003): starting the
            # instance beside it would be a second watcher over one base, so the row's command is the form that stops
            # and disables it first — the operator's yes, with a template there or not
            install = bool(old) and r["old_here"]
    rows.append(row("watcher-service", status, paste_detail(detail), start if start_only else service_command(base, install)))
    return rows


def main(argv):
    # the role guard: first, whatever follows the script's name
    if os.environ.get("LOOP_ROLE"):
        _stderr_line(ROLE_REFUSAL)
        return 2
    # the seat guard (Constraint 18): a takeover's shell gets nothing from this script
    if os.environ.get("LOOP_SEAT"):
        _stderr_line("REFUSE: setup: refused: %s" % SEAT_REFUSAL)
        return 2
    _configure_std_streams()
    sub, entry, flags = parse_argv(argv)
    if sub == "list":
        return cmd_list(flags)
    if sub == "add":
        return add_entry(entry, flags["--base"])
    if sub == "watcher-service":
        return cmd_service(flags)
    return cmd_line(flags)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
