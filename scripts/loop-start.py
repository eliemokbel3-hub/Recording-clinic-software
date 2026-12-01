#!/usr/bin/env python3
"""loop-start.py — the set-up script of an /execute-loop start (plan
.cursor/plans/plan-loop-fast-start.md, D12; the read side — Phase 6, the
write step — Phase 7).

WHY IT EXISTS: the mechanical half of a start is the same every time, and a
composer did it from text. Here it is one call each way. The READ side: what
the path question, the four questions and the second screen need; the preset
values of the fast paths; and the stored last start. The WRITE step: given
the answers, it creates the run.

INVOCATION (the composer or the operator — never a spawned role):

  python3 scripts/loop-start.py read --base </abs main checkout>
          [--plan <plan>] [--probe-timeout <seconds>]
  python3 scripts/loop-start.py preset --path standard|architect|last
          [--base </abs main checkout>]
          [--executor-model <m> --executor-effort <e> --peer-model <m>
           --peer-effort <e> [--delegate-model <full id> --delegate-effort <e>]
           [--executor-profile <identity> [--executor-profile-dir </abs>]]
           [--profile-fallback </abs>] [--router on]]
  python3 scripts/loop-start.py last-start show --base </abs main checkout>
  python3 scripts/loop-start.py last-start store --base </abs main checkout>
          --plan </abs plan> --iso <run id> --path standard|architect|custom|last
          --how-far attended|merge|staging|production --smoke agent|operator
          [--sign-in <surface> ...] [--shape <command shape> ...]
  python3 scripts/loop-start.py write --base </abs main checkout>
          --plan <plan> --path standard|architect|last
          [--last-run <run id>]
          [--how-far attended|merge|staging|production --smoke agent|operator
           --executor-model <m> --executor-effort <e> --peer-model <m>
           --peer-effort <e> [--delegate-model <full id> --delegate-effort <e>]]
          [--base-changes leave] [--beside <run id> ...]
          [--read-root </abs checkout> ...] [--usage-fallback none|</abs>]
          [--operator-merge yes|no|none-listed] [--plan-seen <digest>]
          [--sign-in <surface>=done|skip ...]
          [--operator-task <task ref>=done|skip|agent ...]
          [--shape <command shape> ...] [--probe-timeout <seconds>]

WHAT IT WRITES: `read`, `preset` and `last-start show` only print.
`last-start store` writes ONE file, `<base>/.cursor/loops/last-start.json`.
`write` creates a run — its marker, its journal, its branch and worktree, its
log root, its settings line, its two attestation records, its draft departure
file — and stores the last start; the section `write` below says each.

`read` — ONE call, ONE JSON document on stdout (`start_schema` 1), nothing
written. It CALLS the owners of what it reports and copies none of their
rules: the probe script (`.cursor/bootstrap/probe-models.py --usage`, run
under the records helper's bounded runner — models, accounts, usage and the
ranker's pick; its `scan_plan_file` for a plan's lifecycle state and stored
settings line; its `rank_pool_candidates` for the usage fallback); the
records helper beside this file (`away census`, `watch_runs`, `watch_away`,
the settings check, the router's folder rule, the fence scan); the setup
script beside it (`list`, and its two tests of the caller); and the peer
launcher beside it (its two parameter rules). The document:
  * `start` — `refused` true or false, with its `reason`: THE CALLER'S OWN
    AWAY GRANT, by the setup script's test (the one `last-start store` asks
    before it writes). A session that is the recorded composer of a run of
    this checkout whose grant is bound, or cannot be ruled out, is asked
    nothing: every path below reads not feasible with that reason — the
    Custom path too — and `plans.question` is false. The rest of the
    document is still read, as the inventory. Another run's grant, and a
    shell with no session id, refuse nothing. This is not `setup.offer`,
    which also refuses a caller whose shell stands in a linked worktree:
    that caller sets up nothing and may still start a run.
  * `probe` — `status` ok | failed | timeout | schema-skew, and the probe's
    own `report_line`. Anything but `ok` leaves the Custom path only.
  * `claude` — `pinned`: the `claude` program the probe pinned, as it read
    it, and `version`: that program's. Every spawn of the run is given this
    path; it is never looked up a second time. Null where none is pinned,
    or where the probe's pin is not an absolute path in plain text (a
    relative PATH entry gives one) — the fast paths are then not feasible,
    and say so: they are offered only on the program this section carries.
  * `plans` — `candidates`: every plan directly under `<base>/.cursor/plans`,
    the ROOT plans folder: its file, its
    lifecycle `state` (active | paused, with `since` and `reason` | other),
    and the runs it already has (`runs`). A run's plan is its journal's; a
    `branch` or `none` run has a live marker and NO journal, and its plan is
    its marker's own `plan=`, else the `plan=` of the first
    `config-snapshot` record of its policy log. A run reserves its plan
    while its journal does not read `cleaned`, or, with no journal, while
    its marker is live. WHICH plan that is, where two plans folders hold a
    plan of one file name: the plan at the recorded path WITHIN THE RUN'S
    OWN CHECKOUT — the journal's `worktree=`, or this base checkout — and
    no plan of that file name in another folder; a run whose records place
    its plan in neither — a path under no such folder, one that lies in
    another checkout standing inside the base's folder, or one not spelled
    name by name beneath its root (an empty name, a `.` or a `..` in it) —
    reserves every
    plan of that file name; a plan under `completed/` reserves nothing. `unknown_runs` are the live runs
    that name no plan either way. `chosen` is the plan this start is for:
    `--plan`, when it names an `Active` plan — a `Paused` one is refused by
    name in `reason`, and so is one that is not `Active` or
    already has a run (with `unknown_runs`, a named plan stays chosen and
    `reason` says what is not known); else
    the ONLY `Active` plan of the root folder with no run of its own — and
    none while `unknown_runs` holds a run; else none, and `question`
    is true: which plan is asked before the path.
    `--plan` TAKES TWO FORMS. A PATH (a name that holds a `/`) names exactly
    one file: relative to the main checkout, or absolute beneath it — the
    file the path as typed denotes: a `..` in it is taken only out of an
    ordinary folder that is there, and one that steps out of a folder that
    is not there, a file or a symbolic link names no plan. A BARE
    FILE NAME is looked for in the root folder and in every other plans
    folder of the repository, and the `.md`, and the `plan-` in front, may
    be left out of it: one plan of that name is the plan; two or more — the
    root folder's among them — are refused, each path shown; none is refused
    with where it was looked for. A PLANS FOLDER is a folder named
    `.cursor/plans` at any depth of THIS repository's own tree, and a plan a
    `.md` file directly in it. What is in the tree is asked of git — a file
    it tracks, or one it neither tracks nor ignores — never found by a walk
    of the disk, which would find every plan again in each linked worktree
    kept inside the repository's folder. So these name no plan, and `reason`
    says which, with the path: a file under `completed/` or another
    subfolder of a plans folder, or in no plans folder; a path git ignores;
    a path in another checkout — a linked worktree, a nested repository, a
    submodule (a folder on it holds a `.git` of its own); a path that leads
    outside the main checkout; a file that is not there; any other path git
    does not list. The root folder's
    plans are listed as they always were and are not held to git's word.
    Where a symbolic link stands on a path, git's word is not asked — it
    does not look beyond a link for a file it does not track — and where
    the path leads is asked instead: to a file inside the main checkout's
    own folder and in no other checkout standing there, the plan is taken,
    and no fast path builds it (`paths`, below); outside the main checkout,
    or into another checkout, it names no plan, as above. THE SAME TEST IS
    PUT TO EVERY PATH GIT LISTS, since git lists a file it tracks from its
    index whatever the checkout holds now: a tracked plan whose folder has
    become a checkout of its own, or whose path now leads through a link
    out of the main checkout or into another one, is found by no bare name
    and makes no other plan's name two plans'.
    WHERE GIT CANNOT BE ASKED which plans lie outside the root folder — the
    query fails, or does not answer in time — no plan is chosen, a root
    plan's neither, and `reason` says so: whether another plan answers to a
    name is then not known.
    `chosen` IS PRINTED AS A NAME THAT ONE PLAN HAS, and `write` takes back
    exactly that: a root plan's bare file name where that name, resolved
    as a bare name is, comes back to this plan — no plan outside the root
    folder answers to it, by the same file name or by `plan-` put in front
    — and its path, `.cursor/plans/<file>`, where one does; a plan outside
    the root folder always by its path within
    the repository, `/` between its parts — however the plan came to be
    chosen. `candidates` lists root plans by file name whatever else the
    repository holds: a caller that picks one names it to the next `read`
    by its path, `.cursor/plans/<file>`, which is refused for no namesake.
    With no `--plan` the choice reads the root folder alone: an `Active`
    plan in another folder is started by naming it.
    A NAMED PLAN THE READING DOES NOT CHOOSE STARTS NOTHING: `chosen` is
    null, `question` is false, and the three fast paths read not feasible —
    with `reason`, where no reason that stands before the plan's at the
    paths applies; `write` given the same name refuses with `reason`.
  * `plan` (for the chosen plan, else null) — `file`, the name `plans.chosen`
    prints, and `path`, the plan's absolute path in the base checkout;
    `digest`, the SHA-256 of the
    plan's text as this reading parsed it: an answer given on what the plan
    lists (the yes for its listed merges) names it back to `write`
    (`--plan-seen`). `phases`, by THE FIXED HEADING
    RULE: under the level-2 heading `Tasks`, outside fenced blocks (the
    helper's own scan: a fence of backticks or tildes, closed only by a
    matching fence at least as long), a level-3
    heading that begins `Phase ` or `Step `, or is the plan template's
    `Hardening stage`, is a phase; its stage number is its position; its tasks are the task lines at the margin beneath it
    (`- [ ] …`), each done when the green mark is the first thing after its
    checkbox (a mark further along is part of the title); a phase is done
    when every task that is not done is an `[operator]` task. `readable` is
    false — and `why` says which — when `Tasks` holds no phase, a task line
    stands before the first phase, or another level-3 heading holds task
    lines: such a plan is the Custom path's. `groups` are the release groups
    by the skill's own rule (the first `PR-<token>` of a heading's LAST
    parenthesised group; consecutive phases sharing a token; an untagged
    phase joins the group before it; leading untagged phases are `untagged`;
    a suffix naming two or more tokens is its own group), the current one —
    the group of the first phase not done — marked. `decisions` are the
    `[decision]` tasks of the phases not done that carry no RECORDED choice
    — the plan template's field, `Chosen: <option> (YYYY-MM-DD)`, in its
    place: the first thing on one of the task's own lines, after one
    optional list marker, outside fenced blocks (its label may be bold, its
    option formatted). The bare word, a sentence or a block quotation that
    cites a choice, the field shown whole in a code span, or a choice with
    no date, leaves the task listed;
    `operator_tasks` the `[operator]` tasks not done; `pending_hardening`
    the tasks so marked — each with its id, its plan line and its text. An
    operator task also carries its `ref`, the name it is ANSWERED by: its
    id where that names it alone and can stand on a command line, else its
    place — `stage-<N>.task-<k>`, the phase's position in the plan and the
    task's among that phase's tasks — so a task with no label before a
    colon, and each of two tasks headed alike, can be given an answer of
    its own. And it says `agent_recordable`: whether an `agent` answer for
    it could be RECORDED. Such an answer is honoured by one pre-approval
    record that names the task by its ID token, so the field is true only
    where the task's id is a token the records helper's own pattern takes
    and no other open operator task has the same id. It is the record's
    test and no more. Whether the ACT may be the agent's at all — not a
    four-stops act, not always the operator's, not a release act, not one
    the plan says needs the operator in person — is the departure
    companion's item 2 and the composer's to apply before `agent` is
    offered: nothing here reads a task's words for it.
    `read_roots` are the git checkouts OUTSIDE this repository that the
    plan's text names by an absolute path (a path under the home folder's
    own dot-folders, a system folder or a checkout of this repository is not
    one) — proposed, never confirmed here. A path that stands whole inside a
    code span is read whole, so a folder's name may hold a blank there.
    `read_roots_refused` are such checkouts that no spawn could be given —
    the builder refuses a read root whose path holds `;`, `|` or, off
    Windows, `:`; the manifest's own reader (the helper's rule for a root)
    one that holds white space other than the ASCII blank, a control
    character or a double quote; and no value this script records for a
    command holds a quote, a backslash, `$` or a backtick — each with its
    `reason`; they are reported and never offered, so every offered root can
    reach a spawn as it is spelled. The test is of the checkout's root, not of the path named, and
    it reaches a checkout named in plain text as well as one in a code
    span: plain text is cut at those characters, so the longer reading is
    tried first and taken only where it lies in such a checkout. Plain text
    is cut at a character outside ASCII too, and there the folder says what
    was named: of the names in the cut component's own folder, the longest
    the text goes on with is read — so a folder named with such a letter
    is the one offered and never a neighbour named by its ASCII beginning.
    Where no name there goes on from the cut it was prose, and the reading
    stands as cut; where the text goes on past the longest name with a
    letter or digit of its own, a folder that is not there was named, and
    nothing is read. The same reading is made from a path's true beginning
    — a first or second component that begins outside ASCII, a home folder
    so named — and at a delimiter on a line that holds such a character,
    whichever comes first in the name; and a name read on is taken as the
    FOLDER spells it, so the same checkout is offered whichever normal form
    of an accented letter the plan's text uses.
    INLINE CODE SPANS are read by Markdown's own rule wherever this section
    looks outside or inside one (a label, a release tag, a path): a run of
    backticks is closed by the next run of the same length, so a label or a
    tag quoted in a double-backtick span is an example, not the plan's own.
  * `last_start` — the stored last start: `status` ok | none | unreadable |
    unknown-version, and with `ok` its fields. Anything but `ok` means no
    last start. Its `run` is what a repeat's `write` is given as
    `--last-run`: the stored start whose answers the repeat accepts.
  * `paths` — standard, architect, last, custom, each `feasible` or not with
    its `reason`. Standard and Architect on need the probe `ok`, a pinned
    `claude`, `codex` present and its sign-in not read as `out`
    (`peer_sign_in`), a worker account (below) and a readable chosen plan
    with a phase left to build — a plan whose every phase is done is
    offered none of the three, with that reason, and so is one whose path
    within the repository `write` could not start on (a quote in its file's
    name or in a folder's on it, or a name the peer's allow path does not
    admit: a blank, a comma). WHAT NO ANSWER CHANGES IS
    SAID HERE, before a question is put: every refusal `write` makes on
    nothing a screen asks is the reason of all three fast paths, in the
    words `write` uses — of the CHECKOUT (the host cannot make a file of an
    open folder without following a link; its path cannot be recorded or
    carried as a manifest root; git does not ignore the loops folder; the
    folder the worktrees are made in is a link or cannot be made; it is
    detached, on a branch the close could not use, or has no commit) and,
    once one is chosen, of the PLAN (its path's names; its phases not read; no
    phase left; release groups the close does not read; no section for the
    settings line; a symbolic link at any folder of its path or at its
    file, or a folder of that path that the committed tree holds as
    something else). The two steps ask the same
    two functions, so they agree on one unchanged input
    (with no plan chosen yet they read on the probe alone). Same as last
    run needs a stored last start whose path is one of those two, that path
    feasible, stored answers that may stand on a line (`preset`, below: an
    effort of one word, the peer's model and effort by the peer launcher's
    rules), a settings line built from them that reads back as written and
    passes the settings check, the stored rung offerable NOW (the same
    reading as `questions.how_far`), and no stored effort that its stored
    model's own list is KNOWN not to hold (`effort_in_options` false, the
    same reading as `questions.roles`). One thing of a repeat is NOT read
    here, because only the composer knows its own host's tools: whether the
    host can do a stored `agent` smoke answer — the fast paths' file asks
    that of the composer before the path is offered. Custom is feasible
    wherever a start is: always, but under `start.refused`.
  * `peer_sign_in` — the codex peer's sign-in as far as the probe read it:
    `state` in | out | unknown with its `detail`. The evidence is the
    probe's own `codex.accounts` row for the effective home (`CODEX_HOME` of
    this shell, else `~/.codex`); another home's row never decides. `out` is
    a confirmed logout — that row reads `logged-out`, no API-key variable
    the binary takes first is set, no router is on — and leaves the Custom
    path. `unknown` leaves Preflight step 5's check with the composer.
  * `questions` — `how_far`: the four rungs, each `offerable` or not: a rung
    that reaches a merge needs `gh` authenticated (what needs judgment — the
    deploy paths, the target rule — is the composer's check, which may
    narrow the answer and never widens it); `smoke`: agent | operator;
    `roles`: for executor, peer and delegate the model and effort `options`
    from the probe — each model's efforts are the backend's levels and then
    `inherit`, the workflow's own choice — and `last`: the last answer, from
    the stored last start, else from the newest stored settings line the
    probe found, with `in_catalog` (false: no longer listed, so it is NOT
    offered first; null: the backend has no catalog to check a full model
    id against) and `effort_in_options` (true; false: the levels are listed
    and this is not one; null: not judged — no list to hold it against).
    Codex lists its levels per model, so there a model that is not listed,
    or lists no level, is not judged; the `claude` program lists one set
    for every model it runs, so a `claude -p` role's effort is held to that
    set whether or not its model is one of the aliases — a delegate's full
    model id included. A last model that is still listed
    stands first, and on its own list a last effort that is still offered
    stands first. The delegate's entry reads `full_id_required` true: its
    options are aliases, and the delegate's model is written as a FULL
    model id, so an alias is resolved first (`preset` refuses one).
  * `accounts` — `executor`: the ranker's pick (the probe's own
    `pool_ranking`); `fallback`: the same ranker over the rows with EVERY
    label of the worker's account removed — the default store can be one of
    the profile folders (the probe's `aliases_profile`), which is one
    account under two labels; `second_account`: whether a second ACCOUNT
    exists, such a pair counted once;
    `ask_fallback` true when no fallback could be picked — the usage
    fallback is then the second screen's question, and "none" is the
    operator's answer to give; `fallback_choices` are the folders that may
    be answered beside it: every other account the probe read that the
    ranker does not read exhausted and whose folder can stand on a settings
    line (a profile whose usage could not be ranked is among them). On a
    routed run (`router.state` on) each is also held to the helper's folder
    rule, with the roots the router check used: one that fails it is not a
    choice, and is listed on `fallback_choices_refused` with its `reason` —
    so what is offered is what `write` takes. A pick the ranker did not make is null with
    its `reason`, never a guess. `usage` passes the probe's own readings
    through, uninterpreted — the worker's account's, the fallback's and
    codex's — for the warn-only usage baseline.
  * `router` — `state` on | absent with its `detail`: `on` only where
    `claude-switch-route` is on PATH, lies outside every folder a role may
    write — judged first: a program inside one is reported and never run —
    answers `--version` with exactly `route_schema 1`, its status
    read does not say `records_ok` false, and the worker's account folder,
    the fallback and every candidate folder the status read names pass the
    helper's folder rule (`route_dir_word`). Otherwise the key is absent.
    `picks` and `skipped` are the status read's own — the model, other and
    codex pick, and the candidates the router set aside with each reason —
    passed through for the start summary's `Router:` line; null where the
    status did not answer. Its record count is not carried.
  * `sign_ins` — the surfaces the last start recorded.
  * `base_state` — the base checkout's uncommitted state by class: `plan`
    (the chosen plan's own file, in whichever plans folder it lies —
    expected, and copied), `tracked` (changed
    tracked files) and `untracked` (files git does not ignore), each a list
    of paths (at most 50, with `more`). A rename is two entries — the new
    path, and the old one, whose removal is a tracked change of its own; a
    copy's source did not change and is not listed. Git names a folder that holds no
    tracked file as one entry; where that folder holds the chosen plan its
    files are listed one by one, so a first, uncommitted plan is `plan`.
    A submodule checked out at another commit than the one committed, or
    holding uncommitted work of its own, is a `tracked` entry whatever the
    repository's or the user's settings hide from `git status`
    (`--ignore-submodules=none`, on every status the gate reads); and an
    untracked file is listed whatever `status.showUntrackedFiles` says.
    A KNOWN LIMIT: a tracked file changed behind an index flag
    (`assume-unchanged`, `skip-worktree`) is on no `git status` and so is
    not listed — the flag is the operator's word to git to ignore it. The
    chosen plan's own file is the exception: the write step compares its
    text with the committed one.
    Every git query here is made without optional locks: `read` does not
    rewrite the index.
  * `other_runs` — every run with a live marker on this checkout, with its
    marker's `mode` and the `plan` it builds (as `plans` reads it — its
    path within the repository for a plan outside the root plans folder,
    else its plan key, the part of the recorded path after
    `/.cursor/plans/`; null where it names none); `ask` is true when one of
    them is not a worktree run.
  * `setup` — the setup script's rows, taken as it builds them
    (`list_entries` — never its printed lines), `lacks` (the entries that
    read `missing`), `yes`: the commands the one "set up this computer" yes
    runs, and `start_service`: a service command run without asking, else
    null. The rule is Preflight step 17's. Each missing permission line's
    command is on `yes`. An old single unit that is THIS checkout's watcher
    puts the service's `--install` command on `yes` whatever else reads.
    Otherwise the service is acted on only where the watcher's row reads
    `not running` or `heartbeat stale` — a watcher started by hand, its
    heartbeat fresh, stays the operator's: there the install is on `yes`
    while no template unit is on this computer, and with the template there
    the command is `start_service` (the yes was given on this computer).
    WHO IS OFFERED — Preflight step 15's offer conditions, which step 17's
    share: `rows` and `lacks` are the inventory, always given, and a command
    is listed only where the setup script would run it for this caller. Its
    own two tests are asked in this process: where the caller's shell does
    not stand in the main checkout, or the caller composes a run whose away
    grant is its own, `offer` is `no` with the reason in `offer_why`, `yes`
    is empty and `start_service` null. The permission lines are Claude
    Code's: they are on `yes` only where this shell says the composer's
    host is Claude Code (`CLAUDECODE=1`, `claude_host`); elsewhere they are
    named in `host_only`, and the service's command is listed as on any
    host. Another run's grant stops nothing.
  * `finished_grants` — the runs the census reads `bound` and prints an end
    command for (a closed run), with scope, grant, when it was granted, when
    the run closed (`closed`: the journal's own time, null where it holds
    none), its last activity and that command. A run with a release step in flight, or
    whose records cannot be read, is not on the list.

`preset` — the preset values, printed and never written: one `setting:` line
per key a path writes, one `not-asked:` line per thing a fast path does not
ask, one `departure:` line per departure answer it fills, and the `grants:`
line of the three shapes every worker holds. THIS SCRIPT IS THEIR ONE OWNER.
Given the role answers it also prints the settings line the path would write
— `Loop config: …` — after the records helper's settings check has passed it
in this process (context `spawn`); a line the check does not pass is exit 4,
its findings on stderr. `--path last` builds the line from the stored last
start (`--base` is then required) and takes no role answer. BEFORE A LINE IS
BUILT, for a fresh answer and a stored one alike: an effort is ONE word — it
is written bare, and a blank, a `;` or an `=` in it would begin a setting
nobody answered; and the peer's model, and its effort unless that is
`inherit`, meet the peer launcher's own two parameter rules, read from the
launcher beside this script (a display name, or an effort in capitals, would
pass the settings check as text and fail at the first peer round). AFTER IT
IS BUILT the line is read back through the helper's own parse: every value
written comes back as written, with no other key and no group passed over,
or the line does not pass.

`last-start` — the stored last start (D13), per checkout, untracked:
`<base>/.cursor/loops/last-start.json`. It holds a format number, the date,
the run, the path, the how-far and smoke answers, each role's backend, model
and effort — the executor's, the peer's, and the delegate's and the advisor's
where the settings line has them — the sign-in surfaces, and the worker command shapes the operator
has confirmed, each with the run and the date of its FIRST confirmation. It
holds no account, no profile folder and no token. `show` prints what `read`
reports. `store` writes it:
  * after the plan's settings line has passed the settings check (the roles
    are read from that line, never from a flag);
  * NEVER UNDER THE CALLER'S OWN BOUND GRANT: the setup script's own test
    is asked first, before anything is made or replaced — a session that is
    the recorded composer of a run of this checkout whose away grant is
    bound, or cannot be ruled out, stores nothing, and is told to end the
    grant with "back". Another run's grant, and a shell with no session id,
    stop nothing;
  * `--path last` keeps the stored path (a start that repeats the last one
    is of that path), and needs a stored start to repeat;
  * a shape already stored keeps its run and date; one not stored gets this
    run's; a shape is never removed by a start that did not need it;
  * NEVER THROUGH A LINK — the reader's rule and the writer's alike: the
    checkout's folder is opened, then `.cursor` in it, then `loops` in that
    (made when it is not there, by the writer only), each without following
    a link; the file is opened in that open folder, again without following
    a link, and is a regular file with one name or is not there. The writer
    puts the bytes in a NEW file of that same open folder, sets its mode on
    the open file, and renames it over the name — every step named relative
    to the one open folder, so a folder changed for a link after it was
    opened redirects nothing: the write lands in the folder that was opened.
    A linked `.cursor` or `.cursor/loops` is refused by the writer and reads
    as no last start;
  * UNTRACKED: git ignores the file's path and does not track it — the
    writer refuses otherwise, and a file git tracks reads as no last start
    (it would be the repository's word, not this checkout's). Only git's
    explicit "no such file in the index" clears it: where git cannot be
    asked, or cannot read its index, the file is not read and not written;
  * ONE STORE AT A TIME: the writer holds an exclusive lock on the open
    `loops` folder from before it reads the stored start until after its
    read-back, so two starts in one instant keep each other's shapes; one
    that cannot take the lock in 15 seconds writes nothing and says to run
    the command again. A reader takes no lock — the rename is atomic;
  * WITHIN ITS SIZE: a record larger than the reader takes (1 MiB) is
    refused before anything is replaced, and the stored start stays;
  * NEVER OVER A FILE IT COULD NOT READ: a stored start whose read FAILED
    is not "no stored start" — nothing is written, the file stays, and the
    command is run again. A file that was read and is not a record this
    script wrote is replaced, as a missing one is written;
  * only for the MAIN checkout, by its real path, holding this copy of the
    script. The checkout's own path is opened by name: a checkout moved
    aside between that check and the open is not guarded against.
The file is a record of the operator's earlier approvals and is trusted as
the checkout's local settings file is; it is not proof of one (the plan's
D13). The stored shapes never add a grant: a shape that is stored and not
derived for the plan at hand is not granted.

`write` — THE STEP THAT CREATES THE RUN, given the answers (D12). It makes
the `read` reading again, in this process, and acts only where that reading
allows the path asked for; then it does Run isolation's sub-step 2b whole,
in the order that text pins, and what a run's start writes after it.
  THE ANSWERS, each the operator's, given on the screens and passed here:
  * `--plan`, the plan `read` chose, AS `read` PRINTED IT (`plans.chosen`:
    a root plan's file name, or a plan's path within the repository — the
    name is resolved again here, by the same reading), and `--path`. A BARE
    FILE NAME IS A ROOT PLAN'S HERE: `read` prints one for no other plan,
    so a bare name that this call resolves to a plan outside the root
    plans folder — the root plan was moved since the reading, or the name
    was never a reading's — starts nothing, and the plan is read again. On
    Standard and Architect
    on: `--how-far`, `--smoke` and the role answers, as `preset` takes them.
    `--path last` takes all of them from the stored last start, and none
    from a flag — and NAMES THAT STORED START: `--last-run`, the `run` of
    `last_start` in the reading the path was chosen on. The stored
    start this call finds must be that one. Where it is another's by now
    — another start of the checkout stored its own answers since, a wider
    rung perhaps among them — nothing is created, and the path is put to
    the operator again on a fresh reading;
  * `--base-changes leave` — the second screen's answer where the base
    checkout holds uncommitted work beyond the plan's own file: the run
    starts from the last commit and that work stays where it is. Without it
    such a checkout starts no run;
  * `--beside <run id>` — the operator's yes to starting beside a `branch` or
    `none` run, which edits the base checkout itself. Worktree runs need
    none: the start goes on beside them and says so;
  * `--read-root`, each checkout outside this repository the operator
    confirmed — matched by its real path to a root this call's own reading
    offers (`plan.read_roots`): the screen can have shown no other, so a
    folder that is no checkout the plan names starts no run, and a root
    found after the start is Preflight step 2's, not this flag's;
    `--usage-fallback`, only where `read` says it is asked
    (`accounts.ask_fallback`) — `none`, or one of the folders the reading
    offers (`accounts.fallback_choices`, matched by its real path; on a
    routed run those are the folders that pass the helper's folder rule);
    `--operator-merge`, the answer for the merges the plan lists, or
    `none-listed` — and A YES NAMES THE PLAN IT WAS GIVEN ON:
    `--plan-seen`, the `plan.digest` of the reading the second screen was
    built on, required with `yes` and compared wherever it is given. The
    yes covers the merges that screen showed; where the plan is another
    text by this call nothing is created, and the screen is put again;
    `--sign-in` and `--operator-task`, each answer as given
    — an operator-task answer NAMES THE PLAN IT WAS GIVEN ON as a merge yes
    does (`--plan-seen` is required with one: under one `ref` a changed
    plan can hold another task), and a caller that holds any other answer
    about the plan — a decision's, which has no flag — passes the digest
    too; an operator task named by its `ref`, and `agent` only for a task the
    reading marks `agent_recordable` AND whose act the composer has found
    may be the agent's (the departure companion's item 2);
    `--shape`, the worker command shapes the operator confirmed.
  NOTHING IS CREATED — ONE line, exit 3, nothing on standard output — where:
  the caller composes a run whose away grant is its own (the setup script's
  test, asked here before the probe is run); the reading refuses the start;
  the reading chooses no plan for the name given (`plans.reason`: a name
  two plans have or none has, a path that is no plan of this repository's
  tree, a plan that is Paused, not Active or already has a run); a bare
  file name is given and the plan it now names lies outside the root plans
  folder; the plan is not the text
  `--plan-seen` names; the path is not feasible; the stored
  last start is not the one `--last-run` names; the rung is
  not offerable; the settings line does not pass the settings check, or would
  not read back from the plan; a role's effort is one its model is KNOWN
  not to offer now (the test a stored answer gets: an effort that cannot be
  judged stops nothing); an `--operator-task` names no open operator
  task by its `ref`, or answers `agent` for one whose heading gives no ID
  token of its own; the plan's bytes in its own plans folder of the base
  checkout — read there as an ordinary file with no link followed — are not the text
  this call's reading parsed; a `--usage-fallback` folder is not one the reading offers, fails the
  router's folder rule on a routed run, or answers a question `read` does
  not ask; every phase is done; the release groups make no `groups=` key the
  close tooling reads; the base checkout is on no branch, has no commit, or
  holds other uncommitted work with no answer; a path git lists as changed
  there holds a line-end character other than the line feed — a Unicode
  line separator in a file's NAME, shown as it is where `core.quotePath`
  is off — which the journal's readers would take for the start of a line
  of the journal; its branch is one the close
  could not use — a name outside printable ASCII, or one a tag shares, where
  git's short name for the branch is not the name recorded and the close's
  branch guard would park a group after its merge; the run's own branch
  name is one git does not take (`git check-ref-format`); another run builds the same
  plan, or a run that edits the checkout was not answered for; git does not
  ignore `.cursor/loops/`; the worktree's folder cannot be made, or is a
  symbolic link — git would make the worktree wherever it leads; a
  `--read-root` is not a checkout the reading offers; or a path of the run
  could not be carried by a reader that must take it. EACH PATH IS HELD TO
  ITS OWN READER'S RULE, asked of the helper by name: the checkout and the
  worktree's folder are roots of every spawn's manifest (no `;`, no `|`, no
  white space but the ASCII blank, no double quote or control character);
  the plan's path under the worktree is the peer's allow path (letters,
  digits and `._/@+-` — so a blank in the plan's FILE NAME, or in the name
  of a folder on its path within the repository, starts no run,
  where a blank in the checkout's path is fine); and no recorded value
  bound for a command holds a quote, a backslash, `$` or a backtick.
  NOR WHERE A SYMBOLIC LINK STANDS ON THE PLAN'S PATH — at ANY folder of
  its path within the repository or at the plan's own file (for a root
  plan: `.cursor`, `.cursor/plans`, the file), in the base checkout or in the
  committed tree the worktree is checked out from: a write through such a
  link would land wherever it points. NOR WHERE THE COMMITTED TREE HOLDS A
  FOLDER OF THAT PATH AS SOMETHING ELSE — an ordinary file, another
  repository's entry: the worktree would be checked out with it, and the
  plan's folder could not be made beneath it. Those layouts are the Custom
  path's.
  THEN, IN THIS ORDER (Run isolation, creation order):
  1. the base's recorded state — its branch (the full ref, less exactly
     `refs/heads/`, and only where git's short name for it is the same), its
     commit, and `git status --short` as printed, less its last line end
     — the plain command, with no option of this script's, because recovery
     and the merge preflight compare the stored value byte for byte with
     that command's output then (Run isolation; peer round 73 PR-REG-001).
     What the gate counted that this listing leaves out is in the source
     line, by its count;
  2. the claim — the marker `<run id>-active`, made new in the loops folder
     (opened as the last start's is, no link followed), which names the
     plan by its path in the base checkout — and its rescan: a
     run that builds the same plan (the plan at this path, as `plans`
     reads a run's plan), or an unanswered run that edits the
     checkout, refuses;
  3. the source-state gate, on a fresh reading and the answer above;
  4. the name-collision check — the branch `loop/<run id>`, the worktree
     path `<base's parent>/<base's name>-wt/<run id>`, the journal;
  5. THE JOURNAL, `<run id>-isolation`, written whole (state `intent`)
     BEFORE ANY GIT CHANGE; then the branch and the worktree, made by one
     `git worktree add -b`, and the log root (state `created`); then the plan
     copy — the plan as committed, or, where it is untracked or changed in
     the base checkout, its bytes copied in and the base copy kept — and
     state `active`. "Changed" is asked of the TEXTS, not of git's status
     alone: where an index flag on the file hides a local edit from the
     status listing, the plan at the pinned commit is still not the text
     this start read, and the local plan is the one copied; and the text
     the settings line goes into is checked against the text read, either
     way (peer round 72 PR-MED-002). THE WORKTREE HOLDS THE PLAN AT THE
     PATH THE BASE CHECKOUT HAS IT AT — the root plans folder's plan there,
     an app's own plan in that app's own plans folder — and the journal's
     `plan=` is that file. EVERY READ AND WRITE OF THE PLAN IS MADE IN
     THAT PLANS FOLDER OF THE WORKTREE, reached from the worktree one name
     at a time with no link followed at any folder of the path — a folder
     the committed tree does not hold is made on the way — the bytes put in
     a new file of that open
     folder and renamed over the plan's name: no link is ever written
     through, here or at step 6. GIT MAKES THE WORKTREE BENEATH A FOLDER
     THAT IS HELD: the worktrees' folder is made where it is not there and
     opened with no link followed BEFORE git is asked, and the one
     `git worktree add` is run from that descriptor with the run's id as
     its destination — so nothing of the repository is checked out where a
     link at that folder's name leads; a link there stops the step with
     the journal written and no git change. THE WORKTREE'S OWN FOLDER IS
     HELD FROM GIT'S CHECK ON: opened once, beneath the worktrees' folder
     as it is held, with no
     link followed at either name. Git is asked of the folder HELD, not of
     its path: its commit is the run's, its branch is `loop/<run id>` and its
     repository is the base checkout's —
     so another checkout that merely stands at the path, at the same
     commit, is not written in. Its path is then looked at again — a
     link or another folder put there by another writer stops the step —
     and the plans folder is reached from that descriptor, never from the
     path a second time. THE PLAN KEEPS ITS ACCESS BITS: the copy takes the
     base plan's; the settings rewrite gives group and other only what
     both the base plan and the worktree's file give, and leaves the
     owner's as git set them — each given
     to the new file before it takes the name — a plan kept owner-only
     stays so, tracked or not, and one git holds as executable shows no
     mode change. (Between git's checkout and the rewrite a tracked plan is
     as git made it.) No
     row of the journal holds a line-end character inside a value: one
     that would starts no run. The journal's fields are the ones real runs' journals
     hold, in their order; `phases=` runs from the plan's first phase not
     done to its last, and `groups=` is written on a tagged plan.
  A REFUSAL BETWEEN 2 AND 5 REMOVES THE MARKER THIS CALL MADE, and nothing
  else — and so does a failure there that this script did not name. From the
  journal on NOTHING IS REMOVED: a step that fails, named or not, prints what
  was done, then `stopped: at <step> — <why>` with the journal's state, exits
  3, and leaves the run to the Resume contract and the close tooling. This
  script never removes a branch or a worktree, never merges and never pushes.
  AFTER THE RUN EXISTS:
  6. the settings line, written once into the worktree's plan copy (an
     existing line overwritten, never doubled), read back through the
     helper's own discovery, and passed by `config check` run as a program;
  7. the two run-start attestations — `OWNERSHIP: config-snapshot` for
     `high-auto` and for `gates`. The helper builds and validates each
     record (`emit`, which prints the line where it is given no log), and
     this step publishes both in ONE new file, `<run id>-policy.log`, of the
     loops folder it holds open — whole or not at all, and never through a
     link at that name, which an append by the log's path would follow.
     Each is read back from that open folder and must read bound, by the
     function the helper's `attest-check` prints. The journal's state
     changes are written in that same open folder;
  8. the log rotation inside the run's log root (a new root holds nothing to
     rename);
  9. on a scope that binds a grant, THE DRAFT DEPARTURE FILE,
     `<log root>/away-1-departure.md`: every line this script can fill is
     filled — the answers passed here, and what a fast path does not ask
     (`preset` prints those). An answer nobody gave carries its refusing
     value; the usage fallback, which has none, is left out until it is
     settled. What needs judgment is ONE line each that begins `COMPOSER:`
     — replaced by the composer before `away lint` and `away grant`. Its
     task lists, and each `plan line` they give, are read from the
     worktree's plan copy as the settings check passed it. OF AN OPEN
     DECISION (v52.0) it says that the run decides it when it is reached
     and lists the choice — one of a costly-to-undo kind, and one the
     operator keeps, are the composer's to mark, on a `COMPOSER:` line
     written only where a decision is open: this script reads no task's
     words. THE OPERATOR TASKS ANSWERED `agent` are named in it, under what
     the run will do and in the list of open operator tasks. FOR A PLAN
     OUTSIDE THE ROOT PLANS FOLDER it carries one `Records paths:` line that
     names the plan's own folder as a prefix: the records set a merge's
     fix cycle reads is built in for the root plans folder alone. The
     records helper's own test of a declaration is asked first; where it
     refuses the prefix the line is NOT written — one refused entry would
     refuse that whole read — and a `left: records paths` line says so, as
     one does where the folder is admitted and the plan's own file would
     still not class as a records file (the helper's test of a path, asked
     too). A root plan's draft carries no such line. It is
     read back through `away lint`, which may say `item7-section-not-found`
     — the deploy sections are the composer's to write on a scope that
     reaches a merge, and a build-only file holds none — and, with no
     fallback settled, `usage-fallback-missing`; any other word stops the
     step. Attended, with the operator smoke testing, no file is written;
  10. the stored last start, as `last-start store` writes it. Its refusal
     leaves the run whole: the line says why, and the command is printed.
  IT PRINTS one `did:` line per thing done, `run:` lines that carry the run
  id, the first phase key, the worktree, the plan copy, the log root, the
  policy log, the pinned `claude` program and each read root — each value
  alone from the `=` to the line's end — and one `left:` line per thing that
  stays the composer's: the `LOOP_NOTIFY` export, the identity write (it
  needs the composer's own environment), the draft's open lines with the
  lint and grant commands, the operator tasks answered `agent` — named
  once, for the start summary and for the pre-approval record each needs
  after the grant; with no grant, as the skips they then are (v52.0) —
  and the composer's own steps before the first
  spawn. THE GRANT COMMAND'S `scope=` IS THE ANSWERS' CEILING, and the
  line before it says so: the helper records the scope it is given and
  reads nothing of the departure file's own per-token list, so a scope the
  composer's check narrowed is bound with the tokens the completed file
  still marks `in` — and with none left, no grant is bound.
  WHERE THE USAGE FALLBACK IS NOT SETTLED, `left: fallback`
  lines stand between the draft's line and the lint: a profile the operator
  NAMES after this step is set on the run before the grant binds — the
  departure companion's own route (call 1), given as its commands: the
  `OWNERSHIP: config-change key=profile-fallback` record through the
  helper's `emit`, into the run's probe log — the command printed whole,
  once for each folder the reading offers, with the folder quoted as one
  argument — then the `profile-fallback=`
  group on the worktree plan's settings line and its `config check`. The
  fallback in force is the settings line's, never the departure file's
  line; an answer of `none` changes nothing on the run, and is the one
  answer where the reading offers no folder.
  The last line is `start: created run=<run id>`.

THE TWO GUARDS, and the host:
  * LOOP_ROLE set and non-empty marks a spawned role's shell: ONE stderr line
    and exit 2, whatever follows the script's name. A guard against
    accidental use, not a boundary — this script is on no role's grant list.
  * LOOP_SEAT set and non-empty marks a watcher takeover's shell: refused,
    exit 2, on every subcommand.
  * A Windows host is not served until this script's suite has passed on one
    (the plan's T10.5): ONE stderr line, exit 3, and the Custom path is used.

DIAGNOSTICS: standard error only. A usage error is `REFUSE: start: refused:
<reason>` with an `EXPECTED:` line, exit 2. Anything else that stops a
subcommand is ONE line, `start: <what>: <reason>`, exit 3 — or exit 4 for a
settings line the check does not pass.
"""
import binascii
import contextlib
import errno
import hashlib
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
import time
import unicodedata
from pathlib import Path

try:
    import fcntl
except ImportError:         # a host without it is not served (the last start's lock, and the script as a whole on Windows)
    fcntl = None

START_SCHEMA = 1
HELPER_NAME = "loop-journal.py"
SETUP_NAME = "loop-setup.py"
LAUNCHER_NAME = "loop-peer-launcher.py"
PROBE_PARTS = (".cursor", "bootstrap", "probe-models.py")
LAST_START_NAME = "last-start.json"
LAST_START_VERSION = 1
LAST_START_CAP = 1 << 20
LOCK_WAIT_S = 15.0          # how long a store waits for another store of the same checkout to finish
PLAN_CAP = 64 << 20
PROBE_CAP = 16 << 20
PROBE_TIMEOUT_S = 420.0
CALL_TIMEOUT_S = 20.0
LIST_CAP = 50
BLOCK_CAP = 1600
ROUTER_COMMAND = "claude-switch-route"
ROUTE_VERSION = "route_schema 1"

ROLE_REFUSAL = ("REFUSE: loop-start is the composer's and the operator's set-up tool — LOOP_ROLE is set in this environment, "
                "which marks a spawned role's shell; nothing was read or written")
SEAT_REFUSAL = "takeover: a takeover's shell starts no run and stores no start at this version"
HOST_REFUSAL = ("start: not-served: this host is Windows, where the start script's suite has not been read — "
                "use the Custom path (/execute-loop custom)")

USAGE = ("python3 scripts/loop-start.py read --base </abs main checkout> [--plan <plan>] [--probe-timeout <seconds>] | "
         "preset --path standard|architect|last [--base </abs main checkout>] [--executor-model <m> --executor-effort <e> "
         "--peer-model <m> --peer-effort <e> [--delegate-model <full id> --delegate-effort <e>] "
         "[--executor-profile <identity> [--executor-profile-dir </abs>]] [--profile-fallback </abs>] [--router on]] | "
         "last-start show --base </abs main checkout> | "
         "last-start store --base </abs main checkout> --plan </abs plan> --iso <run id> --path standard|architect|custom|last "
         "--how-far attended|merge|staging|production --smoke agent|operator [--sign-in <surface> ...] [--shape <command shape> ...] | "
         "write --base </abs main checkout> --plan <plan> --path standard|architect|last [--last-run <run id>] "
         "[--how-far attended|merge|staging|production --smoke agent|operator --executor-model <m> --executor-effort <e> "
         "--peer-model <m> --peer-effort <e> [--delegate-model <full id> --delegate-effort <e>]] [--base-changes leave] "
         "[--beside <run id> ...] [--read-root </abs> ...] [--usage-fallback none|</abs>] [--operator-merge yes|no|none-listed] [--plan-seen <digest>] "
         "[--sign-in <surface>=done|skip ...] [--operator-task <ref>=done|skip|agent ...] [--shape <command shape> ...] "
         "[--probe-timeout <seconds>]")

PATHS = ("standard", "architect", "last", "custom")
FAST_PATHS = ("standard", "architect")
STORE_PATHS = ("standard", "architect", "custom", "last")
HOW_FAR = ("attended", "merge", "staging", "production")      # D8, question 1: the rungs, narrowest first
RUNG_TOKENS = {"attended": (), "merge": ("merge",), "staging": ("merge", "staging"),
               "production": ("merge", "staging", "production")}
SMOKE = ("agent", "operator")                                  # D8, question 2
STORED_ROLES = ("executor", "peer", "delegate", "advisor")    # every role group a settings line can hold (D13: each role's)
ROLE_FIELDS = ("backend", "model", "effort")

# --- THE PRESET VALUES (D9) — this script is their one owner -----------------------------------------
# what both fast paths write on the settings line, in the line's order, after the role groups and `architect=`.
# TWO REVIEWER ROUNDS (v52.0, plan-loop-decide-in-place Decision 9): `peer:2` is a code pass's default cap. Same as last
# run writes these values too — the stored last start holds no cap — so a repeat of a run whose line read `peer:5` writes
# two; a run already started keeps the value on its own line (a plan that has a run is started no second time)
PRESET_SETTINGS = (
    ("cadence", "every-phase"), ("caps", "review:3,peer:2"), ("gates", "executor"), ("cap-raise", "executor"),
    ("high-auto", "on"), ("peer-max", "12"), ("notify", "action-only"), ("scope", "all"), ("autocommit", "on"),
    ("isolation", "worktree"), ("merge", "off"), ("monitor-delivery", "auto"), ("perms", "scoped"), ("liveness", "10"),
)
PRESET_BACKENDS = (("executor", "claude-p"), ("peer", "codex"), ("delegate", "claude-p"))
PRESET_ARCHITECT = {"standard": "off", "architect": "on"}
PRESET_DELEGATION = "conservative"
PRESET_SUBAGENT = "loop-delegate"
NOT_ASKED = (
    "cloud host — none: a fast path is a local run, and no persist= key is written",
    "monitor delivery — monitor-delivery=auto",
    "accounts — the worker's account is the ranker's pick, and profile-fallback= the ranker's pick with that account removed; "
    "where the ranker picks none — there is no other account, or none it will recommend — the usage fallback is the second screen's question",
    "router — router=on where the route program is detected and its checks pass; otherwise the key is absent",
    "delegation — delegation=conservative on Architect on; absent on Standard",
    "the advisor — none",
    "the deploy lines — a rung that reaches a merge or a deploy is the operator's confirmation of them as the composer reads them; "
    "they are printed in the start summary, never asked",
    "a collision with another run's marker — the start proceeds when every other claimant is a worktree run, and says so; "
    "a branch or none run is asked before anything is created",
)
DEPARTURE = (
    "Watcher takeover: off",
    "Ungated merge: merge",
    "Pre-approval: records-merge yes",
    "Pre-approval: pr-fix-cycles yes limit=3",
    "Pre-approval: ci-advisory-fix yes",
    "Pre-approval: foreign-merge yes",
    "Pre-approval: operator-merge — the second screen's answer for each merge the plan lists; with none listed, no (nothing listed)",
    "Unpinned production accepted: yes — on each production path, when the rung is through production",
)
FIXED_SHAPES = ("Bash(python3 scripts/loop-journal.py emit:*)", "Bash(python3 scripts/loop-journal.py escape-check:*)", "Bash(date:*)")

# flags per subcommand: one value, repeatable
GRAMMAR = {
    "read": (("--base", "--plan", "--probe-timeout"), ()),
    "preset": (("--path", "--base", "--executor-model", "--executor-effort", "--peer-model", "--peer-effort", "--delegate-model",
                "--delegate-effort", "--executor-profile", "--executor-profile-dir", "--profile-fallback", "--router"), ()),
    "last-start show": (("--base",), ()),
    "last-start store": (("--base", "--plan", "--iso", "--path", "--how-far", "--smoke"), ("--sign-in", "--shape")),
    "write": (("--base", "--plan", "--path", "--last-run", "--how-far", "--smoke", "--executor-model", "--executor-effort", "--peer-model", "--peer-effort",
               "--delegate-model", "--delegate-effort", "--base-changes", "--usage-fallback", "--operator-merge", "--plan-seen", "--probe-timeout"),
              ("--beside", "--read-root", "--sign-in", "--operator-task", "--shape")),
}
WRITE_PATHS = ("standard", "architect", "last")
DRAFT_NAME = "away-1-departure.md"      # the file the run's FIRST grant reads (the helper's own name for it)
# the line the write step prints before the grant command: the command's scope is the answers' ceiling, never more
SCOPE_NOTE = ("left: the grant's scope — `scope=%s` on the next line is the answers' CEILING. If your own check narrowed it, bind the "
              "tokens the completed departure file still marks `in`, in the same order, in its place; with no token left bind NO "
              "grant — the run goes on attended and the departure file is not used")
# what a recorded value bound for a command may not hold (Run isolation, the journal: such a value makes the record ambiguous)
RUN_UNSAFE_RE = re.compile(r"[\"'\\$`\x00-\x1f\x7f]")
SUFFIX_RE = re.compile(r"\s*\([^()]*\)[^()]*\Z")      # a phase heading's LAST parenthesised group, with whatever label follows it
STAGE_WORD_RE = re.compile(r"stage-(?=[0-9])")        # a `stage-<N>`-shaped word of a heading's own: never written into `phases=`
ANSWER_FLAGS = ("--executor-model", "--executor-effort", "--peer-model", "--peer-effort")
GIT_PLACE_NAMES = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY",
                   "GIT_NAMESPACE", "GIT_PREFIX")
ISO_RE = re.compile(r"\A[A-Za-z0-9][A-Za-z0-9._-]{0,159}\Z")
PLACE_REF_RE = re.compile(r"\Astage-[0-9]+\.task-[0-9]+\Z")      # an operator task named by its place: never taken from a task's own label
SURFACE_RE = re.compile(r"\A[A-Za-z0-9][A-Za-z0-9 ._:/@-]{0,79}\Z")
PHASE_RE = re.compile(r"\A(?:(?:Phase|Step)\s+\S|Hardening stage\b)")    # `Hardening stage` is the plan template's own heading for Step H
TASK_RE = re.compile(r"\A- \[[ xX]\] ")
TAG_RE = re.compile(r"(?<![A-Za-z0-9-])PR-[A-Za-z0-9]+\b")
PAREN_RE = re.compile(r"\(([^()]*)\)")
# what a spawn's read root may not hold in its path — the builder's own rule for `--read-root` (scripts/loop-spawn.py; the
# suite pins that line of its source): `;` and `|` on every host, `:` off Windows
ROOT_REFUSED_CHARS = ";|" + ("" if os.name == "nt" else ":")
# a recorded choice IN ITS PLACE, on a task line with its indentation taken off: one optional list marker, the label (bold
# allowed, or alone in a code span), then an option and its date in brackets — formatting inside the value allowed
CHOSEN_RE = re.compile(r"\A(?:[-*+][ \t]+)?(?:\*\*|__)?(?:`Chosen:`|Chosen:)(?:\*\*|__)?[ \t]*\S.*?\(\d{4}-\d{2}-\d{2}[);]")
EFFORT_TOKEN_RE = re.compile(r"\A[A-Za-z0-9][A-Za-z0-9._-]{0,39}\Z")  # an effort is ONE token of a settings line (it is written bare)
ABS_PATH_RE = re.compile(r"(?<![A-Za-z0-9_.~$<{/-])(~?/[A-Za-z0-9._@+-]+(?:/[A-Za-z0-9._@+-]+)+)")
# the same path in plain text, carried on THROUGH `:`, `;` and `|` — tried first where one of them stands in it, and taken
# only where it lies in a checkout whose own root holds one (`read_roots`); every other `:` after a path ends the path
LONG_PATH_RE = re.compile(r"(?<![A-Za-z0-9_.~$<{/-])(~?/[A-Za-z0-9._@+:;|-]+(?:/[A-Za-z0-9._@+:;|-]+)+)")
# the plain pattern's further components, after a name read on past a character outside ASCII (`read_roots`, `grown`)
TAIL_RE = re.compile(r"(?:/[A-Za-z0-9._@+-]+)*")
# the beginning of a path the plain pattern cannot match at all: no component, or one, and then a component that BEGINS
# outside ASCII (`/élan/…`, `/home/élan/…`, `~/élan/…`) — or a FIRST component cut inside its name at such a character
# (`~/données/…`, `/données/…`; peer round 72 PR-LOW-001) — read on from there by what the folders hold (`read_on`)
EARLY_PATH_RE = re.compile(r"(?<![A-Za-z0-9_.~$<{/-])(~?(?:/[A-Za-z0-9._@+-]+)?(?=/[^\x00-\x7f])|~?/[A-Za-z0-9._@+-]+(?=[^\x00-\x7f]))")
# a checkout named by its own folder straight under the home folder, `~/project` and nothing after it (peer round 73
# PR-LOW-002): ONE whole component, which the plain pattern — two components — cannot match. Home-relative only: the
# absolute form, `/project`, would take every slash command a plan names (`/review`) for a path to look up
ONE_PATH_RE = re.compile(r"(?<![A-Za-z0-9_.~$<{/-])(~/[A-Za-z0-9._@+-]+)(?!/?[A-Za-z0-9._@+-])(?![:;|])(?![^\x00-\x7f])")
DONE_MARK = "\U0001F7E9"
FENCE = "`" * 3
SYSTEM_ROOTS = ("/usr", "/etc", "/bin", "/sbin", "/lib", "/lib64", "/opt", "/var", "/proc", "/sys", "/dev", "/run", "/boot")
# THE DELEGATE'S MODEL IS A FULL MODEL ID (peer round 40 PR-MED-002). This is the script's mechanical floor, not the pin
# contract's whole test (that stays Preflight step 5's): a full id holds a hyphen and a digit (`claude-opus-5-5`), and a
# bare alias (`opus`, `sonnet[1m]`) holds neither together — an alias is resolved to its full id before it is written.
FULL_ID_RE = re.compile(r"\A(?=[^-]*-)(?=\D*\d)[A-Za-z0-9][A-Za-z0-9._:@\[\]-]*\Z")
PEER_ROOTS = ("/tmp",)      # the launcher's peer-writable roots, beside TMPDIR (the close table's topology check)
PLAN_FOLDER = ".cursor/plans"      # the root plans folder, by its path within the repository
# A PLAN OUTSIDE THE ROOT PLANS FOLDER (plan-master-check-and-nested-plans, Decision 9): a `.md` file directly in a folder
# named `.cursor/plans` beneath at least one folder of the repository. WHICH ONES THERE ARE IS ASKED OF GIT — the glob is a
# pathspec of one `git ls-files` query (`nested_plans`) — and never found by walking the disk, which would find the copy
# of every plan that each linked worktree inside the repository's folder holds
PLANS_GLOB = ":(glob)**/%s/*.md" % PLAN_FOLDER
NESTED_PLAN_RE = re.compile(r"\A(?:[^/]+/)+%s/[^/]+\.md\Z" % re.escape(PLAN_FOLDER))


# --- output ------------------------------------------------------------------------------------------

def _configure_std_streams():
    for name in ("stdout", "stderr"):
        s = getattr(sys, name, None)
        if s is None or not hasattr(s, "reconfigure"):
            continue
        try:
            s.reconfigure(encoding="utf-8", newline="\n")
        except Exception:
            pass


def _stderr_line(line):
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
    """A usage error: nothing read past the command line, nothing written."""
    _stderr_line("REFUSE: start: refused: %s" % what)
    _stderr_line("EXPECTED: %s" % USAGE)
    sys.exit(2)


def stop(what, why, code=3):
    """ONE stderr line and the exit: `start: <what>: <why>`. White space is
    made one blank, and every other control character a `?` — Unicode's
    control class whole: the ASCII ones, DEL and the C1 range (peer round
    24 PR-LOW-009), which `_clean`, a test of ASCII controls, does not
    hold; a letter outside ASCII is none, and keeps its spelling. A reason
    may carry a plan's path as the repository spells it, from a step that
    comes before the test of that path's names (`plan_name_problem`)."""
    said = " ".join(str(why).split())[:600]
    _stderr_line("start: %s: %s" % (what, "".join("?" if unicodedata.category(ch) == "Cc" else ch for ch in said)))
    sys.exit(code)


def _clean(value):
    return isinstance(value, str) and not any(ord(ch) < 0x20 or ord(ch) == 0x7f for ch in value)


def _plain(value, limit=400):
    """A value that may stand in a quoted settings value or a stored line:
    text with no control character, no double quote and no line break."""
    return _clean(value) and 0 < len(value) <= limit and '"' not in value and value.strip() == value


def _plain_or(value, word="a key that cannot be printed"):
    """A text for a printed line: itself when it is plain, else a fixed word."""
    return value if _plain(value) else word


def _same(a, b):
    return os.path.normcase(os.path.realpath(a)) == os.path.normcase(os.path.realpath(b))


# --- the command line ----------------------------------------------------------------------------------

def parse_argv(argv):
    # the usage is printed only where a subcommand, a verb or the first flag's name stands — never for a flag's value
    asks = (["--help"], ["-h"])
    if (argv[:1] in asks or (argv[:1] and argv[0] in ("read", "preset", "last-start", "write") and argv[1:2] in asks)
            or (argv[:1] == ["last-start"] and argv[1:2] in (["show"], ["store"]) and argv[2:3] in asks)):
        sys.stdout.write(__doc__)
        sys.exit(0)
    if not argv or argv[0] not in ("read", "preset", "last-start", "write"):
        refuse("the first word is one of read, preset, last-start, write")
    sub, rest = argv[0], list(argv[1:])
    if sub == "last-start":
        if not rest or rest[0] not in ("show", "store"):
            refuse("last-start takes one verb: show, store")
        sub, rest = "last-start " + rest[0], rest[1:]
    single, multi = GRAMMAR[sub]
    flags = {}
    i = 0
    while i < len(rest):
        tok = rest[i]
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
    need_base = sub != "preset" or flags.get("--path") == "last"
    if need_base and "--base" not in flags:
        refuse("--base </abs main checkout> is required")
    if "--base" in flags:
        if not os.path.isabs(flags["--base"]):
            refuse("--base must be an absolute path")
        flags["--base"] = os.path.normpath(flags["--base"])
        if not os.path.isdir(flags["--base"]):
            refuse("--base %s is not a directory" % flags["--base"])
    return sub, flags


def _choice(flags, name, allowed):
    value = flags.get(name)
    if value is None:
        refuse("%s is required: %s" % (name, " | ".join(allowed)))
    if value not in allowed:
        refuse("%s is one of %s" % (name, " | ".join(allowed)))
    return value


# --- the files beside this one -------------------------------------------------------------------------

def load_file(path, module_name):
    """A script loaded by path under a module name that is not `__main__`,
    writing no bytecode beside it. Raises on any failure."""
    saved = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec = importlib.util.spec_from_file_location(module_name, str(path))
        if spec is None or spec.loader is None:
            raise ImportError("no import spec")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    except SystemExit:
        raise ImportError("the script exited while it was loaded")
    finally:
        sys.dont_write_bytecode = saved
    return mod


def _own_dir():
    return Path(__file__).resolve().parent


def load_helper():
    try:
        return load_file(_own_dir() / HELPER_NAME, "loop_journal_runtime")
    except Exception as e:
        stop("not-read", "scripts/%s beside this script could not be loaded (%s) — an install where only one of the two files "
             "was updated" % (HELPER_NAME, type(e).__name__))


def probe_path(base):
    return os.path.join(base, *PROBE_PARTS)


def _said(e):
    return " ".join(str(e).split())[:200] or type(e).__name__


def captured(fn, *args):
    """(exit code, stdout text, stderr text) of one in-process command of a
    script beside this one — its prints read, its exit caught."""
    out, err, code = io.StringIO(), io.StringIO(), 0
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            got = fn(*args)
            code = got if isinstance(got, int) else 0
        except SystemExit as e:
            code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    return code, out.getvalue(), err.getvalue()


def git(base, *args):
    """(exit code, standard output) of one read-only git query in a folder;
    (None, "") when git could not be run or did not answer. Every query is
    made with `--no-optional-locks`: a `git status` otherwise takes the
    index lock and rewrites `.git/index` when a tracked file's stat data is
    stale — a write by a step that writes nothing, and a lock another
    session's git command in the checkout can fail on (peer round 40
    PR-LOW-002)."""
    env = dict((k, v) for k, v in os.environ.items() if k not in GIT_PLACE_NAMES)
    try:
        p = subprocess.run(["git", "--no-optional-locks", "-C", base] + list(args), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.DEVNULL, timeout=30, env=env)
    except (OSError, subprocess.SubprocessError):
        return None, ""
    return p.returncode, p.stdout.decode("utf-8", "replace")


def git_at(dir_fd, *args):
    """(exit code, standard output) of one read-only git query asked OF AN
    OPEN FOLDER (peer round 50 PR-MED-002): git's working directory is set
    from the descriptor, in the child and before git starts, so the answer
    is of the folder that is HELD — whatever its path names by then. (None,
    "") when git could not be run or did not answer."""
    env = dict((k, v) for k, v in os.environ.items() if k not in GIT_PLACE_NAMES)
    try:
        p = subprocess.run(["git", "--no-optional-locks"] + list(args), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.DEVNULL, timeout=30, env=env, preexec_fn=lambda: os.fchdir(dir_fd))
    except (OSError, subprocess.SubprocessError):
        return None, ""
    return p.returncode, p.stdout.decode("utf-8", "replace")


def base_problem(base):
    """None when --base is its own real path, the MAIN checkout of its
    repository, and holds this copy of the script — else the reason."""
    if os.path.realpath(base) != base:
        return "--base %s is not the checkout's real path (%s); pass the real path" % (base, os.path.realpath(base))
    own = str(_own_dir().parent)
    if not _same(own, base):
        return "this copy of the script belongs to the checkout %s, not to --base; run the main checkout's own copy" % own
    code, out = git(base, "rev-parse", "--path-format=absolute", "--git-common-dir")
    common = out.rstrip("\r\n").rstrip("/\\")
    if code is None:
        return "git could not be run; the main checkout was not checked"
    if code != 0 or not common or not _clean(common):
        return "--base %s is not a git checkout" % base
    if os.path.basename(common) != ".git" or not _same(os.path.dirname(common), base):
        return "--base %s is not the main checkout of its repository (its git folder is %s); a run starts from the main checkout" % (base, common)
    return None


LAST_RUNNER_ERROR = [None]      # what the runner said of its own failure (exit 125) on the last call, for the line that reports it


def exit_word(code):
    """`exited <n>`, with the runner's own reason beside its exit 125."""
    why = LAST_RUNNER_ERROR[0] if code == 125 else None
    return "exited %s%s" % (code, " (the bounded runner: %s)" % " ".join(str(why).split())[:160] if why else "")


def bounded(rt, argv, timeout, cwd=None, cap=PROBE_CAP):
    """One command under the records helper's bounded runner: (exit code,
    stdout bytes). The streams are the runner's capture files, read here up
    to `cap` and closed. The disposition is the exit code's alone, as the
    runner's own rule has it: 125 is the runner's failure — a census it could
    not take among them — whatever the command printed."""
    code, _elapsed, _timed, _killed, out_f, err_f, runner_error = rt.bounded_run(list(argv), timeout, cwd=cwd)
    LAST_RUNNER_ERROR[0] = runner_error
    data = b""
    try:
        if out_f is not None:
            data = out_f.read(cap + 1)
    except (OSError, ValueError):
        data = b""
    finally:
        for f in (out_f, err_f):
            if f is not None:
                with contextlib.suppress(OSError, ValueError):
                    f.close()
    return code, data[:cap]


# --- the probe ---------------------------------------------------------------------------------------------

def run_probe(base, rt, timeout):
    """The probe script's one document: (document, status, detail) — status
    ok | failed | timeout | schema-skew."""
    path = probe_path(base)
    if not os.path.isfile(path):
        return None, "failed", "%s is not there" % "/".join(PROBE_PARTS)
    argv = [sys.executable, path, "--usage", "--plans-dir", os.path.join(base, ".cursor", "plans")]
    try:
        code, data = bounded(rt, argv, timeout, cwd=base)
    except Exception as e:
        return None, "failed", "the probe could not be run (%s)" % _said(e)
    if code in (124, 137):
        return None, "timeout", "the probe did not end within %d s" % int(timeout)
    if code != 0:
        return None, "failed", "the probe %s" % exit_word(code)
    try:
        doc = json.loads(data.decode("utf-8"))
    except (ValueError, UnicodeDecodeError, RecursionError):
        return None, "failed", "the probe did not print one JSON document"
    schema = doc.get("probe_schema") if isinstance(doc, dict) else None
    if isinstance(schema, bool) or schema != 1:
        return None, "schema-skew", ("the probe printed probe_schema %r where this script reads 1 — the skill and the script are of "
                                     "different versions; re-run the bootstrap UPDATE ONLY, then start again" % (schema,))
    return doc, "ok", ""


def _dict(value):
    return value if isinstance(value, dict) else {}


def _list(value):
    return value if isinstance(value, list) else []


# --- plans ---------------------------------------------------------------------------------------------------

def read_text(path, cap=PLAN_CAP):
    """A regular file's text, undecodable bytes replaced, every line end one
    newline — or None when it cannot be read within the cap."""
    try:
        fd = os.open(path, os.O_RDONLY | getattr(os, "O_NONBLOCK", 0))
    except OSError:
        return None
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode) or st.st_size > cap:
            return None
        with os.fdopen(fd, "rb") as fh:
            fd = None
            data = fh.read(cap + 1)
    except OSError:
        return None
    finally:
        if fd is not None:
            os.close(fd)
    if len(data) > cap:
        return None
    return text_of(data)


def text_of(data):
    """A file's bytes as the text every reading here is made of: undecodable
    bytes replaced, every line end one newline."""
    return data.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n")


def inline_spans(line):
    """One line as its pieces, in order: [(is_span, text, raw)]. THE ONE
    READER OF INLINE CODE SPANS (peer round 44 PR-MED-002), by Markdown's own
    rule: a run of backticks opens a span that the NEXT RUN OF THE SAME
    LENGTH closes — so a double-backtick span may hold a single backtick,
    and two backticks side by side are not an empty span. `text` is a
    span's contents or a stretch of plain text; `raw` is the piece as it
    stands in the line, delimiters included. A run with no run of its
    length after it is plain text."""
    pieces, i, n = [], 0, len(line)
    while i < n:
        if line[i] != "`":
            j = line.find("`", i)
            j = n if j < 0 else j
            pieces.append((False, line[i:j], line[i:j]))
            i = j
            continue
        j = i
        while j < n and line[j] == "`":
            j += 1
        run, k, close = j - i, j, -1
        while k < n:
            k = line.find("`", k)
            if k < 0:
                break
            e = k
            while e < n and line[e] == "`":
                e += 1
            if e - k == run:
                close = k
                break
            k = e
        if close < 0:
            pieces.append((False, line[i:j], line[i:j]))
            i = j
        else:
            pieces.append((True, line[j:close], line[i:close + run]))
            i = close + run
    return pieces


def outside_spans(line):
    """The line's text outside its inline code spans, each span left as one
    blank: what a label, a release tag or any other marker is read from — an
    inline example changes none of them."""
    return "".join(" " if is_span else text for is_span, text, _raw in inline_spans(line))


def heading_tag(heading):
    """(tag, own group?) of one phase heading — the release-group rule: the
    first `PR-<token>` inside the heading's LAST parenthesised group, outside
    code spans; a suffix naming two or more tokens is its own group."""
    groups = PAREN_RE.findall(outside_spans(heading))
    if not groups:
        return None, False
    tokens = TAG_RE.findall(groups[-1])
    return (tokens[0], len(tokens) > 1) if tokens else (None, False)


def _task_id(text):
    body = text
    for mark in ("\U0001F7E5", "\U0001F7E8", DONE_MARK):
        body = body.replace(mark, "")
    head = body.strip().split(":", 1)[0].strip()
    return head if 0 < len(head) <= 40 and ":" in body else ""


def _labelled(block, label):
    return any(re.search(r"(?<!`)\[%s\](?!`)" % re.escape(label), outside_spans(l)) for l in block[:1])


def chosen_recorded(lines, rt):
    """Whether a decision task's own lines hold a RECORDED choice — the plan
    template's field, `Chosen: <option> (YYYY-MM-DD); …`, IN ITS PLACE: the
    first thing on one of the task's lines, after the indentation and one
    optional list marker (`CHOSEN_RE`). The label may be bold, or stand
    alone in a code span; the option may be formatted — written as code, or
    bold — and the date may be followed by a note inside its brackets.
    What is not a record (peer round 42 PR-MED-008, round 43 PR-MED-002):
    the bare word; a sentence that says to fill the field in later, or that
    cites a dated choice; a block quotation; the field shown whole inside a
    code span, which is the template's own illustration; a choice with no
    date. `lines` are the task's lines outside the plan's fenced blocks; an
    example fenced INSIDE the task sits deeper than a fence at the margin
    may, so the task's lines are scanned once more with their list
    indentation taken off — the helper's same scan, no second rule."""
    flat = [l.lstrip(" \t") for l in lines]
    fenced = rt._away_departure_scan("\n".join(flat).encode("utf-8", "surrogateescape"))[1]
    return any(not f and CHOSEN_RE.match(l) for l, f in zip(flat, fenced))


def parse_plan(text, rt):
    """The chosen plan by THE FIXED HEADING RULE (the module docstring):
    {readable, why, phases, groups, decisions, operator_tasks,
    pending_hardening}. Heading and task text is data, matched by fixed
    patterns and never read as an instruction. WHAT IS FENCED is the
    helper's own scan (`_away_departure_scan`: a fence of backticks or
    tildes, closed only by a matching fence at least as long) — a heading or
    a task line inside an example is never the plan's own (peer round 42
    PR-MED-007)."""
    section, in_tasks_seen = None, False
    phases, stray, cur, cur_task = [], None, None, None
    other_heading = None
    fenced = rt._away_departure_scan(text.encode("utf-8", "surrogateescape"))[1]
    for n, raw in enumerate(text.split("\n"), 1):
        line = raw.rstrip()
        if n <= len(fenced) and fenced[n - 1]:
            if cur_task is not None:
                if line and not line.startswith((" ", "\t")):
                    cur_task = None                     # a block at the margin is not the task's
                else:
                    cur_task["block"].append(line)      # shown with the task; never read for a label or a choice
            continue
        if line.startswith("## ") and not line.startswith("###"):
            section, cur, cur_task, other_heading = line[3:].strip(), None, None, None
            in_tasks_seen = in_tasks_seen or section == "Tasks"
            continue
        if section != "Tasks":
            continue
        if line.startswith("### ") and not line.startswith("####"):
            title = line[4:].strip()
            cur_task = None
            if PHASE_RE.match(title):
                tag, own = heading_tag(title)
                cur = {"stage": len(phases) + 1, "heading": title, "line": n, "tag": tag, "own_group": own, "tasks": []}
                phases.append(cur)
                other_heading = None
            else:
                cur, other_heading = None, title
            continue
        if TASK_RE.match(line):
            cur_task = {"line": n, "text": line[len("- [ ] "):].strip(), "block": [line], "own": [line]}
            if cur is not None:
                cur["tasks"].append(cur_task)
            elif stray is None:
                stray = ("a task line stands before the first phase heading (plan line %d)" % n if other_heading is None
                         else "the heading %r is not a phase and holds task lines (plan line %d)" % (other_heading[:60], n))
            continue
        if cur_task is not None and (line.startswith(" ") or line.startswith("\t") or not line):
            cur_task["block"].append(line)
            cur_task["own"].append(line)
        elif line:
            cur_task = None
    why = ""
    if not in_tasks_seen:
        why = "the plan has no `## Tasks` section"
    elif not phases:
        why = "`## Tasks` holds no `### Phase …`, `### Step …` or `### Hardening stage` heading — a flat task list is grouped by judgment"
    elif stray is not None:
        why = stray
    out = {"readable": not why, "why": why, "phases": [], "groups": [], "decisions": [], "operator_tasks": [],
           "pending_hardening": []}
    if why:
        return out
    group, last_tag = -1, None
    for ph in phases:
        tasks = ph["tasks"]
        for t in tasks:
            # THE STATUS MARK IS READ IN ITS PLACE (peer round 43 PR-MED-003): the first thing after the checkbox, where the
            # plan template puts it. A green mark further along is part of the title — a task that DESCRIBES the mark is not done
            t["done"] = t["text"].startswith(DONE_MARK)
            t["operator"] = _labelled(t["block"], "operator")
        ph["done"] = all(t["done"] or t["operator"] for t in tasks)
        tag = ph["tag"]
        # a new group: the first phase; a heading that is its own group; a tag that differs from the one before — or
        # any tag after a heading that was its own group. An untagged phase joins the group before it.
        if group < 0 or ph["own_group"] or (tag is not None and (tag != last_tag or out["groups"][group]["own"])):
            out["groups"].append({"name": tag or "untagged", "stages": [], "own": ph["own_group"]})
            group += 1
        if tag is not None:
            last_tag = tag
        out["groups"][group]["stages"].append(ph["stage"])
        out["phases"].append({"stage": ph["stage"], "heading": ph["heading"], "line": ph["line"], "tag": tag, "group": group + 1,
                              "tasks": len(tasks), "open": sum(1 for t in tasks if not t["done"]), "done": ph["done"]})
        for place, t in enumerate(tasks, 1):
            if t["done"]:
                continue
            entry = {"id": _task_id(t["text"]), "line": t["line"], "stage": ph["stage"], "text": t["text"][:400],
                     "block": "\n".join(t["block"])[:BLOCK_CAP]}
            if _labelled(t["block"], "pending-hardening"):
                out["pending_hardening"].append(entry)
            if _labelled(t["block"], "decision") and not chosen_recorded(t["own"], rt):
                out["decisions"].append(entry)
            if t["operator"]:
                out["operator_tasks"].append(dict(entry, ref="stage-%d.task-%d" % (ph["stage"], place)))
    # EVERY OPERATOR TASK HAS A NAME OF ITS OWN TO BE ANSWERED BY (peer round 50 PR-LOW-001) — its `ref`: the task's id where
    # that names it alone and can stand on a command line and an answer line; else its PLACE, `stage-<N>.task-<k>` — the
    # phase's position in the plan and the task's among that phase's tasks, which the settings line does not move. A task
    # with no label before a colon, and each of two tasks headed alike, is answered by its place.
    # WHETHER AN `agent` ANSWER COULD BE RECORDED FOR IT (round 49 PR-LOW-003; round 50 PR-LOW-002) — `agent_recordable`: the
    # answer is honoured by ONE pre-approval record whose `path=` is the task's ID token, so the id must be a token the
    # helper's own pattern takes (`PREAPPROVAL_PATH_RE`, asked by its name) and the task's alone. That is the RECORD's test
    # and no more: whether the ACT may be the agent's is the departure companion's item 2, and the composer's to apply
    ids = [t["id"] for t in out["operator_tasks"]]
    for t in out["operator_tasks"]:
        alone = ids.count(t["id"]) == 1
        if alone and _plain(t["id"], 40) and not PLACE_REF_RE.match(t["id"]):
            t["ref"] = t["id"]
        t["agent_recordable"] = alone and bool(rt.PREAPPROVAL_PATH_RE.match(t["id"]))
    first_open = next((p["group"] for p in out["phases"] if not p["done"]), None)
    for i, g in enumerate(out["groups"], 1):
        g.pop("own")
        g["current"] = i == first_open
        g["done"] = all(p["done"] for p in out["phases"] if p["group"] == i)
    return out


def plan_digest(text):
    """THE PLAN'S TEXT, NAMED (peer round 71 PR-MED-001) — the SHA-256 of the text `read` parsed, in hex. `read` prints it
    as `plan.digest`; an answer that was given ON the plan's text — the yes for the merges it lists — names it back to
    `write` (`--plan-seen`), which starts nothing where the plan is another text by then."""
    return hashlib.sha256(text.encode("utf-8", "replace")).hexdigest()


def plan_key(value):
    """The plan key of a journal's plan= path: the part after `/.cursor/plans/`."""
    if not isinstance(value, str) or "/.cursor/plans/" not in "/" + value.replace("\\", "/"):
        return None
    return ("/" + value.replace("\\", "/")).rsplit("/.cursor/plans/", 1)[1] or None


def plan_rel_of(plan):
    """A plan's path within the repository, `/` between its parts, from the
    name `read` prints for it (Decision 10): a name that holds a `/` is that
    path; a bare file name is the root plans folder's plan of that name."""
    return plan if "/" in plan else "%s/%s" % (PLAN_FOLDER, plan)


def run_plan_rel(value, roots):
    """THE PART OF A RECORDED `plan=` PATH BENEATH A ROOT — the first of
    `roots` that holds it, whole folder names only — or None where none
    does: a value that is no text, a relative path, a path under none of
    them. No disk is read here; which roots a run's records give, and what
    is made of the answer, is `placed_plan`."""
    if not isinstance(value, str):
        return None
    path = value.replace("\\", "/")
    for root in roots:
        top = root.replace("\\", "/").rstrip("/") if isinstance(root, str) else ""
        if top and path.startswith(top + "/"):
            return path[len(top) + 1:] or None
    return None


def inner_checkout(base, rel):
    """ANOTHER CHECKOUT STANDING INSIDE THE BASE CHECKOUT'S FOLDER, on the way
    to `rel` — a linked worktree kept there, a nested repository, a
    submodule: the first folder of that path that holds a `.git` of its own,
    by its path within the base, or None. The last name of `rel`, the file,
    is not looked at."""
    at, parts = base, rel.split("/")
    for n, part in enumerate(parts[:-1], 1):
        at = os.path.join(at, part)
        if os.path.lexists(os.path.join(at, ".git")):
            return "/".join(parts[:n])
    return None


def placed_plan(value, worktree, base):
    """WHERE A RUN'S RECORDS PLACE ITS PLAN (Decision 11) — the plan's path
    within the run's own checkout (`run_plan_rel`), or None. Under the
    journal's `worktree=`: the rest of the recorded path. Else under THIS
    base checkout, where a `branch` or `none` run and every marker stand —
    unless a folder on the way holds a `.git` of its own (`inner_checkout`):
    the path then lies in another checkout that stands inside the base's
    folder, whose root the records did not give, and it places the plan
    nowhere. NOR IS A PATH PLACED THAT IS NOT SPELLED NAME BY NAME — an
    empty name, a `.` or a `..` in the part beneath the root
    (`<worktree>//.cursor/plans/x.md`): `reserves` holds a placed path to a
    plan's own, name for name, and such a spelling would match no plan and
    reserve none. A plan that is not placed is reserved by its file name in
    every folder (`reserves`) — never fewer plans than the file name alone
    reserved before."""
    rel = run_plan_rel(value, (worktree,))
    if rel is None:
        rel = run_plan_rel(value, (base,))
        if rel is not None and inner_checkout(base, rel) is not None:
            return None
    if rel is not None and any(part in ("", ".", "..") for part in rel.split("/")):
        return None
    return rel


def reserves(owner_plan, owner_rel, rel):
    """WHETHER A RUN BUILDS THE PLAN AT `rel` (Decision 11). A run whose plan
    is placed in its own checkout (`owner_rel`, by `placed_plan`) builds the
    plan at that path and no other: a plan of the same file name in another
    plans folder is not its plan. A run whose records name a plan and do not
    place it (`owner_rel` None) reserves EVERY plan of that file name —
    `owner_plan`, the journal's plan key — which is never fewer plans than
    the file name alone reserved before plans were told apart by folder."""
    if owner_rel is not None:
        return owner_rel == rel
    return owner_plan is not None and owner_plan == rel.rsplit("/", 1)[-1]


def nested_plans(base):
    """THE PLANS OUTSIDE THE ROOT PLANS FOLDER, ASKED OF GIT (Decision 9) —
    (their paths within the repository, sorted, None), or (None, why they
    could not be listed). ONE query: the files git tracks, and the ones it
    neither tracks nor ignores, that the pathspec `PLANS_GLOB` matches. Git
    lists nothing of another checkout that stands inside the repository's
    folder — a linked worktree, a nested repository, a submodule — nothing
    it ignores, and no untracked file beyond a symbolic link; a disk walk
    would find all four. Each path is then held to the plan's shape
    (`NESTED_PLAN_RE`: a `.md` file directly in a folder named
    `.cursor/plans`, never in a subfolder of one) and must be a file in the
    checkout as it stands. AND GIT'S INDEX IS NOT THE CHECKOUT (peer round 9
    PR-MED-010): a file git TRACKS is listed from the index whatever the
    checkout holds at its path now, so each listed path is put to
    `plan_place` — one whose folder has since become a checkout of its own,
    or whose path now leads through a link out of the main checkout or into
    another checkout, is NOT on the list, and so is found by no bare name
    and makes no local name two plans'; one whose path now holds a link
    that stays inside the checkout's own folder is on it, and is refused by
    the link test (`plan_link_problem`). The root plans folder is not on
    this list: it is listed as it always was (`plans_section`), and is not
    held to git's word."""
    code, out = git(base, "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", PLANS_GLOB)
    if code != 0:
        return None, ("git did not list the repository's plans folders (%s), so which plans it holds outside .cursor/plans is not known"
                      % ("it could not be run or did not answer" if code is None else "exit %s" % code))
    return sorted(set(rel for rel in out.split("\0")
                      if NESTED_PLAN_RE.match(rel) and os.path.isfile(os.path.join(base, *rel.split("/")))
                      and plan_place(base, rel)[1] is None)), None


def plan_place(base, rel):
    """WHERE A PATH BENEATH THE BASE CHECKOUT'S FOLDER LEADS (Decision 9; peer
    round 9 PR-MED-010) — (whether a symbolic link stands on it, why it is
    no file of THIS checkout's own folder — or None where it is, or may
    be). ONE test, for a path the operator typed and for each path git
    lists (`nested_plans`), so the two lookups cannot disagree on one file:
      * ("in", <folder>) — a folder on the path holds a `.git` of its own:
        the path lies in another checkout that stands inside the base's
        folder (`inner_checkout`);
      * where a link stands on the path — at a folder or at the file — it
        is judged by where it LEADS: ("gone", None) to no file; ("out",
        None) outside the main checkout; ("into", <folder>) into another
        checkout standing inside it; None to a file of this checkout's own
        folder.
    With no link and no such folder the answer is None, whether the file is
    there or not: that is the caller's to ask."""
    inner = inner_checkout(base, rel)
    if inner is not None:
        return False, ("in", inner)
    top, at = base.rstrip(os.sep), base
    for part in rel.split("/"):
        at = os.path.join(at, part)
        if os.path.islink(at):
            real = os.path.realpath(os.path.join(base, *rel.split("/")))
            if not os.path.isfile(real):
                return True, ("gone", None)
            if not real.startswith(top + os.sep):
                return True, ("out", None)
            inner = inner_checkout(base, real[len(top) + 1:].replace(os.sep, "/"))
            return True, (("into", inner) if inner is not None else None)
    return False, None


def typed_path(base, named):
    """THE FILE A TYPED PATH DENOTES (Decision 8; peer round 9 PR-MED-011) —
    (its absolute path with no `.` or `..` left in it, None), or (None, why
    it names no file). A path names exactly one file, so a parent step is
    taken only where taking it changes nothing: out of an ORDINARY FOLDER
    THAT IS THERE. Out of a folder that is not there, or a name that is a
    file, the path as typed leads nowhere — shortening it would name
    another file, which may be a plan; out of a symbolic link the parent is
    where the link leads, not where the spelling says. Relative to the main
    checkout, or absolute: one walk for both."""
    at = os.sep if os.path.isabs(named) else base
    for part in named.split("/"):
        if part in ("", "."):
            continue
        if part != "..":
            at = os.path.join(at, part)
            continue
        said = _plain_or(at[:200], "a folder that cannot be printed")
        try:
            mode = os.lstat(at).st_mode
        except OSError:
            return None, "the path steps back (`..`) out of %s, which is not there — as typed it names no file" % said
        if not stat.S_ISDIR(mode):
            return None, ("the path steps back (`..`) out of %s, which is %s — name the plan by the folders it lies in"
                          % (said, "a symbolic link: its parent is where the link leads, not where the path is spelled"
                             if stat.S_ISLNK(mode) else "no folder: as typed it names no file"))
        at = os.path.dirname(at)
    return at, None


def resolve_plan(base, named, names, nested):
    """WHICH PLAN A NAME NAMES (Decisions 8 and 9) — (the plan's path within
    the repository, None), or (None, why no plan of this repository answers
    to the name). `names` are the root plans folder's files and `nested` the
    plans git lists outside it (`nested_plans`).
    A NAME THAT HOLDS A `/` IS A PATH, and names exactly one file: relative
    to the main checkout, or absolute beneath it — the file the path as
    typed denotes (`typed_path`: a `..` in it is taken only out of an
    ordinary folder that is there). It must be a plan's place
    — a `.md` file directly in a folder named `.cursor/plans` — and, outside
    the root folder, a file of this repository's own tree by git's word.
    Refused, each with the path: one that leads outside the main checkout;
    a file in a subfolder of a plans folder (`completed/`) or in no plans
    folder; a path in another checkout or a submodule; a path git ignores; a
    file that is not there. WHERE A SYMBOLIC LINK STANDS ON THE PATH git's
    word is not asked — git does not look beyond a link for a file it does
    not track — and where the path LEADS is asked instead: the name is
    taken where it leads to a file inside the main checkout's own folder
    and in no other checkout standing there, and the plan is then one no
    fast path builds (`plan_link_problem` says so at the paths); a link
    that leads outside the main checkout, or into another checkout, names
    no plan of this repository, and is refused as those are.
    A BARE FILE NAME is looked for in the root folder and in every other
    plans folder; `.md`, and the `plan-` in front, may be left out, and in
    each folder the first spelling that is there is that folder's answer —
    as the root folder alone was read before. One answer is the plan; two
    or more are refused with each path; none says where it was looked for."""
    said = named[:80]
    if "/" not in named:
        tries = [named, named + ".md", "plan-" + named, "plan-" + named + ".md"]
        folders = {PLAN_FOLDER: set(names)}
        for rel in nested:
            head, leaf = rel.rsplit("/", 1)
            folders.setdefault(head, set()).add(leaf)
        found = []
        for head in [PLAN_FOLDER] + sorted(f for f in folders if f != PLAN_FOLDER):
            leaf = next((t for t in tries if t in folders[head]), None)
            if leaf is not None:
                found.append("%s/%s" % (head, leaf))
        if len(found) == 1:
            return found[0], None
        if found:
            # EVERY path is shown, however many (peer round 9 PR-LOW-007): the operator picks one by the spelling printed
            return None, ("%d plans answer to the name %s — %s: name the one to build by its path, as it is shown here"
                          % (len(found), said, ", ".join(_plain_or(f, "a path that cannot be printed") for f in found)))
        return None, ("no plan named %s in .cursor/plans or in another plans folder of this repository — a folder named .cursor/plans, "
                      "at any depth, with a `.md` file git tracks or neither tracks nor ignores" % said)
    top = base.rstrip(os.sep)
    # the file the path DENOTES, before anything of it is shortened (`typed_path`): a parent step out of a folder that is
    # not there, a file or a link names no plan, where a plain shortening would have named whatever the rest spells
    path, why = typed_path(base, named)
    if path is None:
        return None, "no plan named %s: %s" % (said, why)
    if path != top and not path.startswith(top + os.sep):
        return None, "no plan named %s: the path leads outside the main checkout %s, and a run builds a plan of this repository's own tree" % (said, base)
    rel = path[len(top) + 1:].replace(os.sep, "/")
    shown = _plain_or(rel[:200], "the checkout's own folder" if not rel else "a path that cannot be printed")
    parts = rel.split("/")
    if len(parts) < 3 or parts[-3:-1] != PLAN_FOLDER.split("/") or not parts[-1].endswith(".md"):
        return None, ("no plan named %s: %s is not a plan's place — a plan is a `.md` file directly in a folder named .cursor/plans, and a "
                      "file in a subfolder of one (completed/, for one) is not started" % (said, shown))
    if len(parts) == 3:
        if parts[-1] in names:
            return rel, None
        return None, "no plan named %s: %s is not there" % (said, shown)
    # WHERE THE PATH LEADS, by the one test git's own list is held to (`plan_place`): another checkout standing inside the
    # base's folder, or a link that leads out of the main checkout or into such a checkout, names no plan of this repository
    linked, astray = plan_place(base, rel)
    if astray is not None:
        kind, inner = astray
        if kind == "gone":
            return None, "no plan named %s: %s is not there" % (said, shown)
        if kind == "out":
            return None, ("no plan named %s: %s leads outside the main checkout %s — through a symbolic link on it — and a run "
                          "builds a plan of this repository's own tree" % (said, shown, base))
        return None, ("no plan named %s: %s %s another checkout — %s holds a `.git` of its own (a linked worktree, a nested repository "
                      "or a submodule) — and a run of this repository builds a plan of its own tree; start that plan from its own "
                      "checkout" % (said, shown, "lies in" if kind == "in" else "leads, through a symbolic link on it, into",
                                    _plain_or(inner, "a folder on the way")))
    if linked:
        # git does not look beyond a link, so its word is not asked: the path leads to a file of this checkout's own
        # folder, and the plan is chosen — one no fast path builds (`plan_link_problem`)
        return rel, None
    if rel in nested:
        return rel, None
    if not os.path.lexists(path):
        return None, "no plan named %s: %s is not there" % (said, shown)
    code, _ = git(base, "check-ignore", "-q", "--", rel)
    if code == 0:
        return None, ("no plan named %s: git ignores %s — a plan outside the root plans folder is a file of this repository's tree, one "
                      "git tracks or neither tracks nor ignores" % (said, shown))
    return None, ("no plan named %s: git does not list %s as a file of this repository's tree — one it tracks, or neither tracks nor "
                  "ignores" % (said, shown))


def read_roots(text, base, rt):
    """The git checkouts outside this repository that the plan's text names
    by an absolute path — (roots, refused), each in the order first named:
    `roots` [{root, line}] are the ones to confirm; `refused` [{root, line,
    reason}] are checkouts NO SPAWN COULD BE GIVEN (peer round 44
    PR-MED-005): the builder refuses a read root whose path holds `;`, `|`
    or, off Windows, `:`, so such a checkout is reported with that reason
    and never offered. The test is of the checkout's ROOT — a delimiter in a
    file's name beneath it disqualifies nothing. It reaches a checkout
    however the plan names it: whole in a code span, or in plain text, where
    a path is otherwise cut at those characters — there the longer reading
    is tried first and taken only where it lies in such a checkout, so the
    checkout named is the one reported and a sibling named by its prefix is
    not offered in its place (peer round 45 PR-LOW-001)."""
    home = os.path.realpath(os.path.expanduser("~"))
    code, out = git(base, "rev-parse", "--path-format=absolute", "--git-common-dir")
    own_common = os.path.realpath(out.rstrip("\r\n")) if code == 0 and out.strip() else None
    seen, tops, roots, refused = set(), {}, [], []

    def checkout_of(candidate):
        """The folder of the checkout a named path lies in, or None: the
        path made absolute and real — nothing under a system folder, the
        home folder itself or one of its dot-folders — then the nearest
        folder that exists, and the nearest folder at or above it that holds
        `.git` (never the home folder)."""
        path = os.path.expanduser(candidate)
        if not os.path.isabs(path) or not _clean(path):
            return None
        real = os.path.realpath(path)
        if any(real == r or real.startswith(r + os.sep) for r in SYSTEM_ROOTS):
            return None
        rel_home = os.path.relpath(real, home) if real == home or real.startswith(home + os.sep) else None
        if rel_home is not None and (rel_home == "." or rel_home.startswith(".")):
            return None     # the home folder itself, or one of its dot-folders (a profile folder, a tool's state)
        probe = real
        while probe and not os.path.isdir(probe):
            parent = os.path.dirname(probe)
            if parent == probe:
                break
            probe = parent
        walk = probe
        while walk and walk != os.path.dirname(walk):
            if os.path.lexists(os.path.join(walk, ".git")):
                return None if walk == home else walk
            walk = os.path.dirname(walk)
        return None

    listings = {}

    def names_in(folder):
        """The names in a folder, listed once: none where it cannot be listed, holds more names than a path in a plan is
        told from, or after more folders than one plan's text gives reason to list."""
        if folder not in listings:
            try:
                got = os.listdir(folder) if len(listings) < 200 else []
            except OSError:
                got = []
            listings[folder] = got if len(got) <= 20000 else []
        return listings[folder]

    def goes_on(folder, rest, cut):
        """(the length of the LONGEST name in a folder that the text goes on with, longer than the cut component — 0 where
        none does —, that name AS THE FOLDER SPELLS IT). A name outside ASCII is tried as it is listed and in both normal
        forms of its accented letters: the text and the folder need not spell one name with the same code points, and it
        is the folder's spelling that names what is there (peer round 71 PR-LOW-003). AMONG MATCHES OF ONE LENGTH THE
        FOLDER SPELT EXACTLY AS THE TEXT IS THE ONE NAMED (peer round 72 PR-REG-001): where a composed and a decomposed
        spelling stand side by side, the text's own spelling decides, never the order the folder is listed in."""
        best, found, exact = 0, "", False
        for name in names_in(os.path.expanduser(folder)):
            for spelt in ((name,) if name.isascii() else set((name, unicodedata.normalize("NFC", name), unicodedata.normalize("NFD", name)))):
                if len(spelt) > cut and rest.startswith(spelt) and (len(spelt), spelt == name) > (best, exact):
                    best, found, exact = len(spelt), name, spelt == name
        return best, found

    def grown(bare, at, end):
        """A PLAIN-TEXT PATH CUT AT A CHARACTER OUTSIDE ASCII, READ ON BY WHAT IS THERE (peer round 70 PR-LOW-001) — (where
        the reading ends, whether it is read at all, where the line's next reading may begin). The plain pattern's
        components are ASCII, so `/x/café/src` is matched as `/x/caf`, and a sibling checkout of that shorter name would
        be offered though nobody named it. What follows the cut cannot be told from the text alone — a folder's name goes
        on there, or prose does, in a script that writes no blank — so the folder says: of the names in the cut
        component's own folder, the LONGEST the text goes on with is the one named (`goes_on`); the ASCII components after
        it are read as the plain pattern reads them; and a further cut — at such a character again, at a component that
        begins with one, or at a delimiter — is read on the same way. Where no name there goes on from a cut it was
        prose or punctuation, and the reading stands as far as it got. Where a name does and the text then goes on with a
        letter, a digit, `_@+-` or a dotted suffix that no name there has (`café2`, `café.bak` beside `café`), a folder
        that is not there was named: neither it nor its beginning is read, and nothing more of that word is."""
        def name_char(i):
            return i < len(bare) and bare[i].isascii() and (bare[i].isalnum() or bare[i] in "_@+-")

        def run_end(i):
            return next((j for j in range(i, len(bare)) if bare[j].isspace()), len(bare))

        path = bare[at:end]         # the reading so far, each name read on spelt as its folder spells it
        while end < len(bare):
            if ord(bare[end]) > 127 or bare[end] in ROOT_REFUSED_CHARS:
                slash = bare.rfind("/", at, end)        # cut inside a component: at a character outside ASCII, or a delimiter
            elif bare[end] == "/" and end + 1 < len(bare) and ord(bare[end + 1]) > 127:
                slash = end                             # the NEXT component begins outside ASCII
            else:
                break
            if slash < at:
                break                                   # no component to read on from (never so for a reading the patterns give)
            inside = slash < end
            length, name = goes_on((path[:path.rfind("/")] if inside else path) or "/", bare[slash + 1:], end - slash - 1 if inside else 0)
            if not length:
                # no name there goes on from here: prose or punctuation, and the reading stands as far as it got — or a
                # component that is not there, whose own further components are no paths of their own
                return end, True, (end if inside else run_end(end)), path
            path = (path[:path.rfind("/") + 1] if inside else path + "/") + name
            end = slash + 1 + length
            if name_char(end) or (end < len(bare) and bare[end] == "." and name_char(end + 1)):
                return end, False, run_end(end), path
            tail = TAIL_RE.match(bare, end).end()
            path, end = path + bare[end:tail], tail
        return end, True, end, path

    def read_on(bare, plain, early):
        """The plain-text readings of one line, each cut at a character outside ASCII or at a delimiter read on (`grown`):
        [(start, path)], a reading that begins inside one already read on — or inside a name that was not read — left out.
        `early` are the beginnings the plain pattern cannot match at all (peer round 71 PR-LOW-002): a path whose first or
        second component begins outside ASCII, or whose first is cut inside its name (round 72 PR-LOW-001). Such a
        beginning is a reading only where a folder there carries it — where
        none does it was prose (`和/或`), and what follows it on the line is read as it always was."""
        out, covered = [], 0
        for at, short, is_early in sorted([(a, s, False) for a, s in plain] + [(a, s, True) for a, s in early]):
            if at < covered:
                continue
            end, taken_here, path = at + len(short), not is_early, short
            cover = end
            if is_early or (end < len(bare) and (ord(bare[end]) > 127 or bare[end] in ROOT_REFUSED_CHARS
                                                 or (bare[end] == "/" and end + 1 < len(bare) and ord(bare[end + 1]) > 127))):
                grew, taken_here, cover, path = grown(bare, at, end)
                if is_early and grew == end:
                    continue
            covered = cover
            if taken_here:
                out.append((at, path))
        return out

    for n, line in enumerate(text.split("\n"), 1):
        if "/" not in line:
            continue
        # a path that stands WHOLE inside a code span is taken first, as written — a folder's name may hold a blank, which
        # the matcher for bare text stops at (peer round 40 PR-LOW-003); then every bare path of the line. Each candidate
        # meets the same tests below, so a code span that is not a path leads nowhere
        pieces = inline_spans(line)
        spans = [text.strip() for is_span, text, _raw in pieces if is_span]
        named = [s for s in spans if s.startswith(("/", "~/")) and not s.startswith("//")]
        # ... and a span taken as a path is NOT read a second time as bare text (peer round 41 PR-REG-001): cut at its
        # first blank it would name another folder — `/x/Project` for `/x/Project Archive/…`, a checkout nobody named
        bare = "".join("` `" if is_span and text.strip() in named else raw for is_span, text, raw in pieces)
        # A CHECKOUT NAMED IN PLAIN TEXT WHOSE NAME HOLDS A DELIMITER (peer round 45 PR-LOW-001). The plain-text pattern
        # ends a path at `:`, `;` and `|` — rightly, for a `:` after a path is as a rule punctuation, a `file:line`
        # reference or a list of paths. But cut there, `/x/proj:v2/src/f.py` reads `/x/proj`: a sibling checkout of that
        # name would be offered though nobody named it, and the one named would never reach the test of its root. So the
        # LONGER reading is resolved first, and is taken only where it lies in a checkout whose ROOT holds one of those
        # characters — that checkout is the one named (and is refused below, by the one test), and the cut-short reading
        # inside it is not read at all. Everywhere else the cut-short reading stands, as before
        taken = []
        if any(ch in bare for ch in ROOT_REFUSED_CHARS):
            for m in LONG_PATH_RE.finditer(bare):
                longer = m.group(1).rstrip(".,:;|")
                if any(ch in longer for ch in ROOT_REFUSED_CHARS):
                    top = checkout_of(longer)
                    if top is not None and any(ch in top for ch in ROOT_REFUSED_CHARS):
                        taken.append((m.start(1), m.end(1), longer))
        # ... and a delimiter reading that stops AT A LETTER OUTSIDE ASCII is read on too (peer round 71 PR-LOW-002): beside
        # `sib:v2`, the folder named `sib:v2é` is the one reported, by its own name
        for i, (s, e, longer) in enumerate(taken):
            if s + len(longer) == e and e < len(bare) and ord(bare[e]) > 127:
                e2, read, covered, path = grown(bare, s, e)
                if read and e2 > e:
                    taken[i] = (s, max(e2, covered), path)
        plain = [(m.start(1), m.group(1)) for m in ABS_PATH_RE.finditer(bare) if not any(s <= m.start(1) < e for s, e, _l in taken)]
        plain += [(m.start(1), m.group(1)) for m in ONE_PATH_RE.finditer(bare)]
        # ... and a plain reading CUT AT A CHARACTER OUTSIDE ASCII — or at a delimiter, on a line that holds such a character
        # — is read on by what is there (peer round 70 PR-LOW-001), as is a path the plain pattern cannot begin
        early = [] if bare.isascii() else [(m.start(1), m.group(1)) for m in EARLY_PATH_RE.finditer(bare) if not any(s <= m.start(1) < e for s, e, _l in taken)]
        plain = plain if bare.isascii() else read_on(bare, plain, early)
        for candidate in named + [c for _at, c in sorted(plain + [(s, l) for s, _e, l in taken])]:
            # A FULL STOP THAT ENDS THE SENTENCE IS NOT THE FOLDER'S (peer round 73 PR-LOW-001). A component may hold a dot, so a
            # path that ends a sentence is matched with its full stop — and a checkout named by its own folder then names
            # nothing that is there. Where the plain reading as matched is not there, it is read without the stop; a folder
            # really named with one is there, and is read by its name. A code span is read as written. ONE stop is taken
            # off, the sentence's (peer round 74 PR-REG-003): a sentence that ends on a checkout named `both.` reads
            # `…/both..`, and with every stop off it named the sibling `both`, which the text did not
            if candidate not in named and candidate.endswith(".") and not os.path.lexists(os.path.expanduser(candidate)):
                candidate = candidate[:-1]
            path = os.path.expanduser(candidate)
            if path in seen or len(seen) > 2000:
                continue
            seen.add(path)
            top = checkout_of(candidate)
            if top is None:
                continue
            if top not in tops:
                c, o = git(top, "rev-parse", "--path-format=absolute", "--git-common-dir")
                common = os.path.realpath(o.rstrip("\r\n")) if c == 0 and o.strip() else None
                tops[top] = None if common is None or common == own_common else top
                if tops[top] is not None:
                    held = [ch for ch in ROOT_REFUSED_CHARS if ch in top]
                    # ... and what the builder's three characters do not cover (peer round 48 PR-MED-002): the manifest's
                    # own reader, and the start command's rule for a value it records — asked of the ROOT that would be offered
                    other = None if held else root_carry_problem(rt, top)
                    if held:
                        refused.append({"root": top, "line": n, "reason": "the checkout's path holds `%s`, which no spawn's read root may "
                                                                          "(the builder refuses %s) — rename the folder, or leave it "
                                                                          "out of this run" % (held[0], " ".join(ROOT_REFUSED_CHARS))})
                    elif other is not None:
                        refused.append({"root": top, "line": n, "reason": other})
                    else:
                        roots.append({"root": top, "line": n})
    return roots, refused


def root_carry_problem(rt, top):
    """Why a checkout's root could not be carried to a spawn as a read root,
    beyond the builder's three characters (peer round 48 PR-MED-002) — None,
    or the reason. Two rules, each its owner's: the manifest reader's — the
    helper's `check_value_safety` in its path form, the one `roots_problem`
    asks of the run's own two roots (white space other than the ASCII blank,
    a control character, a double quote) — and this script's rule for a
    value it records for a command (`RUN_UNSAFE_RE`). The test is of the
    checkout's ROOT, as the builder's is: a file's name beneath it
    disqualifies nothing, and an ordinary blank in the root passes."""
    if RUN_UNSAFE_RE.search(top):
        return ("the checkout's path holds a quote, a backslash, a `$`, a backtick or a control character, which no value recorded "
                "for a command may — rename the folder, or leave it out of this run")
    why = rt.reason_of(rt.check_value_safety, "root", top, True)
    if why is not None:
        return ("the checkout's path cannot be a root of a spawn's manifest (%s) — rename the folder, or leave it out of this run"
                % " ".join(str(why).split())[:160])
    return None


def plans_section(base, probe_mod, rt, runs, named):
    """(`plans`, the chosen plan's (name, path, text) or None). THE NAME IS
    THE ONE `read` PRINTS (`plans.chosen`), and it names one plan alone
    (Decision 10), so that `write`, which resolves it again, finds the same
    plan: a root plan's bare file name where no plan outside the root folder
    answers to that name — as it always was — and its path,
    `.cursor/plans/<file>`, where one does; a plan outside the root folder
    always by its path within the repository. This holds however the plan
    came to be chosen: named, or taken by the automatic choice.
    `candidates` are the root plans folder's plans, and the automatic choice
    and the plan question read those alone; a plan in another plans folder
    is started by naming it (`resolve_plan`)."""
    folder = os.path.join(base, ".cursor", "plans")
    out = {"candidates": [], "chosen": None, "question": False, "reason": ""}
    try:
        names = sorted(n for n in os.listdir(folder) if n.endswith(".md") and os.path.isfile(os.path.join(folder, n)))
    except OSError:
        if named is None:
            out["reason"] = "the plans folder .cursor/plans could not be listed"
            return out, None
        names = None        # a NAMED plan may lie in another plans folder: the name is still looked for there
    # WHICH PLAN A RUN BUILDS is `owner_plan` (runs_section): its journal's plan, or — a `branch` or `none` run has no
    # journal — its live marker's own, or its policy log's first snapshot (peer round 42 PR-MED-002). A run reserves
    # its plan while its journal is not `cleaned`, or, with no journal, while its marker is live. A live run that
    # names no plan either way is `unknown`: no plan is then chosen without the operator saying which.
    # WHICH PLAN THAT IS, among plans of one file name in several folders, is `reserves` (Decision 11): the plan at the
    # recorded path within the run's own checkout — or, where the records do not place it, every plan of that file name
    holding, unknown = [], []
    for run in runs:
        key = run.get("owner_plan")
        live = run.get("marker") == "live"
        if key is None:
            if live:
                unknown.append(run["iso"])
        elif (run.get("journal") not in ("none", "unreadable", "cleaned")) or (run.get("journal") in ("none", "unreadable") and live):
            holding.append(run)
    out["unknown_runs"] = unknown
    unsure = ("%d live run%s on this checkout name%s no plan (%s): whether one builds this plan is not known"
              % (len(unknown), "" if len(unknown) == 1 else "s", "s" if len(unknown) == 1 else "", ", ".join(unknown[:4])) if unknown else "")

    def row_of(rel):
        """One plan's row: its file name, its lifecycle state, and the runs that reserve it."""
        row = {"file": rel.rsplit("/", 1)[1], "state": "unreadable", "paused": None,
               "runs": [run["iso"] for run in holding if reserves(run["owner_plan"], run.get("owner_rel"), rel)]}
        try:
            active, _config, paused = probe_mod.scan_plan_file(Path(base).joinpath(*rel.split("/")))
            row["state"] = "active" if active else "paused" if paused is not None else "other"
            if paused is not None:
                row["paused"] = {"since": str(paused.get("since", ""))[:120], "reason": str(paused.get("reason", ""))[:300]}
        except Exception:
            pass
        return row

    for name in names or []:
        out["candidates"].append(row_of("%s/%s" % (PLAN_FOLDER, name)))
    rows = dict((r["file"], r) for r in out["candidates"])
    # THE PLANS OUTSIDE THE ROOT FOLDER are read at every start, named plan or not: a root plan is printed by its bare file
    # name only where none of them answers to that name (Decision 10). What git cannot say is not assumed: no plan is then chosen
    nested, why = nested_plans(base)
    if nested is None:
        out["reason"] = why
        return out, None

    def shown(rel):
        """The name `read` prints for the plan at `rel` — one that names it alone (Decision 10). A root plan's bare
        file name is printed only where THE RESOLVER ITSELF takes that name back to this plan: a plan in another folder
        answers to it not only by the same file name but by any spelling the bare-name ladder tries (`plan-` in front)."""
        head, leaf = rel.rsplit("/", 1)
        return leaf if head == PLAN_FOLDER and resolve_plan(base, leaf, names or [], nested)[0] == rel else rel

    rel = None
    if named is not None:
        # a plan is named by its path, or by its file name — where the `.md` and the `plan-` in front may be left out
        rel, why = resolve_plan(base, named, names or [], nested)
        if rel is not None:
            name = shown(rel)
            row = rows[rel.rsplit("/", 1)[1]] if rel.rsplit("/", 1)[0] == PLAN_FOLDER else row_of(rel)
        if rel is None:
            out["reason"] = why + ("; the plans folder .cursor/plans could not be listed" if names is None else "")
        elif row["state"] == "paused":
            out["reason"] = ("%s is Paused (since: %s; reason: %s) — the loop never changes that state itself: resume it with "
                             "/load-plan first" % (name, row["paused"]["since"] or "not given", row["paused"]["reason"] or "not given"))
        elif row["state"] != "active":
            out["reason"] = "%s is not an Active plan" % name
        elif row["runs"]:
            out["reason"] = "%s already has a run of its own (%s) — that run is resumed, not started again" % (name, ", ".join(row["runs"]))
        else:
            out["chosen"] = name
            out["reason"] = unsure      # the operator named the plan; what is not known of the other runs is said beside it
    else:
        free = [r["file"] for r in out["candidates"] if r["state"] == "active" and not r["runs"]]
        if unsure:
            out["question"] = bool(free)
            out["reason"] = unsure + " — which plan is asked first"
        elif len(free) == 1:
            rel = "%s/%s" % (PLAN_FOLDER, free[0])
            out["chosen"] = shown(rel)
        else:
            out["question"] = bool(free)
            out["reason"] = ("%d Active plans have no run of their own — which plan is asked first" % len(free) if free
                             else "no Active plan without a run of its own under .cursor/plans")
    if out["chosen"] is None:
        return out, None
    path = os.path.join(base, *rel.split("/"))
    text = read_text(path)
    if text is None:
        out["reason"], out["chosen"] = "%s could not be read" % out["chosen"], None
        return out, None
    return out, (out["chosen"], path, text)


# --- the stored last start (D13) ---------------------------------------------------------------------------

def last_start_file(base):
    return os.path.join(base, ".cursor", "loops", LAST_START_NAME)


def _valid_last_start(obj):
    """The stored object's shape, or the reason it is not one this script
    wrote."""
    if not isinstance(obj, dict):
        return "it is not a JSON object"
    for key in ("date", "run", "path", "how_far", "smoke"):
        if not _plain(obj.get(key), 200):
            return "%s is missing or is not plain text" % key
    if obj["path"] not in ("standard", "architect", "custom"):
        return "path is not one of standard, architect, custom"
    if obj["how_far"] not in HOW_FAR or obj["smoke"] not in SMOKE:
        return "how_far or smoke is not a known answer"
    roles = obj.get("roles")
    if not isinstance(roles, dict) or "executor" not in roles or "peer" not in roles:
        return "roles does not name an executor and a peer"
    for name, role in roles.items():
        if name not in STORED_ROLES or not isinstance(role, dict) or sorted(role) != sorted(ROLE_FIELDS):
            return "the %s role does not hold backend, model and effort alone" % str(name)[:20]
        if not all(_plain(role[f], 200) for f in ROLE_FIELDS):
            return "the %s role holds a value that is not plain text" % name
    if not isinstance(obj.get("sign_ins"), list) or not all(isinstance(s, str) and SURFACE_RE.match(s) for s in obj["sign_ins"]):
        return "sign_ins is not a list of surface names"
    shapes = obj.get("shapes")
    if not isinstance(shapes, list):
        return "shapes is not a list"
    for s in shapes:
        if (not isinstance(s, dict) or sorted(s) != ["date", "run", "shape"] or not _plain(s["shape"])
                or not isinstance(s["run"], str) or not ISO_RE.match(s["run"]) or not _plain(s["date"], 40)):
            return "a stored shape does not hold shape, run and date alone"
    return None


LAST_START_REL = ".cursor/loops/%s" % LAST_START_NAME
LINK_WHY = "is a link or not a directory; the last start is never read or written through a link"


def dir_fd_capable():
    """Whether this host can open, rename and remove a name RELATIVE TO AN
    OPEN FOLDER without following a link — what holds the last start to the
    checkout's own folders."""
    return (fcntl is not None and hasattr(os, "O_NOFOLLOW") and hasattr(os, "O_DIRECTORY") and hasattr(os, "O_NONBLOCK")
            and all(fn in os.supports_dir_fd for fn in (os.open, os.rename, os.unlink, os.mkdir)))


def open_loops(base, create=False):
    """An open descriptor on `<base>/.cursor/loops`, reached from the
    checkout's own folder ONE NAME AT A TIME, each opened without following
    a link: (fd, None); (None, None) when a folder is not there; (None, why)
    when one is a link, is not a folder or cannot be opened. With `create`,
    a `loops` folder that is not there is made first. Everything the caller
    then reads, writes, renames or removes is named relative to that
    descriptor, so a folder changed for a link afterwards redirects nothing
    (peer round 40 PR-HIGH-001)."""
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | getattr(os, "O_CLOEXEC", 0)
    held = []
    try:
        fd = os.open(base, os.O_RDONLY | os.O_DIRECTORY | getattr(os, "O_CLOEXEC", 0))     # the checkout, by its real path
        held.append(fd)
        for name in (".cursor", "loops"):
            try:
                nxt = os.open(name, flags, dir_fd=fd)
            except FileNotFoundError:
                if not (create and name == "loops"):
                    return None, None
                os.mkdir(name, 0o777, dir_fd=fd)
                nxt = os.open(name, flags, dir_fd=fd)
            except OSError as e:
                if e.errno in (errno.ELOOP, errno.ENOTDIR, getattr(errno, "EMLINK", -1)):
                    return None, ".cursor%s %s" % ("" if name == ".cursor" else "/loops", LINK_WHY)
                raise
            held.append(nxt)
            fd = nxt
        return held.pop(), None
    except OSError as e:
        return None, ".cursor/loops could not be opened (%s)" % errno.errorcode.get(e.errno, "error")
    finally:
        for h in held:
            with contextlib.suppress(OSError):
                os.close(h)


def tracked_word(base):
    """Whether git tracks the last-start file: None — git said in so many
    words that it does not (`ls-files --error-unmatch`, exit 1); `tracked`
    (exit 0); else the reason git gave no answer. ONLY the explicit "no
    match" clears the file: an index git cannot read, or a query that did not
    run, is never read as "untracked" (peer round 41 PR-MED-004)."""
    code, _ = git(base, "ls-files", "--error-unmatch", "--", LAST_START_REL)
    if code == 1:
        return None
    return "tracked" if code == 0 else "git did not run or did not answer" if code is None else "git exited %s" % code


def lock_loops(loops_fd, wait_s=None):
    """An exclusive lock on the open `loops` folder ITSELF — the one stable
    name two stores of a checkout share, and no second file — held until the
    descriptor is closed: True when taken within `wait_s` seconds. It makes
    a store's read, merge, rename and read-back one step among stores, so
    two starts in the same instant cannot drop each other's shapes (peer
    round 41 PR-MED-006). A reader takes no lock: the rename is atomic, and
    it sees the old file or the new one, whole."""
    deadline = time.monotonic() + (LOCK_WAIT_S if wait_s is None else wait_s)
    while True:
        try:
            fcntl.flock(loops_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return True
        except OSError:
            if time.monotonic() >= deadline:
                return False
            time.sleep(0.1)


def read_last_start(base, loops_fd=None):
    """{status, file[, why][, the stored fields]} — status ok | none |
    unreadable | unknown-version; anything but `ok` is "no last start". The
    file is reached through `open_loops` — no link is followed at `.cursor`,
    at `.cursor/loops` or at the file — and a file git TRACKS is no last
    start either: it would be the repository's word, not this checkout's
    (the writer refuses both, and the reader refuses what the writer does).
    `loops_fd` is a folder the caller already holds open (the writer's)."""
    path = last_start_file(base)
    out = {"status": "none", "file": path}
    if not dir_fd_capable():
        return dict(out, status="unreadable", why="this host cannot open a folder without following a link")
    own = None
    writer = loops_fd is not None      # the writer has asked git already, and may hold a folder the path no longer names
    if loops_fd is None:
        own, why = open_loops(base)
        if own is None:
            return out if why is None else dict(out, status="unreadable", why=why)
        loops_fd = own
    try:
        try:
            fd = os.open(LAST_START_NAME, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=loops_fd)
        except FileNotFoundError:
            return out
        except OSError as e:
            return dict(out, status="unreadable", why="it is a link or cannot be opened (%s)" % errno.errorcode.get(e.errno, "error"))
        tracked = None if writer else tracked_word(base)
        if tracked is not None:
            os.close(fd)
            return dict(out, status="unreadable", why=("it is tracked by git; the last start is this checkout's own untracked file"
                                                       if tracked == "tracked" else
                                                       "git could not say whether it is tracked (%s), and a file that may be the "
                                                       "repository's is not read as this checkout's" % tracked))
        return _read_last_start_fd(fd, out)
    finally:
        if own is not None:
            with contextlib.suppress(OSError):
                os.close(own)


def _read_last_start_fd(fd, out):
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode) or st.st_nlink != 1 or st.st_size > LAST_START_CAP:
            return dict(out, status="unreadable", why="it is not a regular file with one name within %d bytes" % LAST_START_CAP)
        with os.fdopen(fd, "rb") as fh:
            fd = None
            raw = fh.read(LAST_START_CAP + 1)
    except OSError as e:
        # A READ THAT FAILED is not a file that holds no record (peer round 42 PR-MED-004): `failure: io` tells the writer
        # the stored start is NOT KNOWN, and it replaces nothing on that. To a reader it is "no last start", as before
        return dict(out, status="unreadable", failure="io",
                    why="it could not be read (%s)" % errno.errorcode.get(e.errno, "an error"))
    finally:
        if fd is not None:
            os.close(fd)
    try:
        obj = json.loads(raw.decode("utf-8"))
    except (ValueError, RecursionError):
        return dict(out, status="unreadable", why="it is not valid JSON")
    version = obj.get("last_start") if isinstance(obj, dict) else None
    if isinstance(version, bool) or not isinstance(version, int):
        return dict(out, status="unreadable", why="it carries no format number")
    if version != LAST_START_VERSION:
        return dict(out, status="unknown-version", why="it is format %d where this script reads %d" % (version, LAST_START_VERSION))
    why = _valid_last_start(obj)
    if why is not None:
        return dict(out, status="unreadable", why=why)
    out["status"] = "ok"
    for key in ("date", "run", "path", "how_far", "smoke", "roles", "sign_ins", "shapes"):
        out[key] = obj[key]
    return out


def own_grant_problem(base, act):
    """THE CALLER'S OWN AWAY GRANT, by its owner's test: the setup script's
    `own_grant_refusal`, asked in this process and never copied — None, or
    the reason as ONE text. The calling session is refused only where it is
    the recorded composer of a run of this checkout whose grant cannot be
    ruled out; another run's grant, and a shell with no session id (the
    operator's own), stop nothing — that owner's rules, unchanged. `act` is
    what a composer that is away does not do, for the refusal's words. A
    test that cannot be made is a refusal."""
    try:
        setup = load_file(_own_dir() / SETUP_NAME, "loop_setup_runtime")
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return setup.own_grant_refusal(base, act)
    except (Exception, SystemExit) as e:
        return ("scripts/%s beside this script could not be asked whether this session composes a run under an away grant "
                "(%s), so that is not known and nothing is written" % (SETUP_NAME, _said(e)))


def store_last_start(base, rt, flags):
    """`last-start store` (the module docstring): returns the lines to
    print; every failure leaves through `stop`, exit 3, nothing replaced."""
    def not_stored(why):
        stop("last-start not stored", why)

    path_word = _choice(flags, "--path", STORE_PATHS)
    how_far = _choice(flags, "--how-far", HOW_FAR)
    smoke = _choice(flags, "--smoke", SMOKE)
    iso, plan = flags.get("--iso"), flags.get("--plan")
    if iso is None or not ISO_RE.match(iso):
        refuse("--iso <run id> is required: a run id of letters, digits, dot, underscore and dash")
    if plan is None or not os.path.isabs(plan):
        refuse("--plan </abs plan> is required: the plan file that holds the run's settings line")
    signs = flags.get("--sign-in", [])
    if not all(SURFACE_RE.match(s) for s in signs):
        refuse("--sign-in names a surface in plain words (letters, digits, blank, . _ : / @ -), at most 80 characters")
    shapes = flags.get("--shape", [])
    if not all(_plain(s) for s in shapes):
        refuse("--shape is one command shape: plain text with no double quote, at most 400 characters")
    why = base_problem(base)
    if why is not None:
        not_stored(why)
    # NOTHING IS WRITTEN UNDER THE CALLER'S OWN BOUND GRANT (the plan's Critical Constraint 2; peer round 43 PR-MED-001):
    # what this file holds is what the operator confirmed, and a composer that is away has nobody to confirm anything.
    # Asked before the first thing is made or replaced — the loops folder included
    why = own_grant_problem(base, "stores no start")
    if why is not None:
        not_stored(why)
    if not dir_fd_capable():
        not_stored("this host cannot open a folder or a file without following a link")
    # the roles come from the settings line, after the settings check has passed it
    text = read_text(plan)
    if text is None:
        not_stored("the plan file %s could not be read" % plan)
    found = rt.loop_config_candidates(text)
    if len(found) != 1:
        not_stored("the plan holds %d `Loop config:` lines where the settings check needs one" % len(found))
    result = rt.loop_config_check(found[0][1], "spawn")
    if result is None or result["conflicts"] or result["unresolved"]:
        not_stored("the plan's settings line does not pass the settings check — run "
                   "`python3 scripts/loop-journal.py config check --plan %s` and repair it first" % shlex.quote(plan))
    values = dict(result["values"])
    roles = {}
    for role in STORED_ROLES:
        if role not in values:
            continue
        roles[role] = {"backend": values[role], "model": values.get(role + ".model", ""),
                       "effort": values.get(role + ".effort", "inherit")}
        if not all(_plain(v, 200) for v in roles[role].values()):
            not_stored("the %s group of the settings line holds a value that cannot be stored as plain text" % role)
    if "executor" not in roles or "peer" not in roles:
        not_stored("the settings line names no executor or no peer")
    # where it goes: a path git ignores, then the checkout's own folders — each opened without following a link, and
    # every read, write, rename and removal below named relative to the ONE folder descriptor that open returned
    rel = LAST_START_REL
    tracked = tracked_word(base)
    if tracked == "tracked":
        not_stored("%s is tracked by git; the last start is a per-checkout file and is never written to a tracked one" % rel)
    if tracked is not None:
        not_stored("git could not say whether %s is tracked (%s); nothing is written to a file that may be the repository's" % (rel, tracked))
    code, _ = git(base, "check-ignore", "-q", "--", rel)
    if code != 0:
        not_stored("git does not ignore %s (or could not say); add `.cursor/loops/` to an ignore file first" % rel)
    loops_fd, why = open_loops(base, create=True)
    if loops_fd is None:
        not_stored(why or "the checkout has no .cursor folder")
    try:
        # ONE STORE AT A TIME for a checkout: the lock is held from before the read of the stored start to after the
        # read-back, and is given up with the descriptor
        if not lock_loops(loops_fd):
            not_stored("another start is storing this checkout's last start and did not finish in %d seconds; nothing was "
                       "written — run the command again" % int(LOCK_WAIT_S))
        return _store_in(loops_fd, base, rt, rel, path_word, how_far, smoke, iso, roles, signs, shapes, not_stored)
    finally:
        with contextlib.suppress(OSError):
            os.close(loops_fd)


def _store_in(loops_fd, base, rt, rel, path_word, how_far, smoke, iso, roles, signs, shapes, not_stored):
    """The stored object built and written inside the open `loops` folder."""
    before = read_last_start(base, loops_fd)
    if before["status"] == "unreadable" and before.get("why", "").startswith("it is a link"):
        not_stored("%s is a link or cannot be opened; it is never written through" % rel)
    if before.get("failure") == "io":
        # the file is there and its bytes did not come back: what it holds is not known, so it is not "no stored start" —
        # a write now would drop every shape it confirms, with the run and the date of each (peer round 42 PR-MED-004)
        not_stored("%s is there and %s; the stored start is left as it is — run the command again"
                   % (rel, before.get("why", "it could not be read")))
    old = before if before["status"] == "ok" else None
    if path_word == "last":
        if old is None:
            not_stored("--path last repeats a stored start, and this checkout has none")
        path_word = old["path"]
    today = rt.now_iso()
    kept = list(old["shapes"]) if old is not None else []
    have = set(s["shape"] for s in kept)
    new = []
    for shape in shapes:
        if shape not in have:
            have.add(shape)
            new.append({"shape": shape, "run": iso, "date": today})
    obj = {"last_start": LAST_START_VERSION, "date": today, "run": iso, "path": path_word, "how_far": how_far, "smoke": smoke,
           "roles": roles, "sign_ins": sorted(set(signs)), "shapes": kept + new}
    why = _valid_last_start(obj)
    if why is not None:
        not_stored(why)
    payload = (json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
    # THE EXACT BYTES ARE JUDGED BEFORE THEY REPLACE ANYTHING (peer round 41 PR-MED-005): a record the reader would refuse
    # for its size is never renamed over a record it reads — the stored start, and every earlier confirmation in it, stays
    if len(payload) > LAST_START_CAP:
        not_stored("the record would be %d bytes, more than the %d this script reads back; the stored start is left as it is "
                   "— it holds more confirmed shapes than one file takes: remove the ones no plan needs from %s"
                   % (len(payload), LAST_START_CAP, rel))
    final = last_start_file(base)
    tmp = ".last-start.%s.tmp" % binascii.hexlify(os.urandom(8)).decode("ascii")
    made = False
    try:
        # a new file of this folder, never an existing name and never a link; its mode is set on the open descriptor
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=loops_fd)
        made = True
        with os.fdopen(fd, "wb") as fh:
            os.fchmod(fh.fileno(), 0o600)
            fh.write(payload)
        os.replace(tmp, LAST_START_NAME, src_dir_fd=loops_fd, dst_dir_fd=loops_fd)
        made = False
    except OSError as e:
        if made:
            with contextlib.suppress(OSError):
                os.unlink(tmp, dir_fd=loops_fd)
        not_stored("%s while writing %s" % (errno.errorcode.get(e.errno, "an error"), rel))
    after = read_last_start(base, loops_fd)
    if after["status"] != "ok" or after["shapes"] != obj["shapes"] or after["roles"] != roles:
        stop("last-start stored but not verified", "%s was replaced and does not read back as written; look at it" % rel)
    return ["last-start: stored %s (path=%s how_far=%s smoke=%s shapes=%d new=%d)"
            % (final, path_word, how_far, smoke, len(obj["shapes"]), len(new))]


# --- the settings line a path would write (D9) -------------------------------------------------------------

def scope_of(how_far, smoke):
    """The away scope the two answers map onto (D8): `none` binds no grant."""
    tokens = (("smoke",) if smoke == "agent" else ()) + RUNG_TOKENS[how_far]
    return ",".join(tokens) if tokens else "none"


def line_groups(path, roles, account=None, fallback=None, router=False):
    """The `Loop config:` line a fast path writes, as its groups — [[(key,
    value, quoted?)]]: the role groups, then the preset. `roles` is {role:
    {model, effort}}; `account` is {profile, profile_dir} or None for the
    default account; nothing is checked here. An effort is written bare, as
    the settings line's grammar has it; a model, a name and a folder are
    quoted."""
    architect = PRESET_ARCHITECT[path]
    backend = dict(PRESET_BACKENDS)
    ex = [("executor", backend["executor"], False), ("model", roles["executor"]["model"], True),
          ("effort", roles["executor"]["effort"], False)]
    if account is not None and account.get("profile"):
        ex.append(("profile", account["profile"], True))
        if account.get("profile_dir"):
            ex.append(("profile_dir", account["profile_dir"], True))
    groups = [ex, [("peer", backend["peer"], False), ("model", roles["peer"]["model"], True),
                   ("effort", roles["peer"]["effort"], False)]]
    if architect == "on":
        d = roles.get("delegate") or {"model": "", "effort": ""}
        groups.append([("delegate", backend["delegate"], False), ("model", d["model"], True), ("effort", d["effort"], False),
                       ("subagent_type", PRESET_SUBAGENT, True), ("agent_loc", "project" if router else "profile", False)])
    groups.append([("architect", architect, False)])
    if architect == "on":
        groups.append([("delegation", PRESET_DELEGATION, False)])
    for key, value in PRESET_SETTINGS:
        groups.append([(key, value, False)])
        if key == "notify":
            if fallback:
                groups.append([("profile-fallback", fallback, True)])
            if router:
                groups.append([("router", "on", False)])
    return groups


def render_line(groups):
    return "; ".join(" ".join(('%s="%s"' if quoted else "%s=%s") % (k, v) for k, v, quoted in g) for g in groups)


def build_line(path, roles, account=None, fallback=None, router=False):
    return render_line(line_groups(path, roles, account, fallback, router))


def line_written(groups):
    """{key: value} of every value a line's groups write, each key as the
    helper's parse names it — a role group's own keys dotted behind the
    role."""
    out = {}
    for g in groups:
        lead = g[0][0]
        for n, (k, v, _quoted) in enumerate(g):
            out[k if n == 0 or lead not in STORED_ROLES else "%s.%s" % (lead, k)] = v
    return out


def peer_rules():
    """(model pattern, effort pattern) — the codex peer launcher's own two
    parameter rules, read from the launcher beside this script and never
    written a second time here (peer round 42 PR-MED-010)."""
    mod = load_file(_own_dir() / LAUNCHER_NAME, "loop_peer_launcher_runtime")
    model, effort = getattr(mod, "MODEL_RE", None), getattr(mod, "EFFORT_RE", None)
    if not (hasattr(model, "match") and hasattr(effort, "match")):
        raise ImportError("it names no MODEL_RE and EFFORT_RE")
    return model, effort


def roles_problem(roles):
    """Why these role answers cannot stand on a settings line a run starts
    from — ONE text, or None. For a fresh answer and for a stored one alike
    (peer round 42 PR-MED-009, PR-MED-010):
      * an EFFORT is one token. It is written bare, so a blank, a `;` or an
        `=` in it would end the value, or the group, and begin a setting the
        operator never answered;
      * the PEER's model, and its effort unless that is `inherit` (which the
        builder leaves out of the peer's command), are held to the peer
        launcher's own two rules — a display name with blanks, or an effort
        in capitals, would pass the settings check as text and be refused at
        the first peer round, after the build."""
    for role in STORED_ROLES:
        v = roles.get(role)
        if v is not None and not EFFORT_TOKEN_RE.match(v["effort"]):
            return ("the %s effort is not one word (letters, digits, dot, underscore and dash, at most 40) — a blank, a `;` "
                    "or an `=` in it would begin another setting on the line; give one of the effort options, or `inherit`" % role)
    peer = roles.get("peer")
    if peer is None:
        return None
    try:
        model_re, effort_re = peer_rules()
    except Exception as e:
        return ("scripts/%s beside this script could not be asked for the peer's parameter rules (%s) — an install where "
                "only one of the two files was updated" % (LAUNCHER_NAME, _said(e)))
    if not model_re.match(peer["model"]):
        return ("the peer model is not a model slug the peer launcher takes (%s) — give the catalog's slug, as "
                "gpt-6.2-astra, not a display name" % model_re.pattern)
    if peer["effort"] != "inherit" and not effort_re.match(peer["effort"]):
        return ("the peer effort is not an effort the peer launcher takes (%s) — give one of the peer model's effort "
                "options in lower case, or `inherit`" % effort_re.pattern)
    return None


def line_account(executor, router):
    """The account as the settings line carries it: the default account is
    `profile="default"` with no folder — except under router=on, where every
    `claude -p` role group names its folder (the settings check's R09)."""
    if executor is None:
        return None
    if executor.get("label") == "default":
        return {"profile": "default", "profile_dir": executor.get("profile_dir") if router else None}
    return {"profile": executor.get("profile"), "profile_dir": executor.get("profile_dir")}


def check_line(rt, line, written=None):
    """The records helper's settings check on an UNWRITTEN line, in this
    process: (passes, [finding]). With `written` — {key: value} of every
    value this script put on the line (`line_written`) — THE LINE IS READ
    BACK FIRST (peer round 42 PR-MED-009), through the helper's own parse:
    it must hold those keys, each once with the value written, no other key,
    and no group or key the helper passed over. A line that passes the
    settings check and says something other than what was answered is not a
    passed line."""
    if written is not None:
        try:
            stored, warns, _parsed = rt.loop_config_parse(line)
        except Exception as e:
            return False, ["the line could not be read back (%s)" % _said(e)]
        back = dict((k, v[0]) for k, v in stored.items() if len(v) == 1)
        odd = (["%s: %s" % w for w in warns] + ["%s is on the line and was not written" % k for k in sorted(set(stored) - set(written))]
               + ["%s does not read back as written" % k for k in sorted(written) if back.get(k) != written[k]])
        if odd:
            return False, ["the line does not read back as it was written (%s) — an answer holds a character that ends a value "
                           "or a group; nothing was written" % _plain_or(odd[0])]
    result = rt.loop_config_check(line, "spawn")
    if result is None:
        return False, ["the line holds no key=value group"]
    findings = (["conflict: %s: %s" % c for c in result["conflicts"]] + ["unresolved: %s: %s" % u for u in result["unresolved"]])
    return not findings, findings + ["warn: %s: %s" % w for w in result["warns"]]


def line_from_last(rt, last, account, fallback, router):
    """(line, passes, findings) for Same as last run, or (None, False,
    [why]) when the stored start is not one a fast path can repeat."""
    if last.get("status") != "ok":
        return None, False, ["no last start is stored (%s)" % last.get("status", "none")]
    if last["path"] not in FAST_PATHS:
        return None, False, ["the last start was the Custom path, whose settings are not stored"]
    roles = dict((r, {"model": v["model"], "effort": v["effort"]}) for r, v in last["roles"].items())
    backend = dict(PRESET_BACKENDS)
    for r, v in last["roles"].items():
        if v["backend"] != backend.get(r):
            return None, False, ["the stored %s backend is %s, which a fast path does not write" % (r, v["backend"])]
    if last["path"] == "architect" and "delegate" not in roles:
        return None, False, ["the stored start is Architect on and stores no delegate"]
    if last["path"] == "architect" and not FULL_ID_RE.match(roles["delegate"]["model"]):
        return None, False, ["the stored delegate model is an alias, not a full model id"]
    why = roles_problem(roles)
    if why is not None:
        return None, False, ["the stored start is not repeated: %s" % why]
    groups = line_groups(last["path"], roles, account, fallback, router)
    line = render_line(groups)
    passes, findings = check_line(rt, line, line_written(groups))
    return line, passes, findings


def preset_lines(path):
    lines = ["preset: path=%s" % path]
    for role, backend in PRESET_BACKENDS:
        if role != "delegate" or PRESET_ARCHITECT[path] == "on":
            lines.append("setting: %s=%s — its model and effort are asked" % (role, backend))
    lines.append("setting: architect=%s" % PRESET_ARCHITECT[path])
    if PRESET_ARCHITECT[path] == "on":
        lines.append("setting: delegation=%s" % PRESET_DELEGATION)
        lines.append("setting: delegate subagent_type=%s agent_loc=profile (project under router=on)" % PRESET_SUBAGENT)
    lines += ["setting: %s=%s" % kv for kv in PRESET_SETTINGS]
    lines += ["not-asked: %s" % t for t in NOT_ASKED]
    lines += ["departure: %s" % t for t in DEPARTURE]
    lines.append("grants: %s — every worker holds these three; the plan's own verification shapes are derived for it" % ", ".join(FIXED_SHAPES))
    return lines


def answered_roles(path, flags):
    """The role answers of the Standard or the Architect on path, from the
    command line — {role: {model, effort}} — for `preset` and for `write`
    alike. Anything a settings line cannot carry is a usage refusal."""
    need = ANSWER_FLAGS + (("--delegate-model", "--delegate-effort") if path == "architect" else ())
    missing = [f for f in need if f not in flags]
    if missing:
        refuse("the settings line of the %s path needs %s" % (path, ", ".join(missing)))
    if path == "standard" and any(f.startswith("--delegate") for f in flags):
        refuse("the standard path has no delegate")
    if not all(_plain(flags[f], 200) for f in need):
        refuse("a model or an effort is plain text with no double quote")
    if path == "architect" and not FULL_ID_RE.match(flags["--delegate-model"]):
        refuse("--delegate-model is a FULL model id — a name that holds a hyphen and a digit, as claude-opus-5-5; "
               "an alias is resolved to its full id first, and the agent definition is pinned to that")
    roles = {"executor": {"model": flags["--executor-model"], "effort": flags["--executor-effort"]},
             "peer": {"model": flags["--peer-model"], "effort": flags["--peer-effort"]}}
    if path == "architect":
        roles["delegate"] = {"model": flags["--delegate-model"], "effort": flags["--delegate-effort"]}
    why = roles_problem(roles)
    if why is not None:
        refuse(why)
    return roles


def cmd_preset(flags):
    path = _choice(flags, "--path", ("standard", "architect", "last"))
    router = flags.get("--router")
    if router not in (None, "on"):
        refuse("--router takes `on`; leave it out where the router is not in use")
    for name in ("--executor-profile-dir", "--profile-fallback"):
        if name in flags and (not os.path.isabs(flags[name]) or not _plain(flags[name])):
            refuse("%s is an absolute folder path with no double quote" % name)
    if "--executor-profile-dir" in flags and "--executor-profile" not in flags:
        refuse("--executor-profile-dir needs --executor-profile beside it")
    account = None
    if "--executor-profile" in flags:
        if not _plain(flags["--executor-profile"], 200):
            refuse("--executor-profile is plain text with no double quote")
        account = {"profile": flags["--executor-profile"], "profile_dir": flags.get("--executor-profile-dir")}
    given = [f for f in ANSWER_FLAGS + ("--delegate-model", "--delegate-effort") if f in flags]
    rt = load_helper()
    if path == "last":
        if given:
            refuse("--path last takes its roles from the stored last start, never from %s" % given[0])
        why = base_problem(flags["--base"])
        if why is not None:
            stop("preset", why)
        last = read_last_start(flags["--base"])
        line, passes, findings = line_from_last(rt, last, account, flags.get("--profile-fallback"), router == "on")
        if line is None:
            stop("preset", findings[0])
        lines = preset_lines(last["path"])
        lines.insert(1, "last: run=%s date=%s how_far=%s smoke=%s scope=%s" % (last["run"], last["date"], last["how_far"],
                                                                         last["smoke"], scope_of(last["how_far"], last["smoke"])))
    else:
        lines = preset_lines(path)
        if not given:
            _out(lines)
            return 0
        roles = answered_roles(path, flags)
        groups = line_groups(path, roles, account, flags.get("--profile-fallback"), router == "on")
        line = render_line(groups)
        passes, findings = check_line(rt, line, line_written(groups))
    if not passes:
        for f in findings:
            _stderr_line("start: preset: %s" % f)
        stop("preset", "the settings line this path would write does not pass the settings check; nothing was written", 4)
    _out(lines + ["Loop config: %s" % line] + ["config check: %s" % f for f in findings] + ["config check: passed (nothing was written)"])
    return 0


# --- the sections of `read` that call another script ---------------------------------------------------------

def setup_section(base):
    """The setup script's `list`, in this process — its ROWS, as that script
    builds them (`list_entries`: name, status, detail, command), never its
    printed lines: a printed row is cut by a ` — ` that a checkout's own
    name may hold (peer round 41 PR-LOW-002)."""
    try:
        setup = load_file(_own_dir() / SETUP_NAME, "loop_setup_runtime")
        entries = None
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            entries = setup.list_entries({"--base": base})
        legacy = setup.OLD_UNIT_HERE
    except (Exception, SystemExit) as e:
        return dict(setup_rows([]), status="unread", detail="scripts/%s could not be asked for its rows (%s)" % (SETUP_NAME, _said(e)))
    # WHETHER THIS CALLER MAY BE OFFERED ANYTHING (peer round 42 PR-MED-005) — the setup script's own two tests, the ones
    # its `add` and its `watcher-service` make before they write: whose checkout the caller's shell stands in, and the
    # caller's own away grant. They are asked here, never copied; a test that cannot be made is a refusal
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            refusal = setup.checkout_refusal(base) or setup.own_grant_refusal(base, "runs no set-up command")
    except (Exception, SystemExit) as e:
        refusal = "the setup script's own tests of the caller could not be made (%s)" % _said(e)
    return setup_rows(entries, legacy, refusal, os.environ.get(HOST_VARIABLE) == "1")


WATCHER_DUE = ("not running", "heartbeat stale")     # the watcher row's two readings on which the service is acted on (step 17)
HOST_VARIABLE = "CLAUDECODE"    # `1` in a Claude Code session's shell — Preflight step 15's own test of the composer's host


def setup_rows(entries, legacy_words="it is THIS checkout's watcher", refusal=None, claude_host=True):
    """The setup script's rows, and what a start does with them — Preflight
    step 17's rule, "What starts the watcher" (peer round 41 PR-MED-002):
    `rows`; `lacks`, the entries that read `missing`; `yes`, the commands the
    one "set up this computer" yes runs; `start_service`, the service's
    command that needs no yes, else null.
      * every missing permission line's command is on `yes`;
      * THE HANDOVER FIRST, whatever the service row's status and whatever
        the watcher's row reads: a row whose detail says the old single unit
        is THIS checkout's watcher, its command ending `--install`, is on
        `yes` — stopping that unit is the operator's;
      * otherwise the service is acted on ONLY where the watcher's row reads
        `not running` or `heartbeat stale`: with a fresh heartbeat a watcher
        started by hand stays the operator's, and nothing is started beside
        it. There, a `missing` service row's command is on `yes` while it
        ends `--install` (no template on this computer), and is
        `start_service` where the template is already there — the yes was
        given on this computer, and the composer runs it without asking.
    WHO IS OFFERED (peer round 42 PR-MED-005; Preflight step 15's offer
    conditions, which step 17's share). `rows` and `lacks` are the inventory
    and are always given; a COMMAND is listed only where the setup script
    would run it for this caller:
      * `refusal` — the setup script's own word that the caller's shell does
        not stand in the main checkout, or that the caller composes a run
        whose away grant is its own: nothing is on `yes`, nothing is
        `start_service`, and `offer` is `no` with that reason in `offer_why`;
      * the permission lines are Claude Code's: they are on `yes` only where
        `claude_host` — the shell says the composer's host is Claude Code.
        Elsewhere they stay in `lacks`, named in `host_only`, and the
        service's command is listed as on any host."""
    out = {"status": "ok", "rows": [], "lacks": [], "yes": [], "start_service": None,
           "offer": "no" if refusal else "yes", "offer_why": refusal or "", "claude_host": bool(claude_host), "host_only": []}
    for entry in entries:
        if not (isinstance(entry, (tuple, list)) and len(entry) == 4 and all(isinstance(x, str) for x in entry)):
            return dict(out, status="unread", detail="the setup script's rows are not four fields each", rows=[], lacks=[], yes=[],
                        host_only=[])
        row = dict(zip(("entry", "status", "detail", "command"), entry))
        out["rows"].append(row)
        if row["status"] == "missing":
            out["lacks"].append(row["entry"])
            if row["entry"].endswith("-permission") and not row["command"].startswith("by hand:"):
                if not claude_host:
                    out["host_only"].append(row["entry"])
                elif not refusal:
                    out["yes"].append(row["command"])
    watcher = next((r for r in out["rows"] if r["entry"] == "watcher-line"), None)
    service = next((r for r in out["rows"] if r["entry"] == "watcher-service"), None)
    if refusal or service is None or " watcher-service " not in service["command"]:
        return out
    install = service["command"].endswith(" --install")
    due = watcher is not None and watcher["status"] == "missing" and watcher["detail"].startswith(WATCHER_DUE)
    if install and legacy_words.strip(" —") in service["detail"]:
        out["yes"].append(service["command"])
    elif due and service["status"] == "missing":
        if install:
            out["yes"].append(service["command"])
        else:
            out["start_service"] = service["command"]
    return out


def runs_section(base, rt):
    """(every run of the checkout as the helper's `watch_runs` reads it,
    `other_runs`). Each run is given the plan it builds twice over
    (Decision 11): `owner_plan`, the plan key of its recorded `plan=` — the
    journal's, else a live marker's own, else its policy log's first
    snapshot — and `owner_rel`, that plan's path within the run's own
    checkout where the records place it (`placed_plan`: under the journal's
    `worktree=`, or under this base checkout, where a `branch` or `none` run
    and every marker stand — and in no other checkout that stands inside the
    base's folder), else None. `reserves` reads the two.
    `other_runs` also carries `owners`, {run id: (owner_plan, owner_rel)} of
    its live runs, for the claim's rescan (`beside_refusal`); the document
    `read` prints leaves it out, and prints each run's plan as one name —
    its path for a plan outside the root plans folder, else its plan key,
    as it always was."""
    try:
        runs, problem = rt.watch_runs(base)
    except Exception as e:
        runs, problem = [], _said(e)
    out = {"runs": [], "ask": False}
    if problem:
        out["problem"] = problem
        out["ask"] = True     # a folder that cannot be listed is never "no other run"
    out["owners"] = {}
    loops = os.path.join(base, ".cursor", "loops")
    for run in runs:
        run["owner_plan"] = plan_key(run.get("plan"))
        run["owner_rel"] = placed_plan(run.get("plan"), run.get("worktree"), base) if run["owner_plan"] is not None else None
        if run.get("marker") != "live":
            continue
        mode, mkv = "unknown", {}
        try:
            data = rt._away_read_bytes(os.path.join(loops, run["iso"] + "-active"), follow=False, cap=rt.AWAY_CENSUS_CAP)
            mkv = rt._rc_parse_kv_lines(data.decode("utf-8").splitlines())[0]
            mode = mkv.get("mode") or "unknown"
        except Exception:
            pass
        mode = mode if mode in ("worktree", "branch", "none") else "unknown"
        if run["owner_plan"] is None:
            run["owner_plan"] = plan_key(mkv.get("plan")) or snapshot_plan(rt, loops, run["iso"])
            # ... and where that plan is: a marker and a snapshot of a run with no journal name it in this base checkout
            recorded = mkv.get("plan") if plan_key(mkv.get("plan")) else snapshot_plan(rt, loops, run["iso"], whole=True)
            run["owner_rel"] = placed_plan(recorded, None, base) if run["owner_plan"] is not None else None
        rel = run["owner_rel"]
        out["owners"][run["iso"]] = (run["owner_plan"], rel)
        out["runs"].append({"iso": run["iso"], "mode": mode, "plan": run["owner_plan"] if rel is None or rel.startswith(PLAN_FOLDER + "/") else rel,
                            "journal": run.get("journal")})
        out["ask"] = out["ask"] or mode != "worktree"
    return runs, out


def snapshot_plan(rt, loops, iso, whole=False):
    """The plan a run with no journal builds, from its policy log: the plan=
    of the first `OWNERSHIP: config-snapshot` record that names this run —
    the record Preflight step 13 writes at every run's start, in every
    isolation mode. None when the log is not there, cannot be read, or holds
    no such record: the run's plan is then not known, and is not guessed.
    The plan key of that `plan=`; with `whole`, the recorded path itself."""
    try:
        lines, _err = rt._away_read_policy(os.path.join(loops, "%s-policy.log" % iso))
    except Exception:
        return None
    for raw in lines or []:
        line = raw.rstrip("\r\n")
        if not line.startswith("OWNERSHIP: config-snapshot "):
            continue
        try:
            kv = rt.parse_kv(line[len("OWNERSHIP:"):])[0]
        except Exception:
            continue
        if kv.get("iso") == iso and plan_key(kv.get("plan")):
            return kv.get("plan") if whole else plan_key(kv.get("plan"))
    return None


def grants_section(base, rt):
    """(`census`, `finished_grants`) — from the records helper's own `away
    census`, its lines read; a closed run's end command is the census's."""
    census = {"status": "ok", "logs": 0, "bound": 0}
    try:
        code, text, err = captured(rt.cmd_away_census, {"--base": base})
    except Exception as e:
        return dict(census, status="unread", detail=_said(e)), []
    lines = [l for l in text.split("\n") if l]
    if code != 0 or not lines or not lines[-1].startswith("census: logs="):
        return dict(census, status="unread", detail="the census exited %s: %s" % (code, " ".join(err.split())[:200])), []
    tail = rt.parse_kv(lines[-1][len("census: "):])[0]
    census["logs"], census["bound"] = int(tail.get("logs", "0") or 0), int(tail.get("bound", "0") or 0)
    finished = []
    for i, line in enumerate(lines[:-1]):
        nxt = lines[i + 1]
        if not line.startswith("census: iso=") or not nxt.startswith("recipe: "):
            continue
        kv = rt.parse_kv(line[len("census: "):])[0]
        if kv.get("state") != "bound":
            continue
        iso, log_root = kv.get("iso", ""), kv.get("log_root")
        try:
            away = rt.watch_away(os.path.join(base, ".cursor", "loops", "%s-policy.log" % iso), iso, kv.get("plan"), log_root)
        except Exception:
            continue
        if away.get("state") != "bound" or away.get("release") or away.get("problems"):
            continue     # a release step in flight, or records that cannot be read: never on the list
        age = kv.get("probe_age_min")
        # WHEN THE RUN CLOSED (peer round 41 PR-LOW-001), apart from when its grant was given: the journal's own
        # `closed=`, else the time its `merged=` leads with, else null — an explicit "not known" for a journal without either
        closed = None
        try:
            jkv = rt.away_run_journal(base, iso)[0] or {}
            closed = jkv.get("closed") or (jkv.get("merged") or "").split(" ")[0] or None
        except Exception:
            closed = None
        finished.append({"iso": iso, "grant": kv.get("grant"), "scope": kv.get("scope"), "granted": kv.get("ts"),
                         "closed": closed if isinstance(closed, str) and _plain(closed, 40) else None,
                         "journal": kv.get("journal"), "last_activity_min": int(age) if (age or "").isdigit() else None,
                         "end_command": nxt[len("recipe: "):]})
    return census, finished


SUBMODULES_SHOWN = "--ignore-submodules=none"      # every `git status` of the source-state gate (the journal's `base_status` is the plain listing)


def base_state(base, plan):
    """The base checkout's uncommitted state by class. `plan` is the chosen
    plan as `read` names it, or None: its own file — at its path within the
    repository, in whichever plans folder it lies — is the class `plan`."""
    out = {"status": "ok", "clean": True, "plan": [], "tracked": [], "untracked": [], "more": 0}
    plan_rel = plan_rel_of(plan) if plan else None

    def entries(*more):
        """[(XY, path)] of one `git status`, or None when it cannot be read.
        SUBMODULE REPORTING IS PINNED, as untracked-file reporting is (peer round 70 PR-MED-002): with
        `diff.ignoreSubmodules=all`, or `ignore = all` on a submodule, git drops a submodule checked out at another commit
        from this list, and the source-state gate would pass work the run does not start from. `none` overrides both
        settings and lists what a default configuration lists — a changed pointer, and a submodule's own uncommitted work."""
        code, text = git(base, "status", "--porcelain=v1", "-z", SUBMODULES_SHOWN, *more)
        if code != 0:
            return None
        got, parts, i = [], text.split("\0"), 0
        while i < len(parts):
            entry = parts[i]
            i += 1
            if len(entry) < 4:
                continue
            got.append((entry[:2], entry[3:]))
            if "R" in entry[:2] or "C" in entry[:2]:
                # git gives the destination, then the path it was renamed or copied FROM. A rename removes its source — a
                # tracked change of its own, listed as one (peer round 42 PR-MED-003: a file renamed INTO the chosen plan
                # read as "the plan's own file" and nothing else); a copy leaves its source as it was, and it is not listed
                source = parts[i] if i < len(parts) else ""
                i += 1
                if "R" in entry[:2] and source:
                    got.append(("D ", source))
        return got

    found = entries("--untracked-files=normal")
    if found is None:
        return dict(out, status="unread", clean=False, detail="git status could not be read")
    listed = []
    for xy, path in found:
        # git prints a folder that holds no tracked file as ONE entry, `dir/`. Where that folder holds the chosen plan —
        # a checkout's first plan, not yet committed — its files are asked for one by one, so the plan is classed as the
        # plan and not as unrelated work (peer round 40 PR-MED-003); every other folder stays the one entry it was
        if xy == "??" and path.endswith("/") and plan_rel is not None and plan_rel.startswith(path):
            inner = entries("--untracked-files=all", "--", path)
            if inner is None:
                return dict(out, status="unread", clean=False, detail="git status could not be read")
            listed += [e for e in inner if e[0] == "??"]
        else:
            listed.append((xy, path))
    # GIT'S STATUS IS THE INVENTORY, AND A FILE BEHIND AN INDEX FLAG IS NOT ON IT — A KNOWN LIMIT (peer rounds 73 and 74).
    # `assume-unchanged` and `skip-worktree` take a tracked file out of every `git status`, however it is changed, so a
    # change of one is not listed here and the second screen does not ask about it. Round 73 compared each flagged file
    # with its index entry; round 74 showed what that comparison did — it ran the checkout's clean filter, which may
    # write, on a step that writes nothing, and it read an unchanged flagged link as changed — and it was taken back
    # whole. The flag is the operator's own word to git that the file's local state is to be ignored. The PLAN's file is
    # not under this limit: `cmd_write` compares its text with the committed one
    for xy, path in listed:
        out["clean"] = False
        key = "plan" if path == plan_rel else "untracked" if xy == "??" else "tracked"
        if len(out[key]) < LIST_CAP:
            out[key].append(path)
        else:
            out["more"] += 1
    return out


def _as_read(value, depth=4):
    """A value of another program's JSON answer, passed through for display:
    text without a control character (cut at 400), numbers, true, false,
    null, and lists and objects of those to a small depth and size. Anything
    else — and anything deeper — is null."""
    if value is None or isinstance(value, (bool, int)):
        return value
    if isinstance(value, float):
        return value if value == value and abs(value) != float("inf") else None     # never a NaN or an infinity in the document
    if isinstance(value, str):
        return value[:400] if _clean(value) else None
    if depth <= 0:
        return None
    if isinstance(value, list):
        return [_as_read(v, depth - 1) for v in value[:LIST_CAP]]
    if isinstance(value, dict):
        return dict((k[:80], _as_read(v, depth - 1)) for k, v in list(value.items())[:LIST_CAP] if isinstance(k, str) and _clean(k))
    return None


def peer_roots():
    tmpdir = os.environ.get("TMPDIR") or ""
    return list(PEER_ROOTS) + ([tmpdir] if os.path.isabs(tmpdir) else [])


def router_section(base, rt, account_dirs, roots):
    """The router's state (the module docstring): on only where it is
    detected and every check passes."""
    out = {"state": "absent", "detail": "", "bin": None, "codex_home": "ok", "status_read": None, "picks": None, "skipped": None}

    def absent(why):
        out["detail"] = why
        return out

    found = shutil.which(ROUTER_COMMAND)
    if found is None:
        return absent("command absent")
    real = os.path.realpath(found)
    out["bin"] = real
    # WHERE THE PROGRAM LIES IS JUDGED BEFORE IT IS RUN (peer round 40 PR-HIGH-002): a program inside a folder a role may
    # write is one a role may have rewritten, so it is reported and never started — not even for its `--version`
    canon = [c for c in (rt._canon_quiet(r) for r in roots) if c]
    # the launcher's peer-writable roots, for the codex round: the command and every codex home lie outside them too
    peer = [c for c in (rt._canon_quiet(t) for t in peer_roots()) if c]
    here = rt._canon_quiet(real)
    inside = next((r for r in canon + peer if here and rt.path_inside(here, r)), None)
    if here is None or inside is not None:
        return absent("the command's realpath lies inside %s" % (inside or "a folder that cannot be resolved"))
    try:
        code, data = bounded(rt, [real, "--version"], CALL_TIMEOUT_S, cap=4096)
    except Exception as e:
        return absent("the route program could not be run (%s)" % _said(e))
    said = data.decode("utf-8", "replace").strip()
    if code != 0:
        return absent("the route program's --version %s" % exit_word(code))
    if said != ROUTE_VERSION:
        return absent("route_schema %s" % (said[len("route_schema "):][:40] if said.startswith("route_schema ") else "not answered"))
    home = os.environ.get("CODEX_HOME") or os.environ.get("HOME") or ""
    if not _clean(home):        # a line break is a control character: `_clean` refuses it with the rest
        out["codex_home"] = "not line-safe — the codex rounds run unrouted"
    candidates, unread = [], 0
    try:
        code, data = bounded(rt, [real, "status", "--json"], CALL_TIMEOUT_S)
        status = json.loads(data.decode("utf-8")) if code == 0 else None
    except Exception:
        status = None
    if not isinstance(status, dict):
        out["status_read"] = "status did not answer"
    else:
        out["status_read"] = "ok"
        # WHAT THE START SUMMARY'S `Router:` LINE PRINTS (peer round 42 PR-LOW-001), from this same answer and no second
        # call: the status object's `picks` (the model, other and codex pick) and its `skipped` map (the candidates the
        # router set aside, each with its reason), as read — text, numbers and lists of them only. Nothing else of the
        # object is carried; its record count is the Custom path's (the disposition table's row A26)
        out["picks"], out["skipped"] = _as_read(status.get("picks")), _as_read(status.get("skipped"))
        if status.get("records_ok") is False:
            return absent("records unreadable (reset leases.json by hand)")
        order = _dict(status.get("order"))
        for cls in ("model", "other", "codex"):
            for entry in _list(order.get(cls)):
                folder = entry if isinstance(entry, str) else entry.get("dir") if isinstance(entry, dict) else None
                if isinstance(folder, str) and folder:
                    candidates.append((cls, folder))
                else:
                    unread += 1
        if unread:
            out["status_read"] = "%d candidate entries of the status read name no folder this script can read" % unread
    for cls, folder in [("account", d) for d in account_dirs if d] + candidates:
        try:
            word, check = rt.route_dir_word(folder, canon + (peer if cls == "codex" else []))
        except Exception as e:
            word, check = "bad-dir", _said(e)
        if word:
            return absent("%s %s fails the folder rule (%s)" % ("an account folder of this run" if cls == "account" else "candidate",
                                                                folder, check))
    out["state"] = "on"
    return out


def gh_ready(rt):
    """(authenticated?, why not)."""
    found = shutil.which("gh")
    if found is None:
        return False, "gh is not on PATH"
    try:
        code, _data = bounded(rt, [found, "auth", "status"], CALL_TIMEOUT_S, cap=65536)
    except Exception as e:
        return False, "gh could not be run (%s)" % _said(e)
    return (True, "") if code == 0 else (False, "gh is not authenticated (`gh auth status` %s)" % exit_word(code))


# --- accounts and roles, from the probe's document -------------------------------------------------------------

def claude_section(probe_doc):
    """The `claude` program the probe PINNED — the one candidate whose
    logged-out isolation it observed — and that program's version, as the
    probe read them: {pinned, version}. Every spawn of the run is given this
    path (`--claude-bin`; the builder looks none up), so it is carried as
    read and never found again: on a host with two installations a second
    look could name the other one. `pinned` is null where the probe pinned
    none, or names a path that is not absolute plain text."""
    claude = _dict(_dict(probe_doc).get("claude"))
    pinned = claude.get("pinned")
    version = _dict(claude.get("version")).get("value")
    return {"pinned": pinned if isinstance(pinned, str) and os.path.isabs(pinned) and _plain(pinned, 4096) else None,
            "version": version if isinstance(version, str) and _plain(version, 200) else None}


def _identity(row, fallback):
    ident = row.get("identity") or row.get("marker_email") or fallback
    ident = str(ident).split(" (", 1)[0].strip()
    return ident if _plain(ident, 200) else fallback


def accounts_section(probe_doc, probe_mod):
    """The worker's account and the usage fallback, by the probe's ranker."""
    out = {"executor": None, "fallback": None, "second_account": False, "ask_fallback": False, "reason": "", "bands": {},
           "fallback_choices": [], "fallback_choices_refused": []}
    claude = _dict(_dict(probe_doc).get("claude"))
    default, profiles = _dict(claude.get("default_account")), [p for p in _list(claude.get("profiles")) if isinstance(p, dict)]
    rows = [{"label": "default", "usage": default.get("usage"), "recent_repos": default.get("recent_repos")}]
    rows += [{"label": p.get("dir"), "usage": p.get("usage"), "recent_repos": p.get("recent_repos")} for p in profiles]
    # ONE ACCOUNT MAY HAVE TWO LABELS (peer round 40 PR-MED-001): where the default store IS one of the profile folders —
    # the probe says so, `default_account.aliases_profile` — `default` and that folder are the same account
    alias = default.get("aliases_profile")
    twin = frozenset(("default", alias)) if isinstance(alias, str) and any(p.get("dir") == alias for p in profiles) else frozenset()
    out["second_account"] = 1 + len(profiles) - (1 if twin else 0) >= 2
    # THE READINGS THEMSELVES, PASSED THROUGH (peer round 41 PR-LOW-003): the warn-only usage baseline is printed from
    # these — the probe's own usage objects for the worker's account, for the fallback and for codex, as it read them
    readings = dict((r["label"], r["usage"]) for r in rows if isinstance(r["label"], str))
    out["usage"] = {"executor": None, "fallback": None, "codex": _dict(_dict(probe_doc).get("codex")).get("usage")}
    ranking = _dict(claude.get("pool_ranking"))
    out["bands"] = _dict(ranking.get("bands"))
    pick = ranking.get("recommended")

    def account(label):
        if label == "default":
            return {"label": "default", "profile": "default", "profile_dir": default.get("config_dir")
                    if _plain(default.get("config_dir") or "") else None}
        row = next((p for p in profiles if p.get("dir") == label), None)
        if row is None or not _plain(label or ""):
            return None
        return {"label": label, "profile": _identity(row, os.path.basename(label.rstrip("/"))), "profile_dir": label}

    out["executor"] = account(pick) if isinstance(pick, str) else None
    if out["executor"] is None:
        out["reason"] = ("the ranker's pick for the worker names a folder that cannot stand on a settings line (a double quote, a "
                         "control character, or a folder the probe did not list)" if isinstance(pick, str) else
                         "the ranker picked no account for the worker: %s" % str(ranking.get("reason") or "no usage was reported")[:240])
        return out
    out["usage"]["executor"] = readings.get(pick)
    # the fallback is another ACCOUNT: every label of the worker's own is taken out before the ranker is asked again
    own = twin if pick in twin else frozenset((pick,))
    rest = [r for r in rows if r["label"] not in own]
    try:
        second = probe_mod.rank_pool_candidates(rest) if rest else {"recommended": None, "reason": "there is no second account"}
    except Exception as e:
        second = {"recommended": None, "reason": "the ranker could not be asked (%s)" % _said(e)}
    chosen = account(second.get("recommended")) if isinstance(second.get("recommended"), str) else None
    if chosen is not None and chosen["profile_dir"]:
        out["fallback"] = chosen["profile_dir"]
        out["usage"]["fallback"] = readings.get(second.get("recommended"))
    else:
        out["ask_fallback"] = True
        out["reason"] = "no usage fallback could be picked: %s" % str(second.get("reason") or "")[:240]
        # WHAT MAY BE ANSWERED (peer round 48 PR-MED-004): every other account the probe read that the same ranker does not
        # read exhausted (`rejected`) and whose folder can stand on a settings line — a profile whose usage could not be
        # RANKED is still the operator's to choose; one the ranker gave no band at all is not listed
        bands = _dict(second.get("bands"))
        for row in rest:
            other = account(row["label"]) if isinstance(row["label"], str) else None
            if (other is not None and other["profile_dir"] and row["label"] in bands and bands[row["label"]] != "rejected"
                    and other["profile_dir"] not in out["fallback_choices"]):
                out["fallback_choices"].append(other["profile_dir"])
    return out


def peer_sign_in(probe_doc, probe_mod, router_on):
    """The codex peer's sign-in, as far as the probe read it: {state, detail}
    — `in`, `out` or `unknown` (peer round 41 PR-MED-003: a catalog that
    lists models says nothing of the account). The evidence is the probe's
    own `codex.accounts[]` row for THE EFFECTIVE HOME — `CODEX_HOME` of this
    shell, else `~/.codex` — and no other home's row ever decides:
      * `in`  — that row reads `ok` (or, where the probe lists no home at
        all, its usage exchange with the ambient home answered);
      * `out` — that row reads `logged-out`, no API-key variable the binary
        takes ahead of the home is set in this shell (the probe's own
        names), and no router is on to send the round to another home. A
        confirmed logout: the fast paths are not feasible on it;
      * `unknown` — anything else. Preflight step 5's check stays the
        composer's, before the first peer round."""
    codex = _dict(_dict(probe_doc).get("codex"))
    home = os.environ.get("CODEX_HOME") or os.path.join(os.path.expanduser("~"), ".codex")
    rows = [a for a in _list(codex.get("accounts")) if isinstance(a, dict) and isinstance(a.get("home"), str)]
    mine = next((a for a in rows if _same(a["home"], home)), None)
    status = mine.get("status") if mine is not None else None
    if mine is None and not rows and _dict(codex.get("usage")).get("status") == "ok":
        status = "ok"
    if status == "ok":
        return {"state": "in", "detail": "the effective codex home reads signed in"}
    if status == "logged-out":
        names = getattr(probe_mod, "CODEX_API_KEY_VARS", None)
        if not isinstance(names, (tuple, list)):
            return {"state": "unknown", "detail": "the codex home reads logged out, and this probe script names no API-key variables "
                                                  "to rule out"}
        keys = [n for n in names if isinstance(n, str) and os.environ.get(n)]
        if keys:
            return {"state": "unknown", "detail": "the codex home reads logged out, and %s is set in this shell — the binary takes "
                                                  "a key ahead of the home, which the probe does not read" % keys[0]}
        if router_on:
            return {"state": "unknown", "detail": "the codex home reads logged out, and the router may send a round to another home"}
        return {"state": "out", "detail": "the codex peer is signed out — the home %s reads logged out; sign in (`codex login`), "
                                          "or take the Custom path" % (home if _clean(home) else "of this shell")}
    return {"state": "unknown", "detail": "the probe did not read the effective codex home's sign-in (%s)"
                                          % (status if isinstance(status, str) and _plain(status, 40) else "no row for it")}


def stored_answers(rt, last, probe_doc):
    """({role: {model, effort}}, source) — the repo's last answers: the
    stored last start, else the newest stored settings line the probe found."""
    if last.get("status") == "ok":
        return dict((r, {"model": v["model"], "effort": v["effort"]}) for r, v in last["roles"].items()), "last-start"
    plans = _dict(_dict(probe_doc).get("plans"))
    offer = _dict(plans.get("q1_offer"))
    line = None
    if offer.get("offer") == "active":
        line = next((c.get("loop_config") for c in _list(plans.get("active_candidates"))
                     if isinstance(c, dict) and c.get("file") == offer.get("plan")), None)
    elif offer.get("offer") == "archived":
        line = _dict(plans.get("archived_fallback")).get("loop_config")
    if not isinstance(line, str):
        return {}, None
    try:
        stored = rt.loop_config_parse(line)[0]
    except Exception:
        return {}, None
    roles = {}
    for role in STORED_ROLES:
        if stored.get(role + ".model"):
            roles[role] = {"model": stored[role + ".model"][0], "effort": (stored.get(role + ".effort") or ["inherit"])[0]}
    return roles, "plan:%s" % offer.get("plan")


def roles_section(probe_doc, answers, source):
    """Each role's model and effort options from the probe, the last answer
    first where it is still offered."""
    doc = _dict(probe_doc)
    helpd = _dict(_dict(doc.get("claude")).get("help"))
    aliases = [a for a in _list(helpd.get("aliases")) if isinstance(a, str)]
    claude_efforts = [e for e in _list(helpd.get("efforts")) if isinstance(e, str)]
    codex = [m for m in _list(_dict(doc.get("codex")).get("models")) if isinstance(m, dict) and m.get("visibility") == "list"]
    out = {}

    def efforts(levels):
        """One model's effort options, a list of its own: the backend's
        levels, then `inherit` — the workflow's own choice on every effort
        item (no flag is passed), which no backend lists."""
        got = [e for e in _list(levels) if isinstance(e, str)]
        return got + ([] if "inherit" in got else ["inherit"])

    for role, backend in PRESET_BACKENDS:
        if backend == "codex":
            models = [{"model": m.get("slug"), "efforts": efforts(m.get("efforts")),
                       "default_effort": m.get("default_effort")} for m in codex if isinstance(m.get("slug"), str)]
        else:
            models = [{"model": a, "efforts": efforts(claude_efforts), "default_effort": None} for a in aliases]
        last = answers.get(role)
        # the delegate's options are ALIASES: its model is stored as a full model id, so an alias picked from this list is
        # resolved to its full id before it is given to `preset` or written (which refuse an alias)
        entry = {"backend": backend, "models": models, "last": None, "full_id_required": role == "delegate"}
        if last is not None:
            hit = next((m for m in models if m["model"] == last["model"]), None)
            in_catalog = True if hit is not None else (False if backend == "codex" else None)
            # true: the effort is listed; false: the levels are listed and this is not one — a KNOWN mismatch (Same as last
            # run is not offered on it); null: not judged — no list to hold it against
            if backend == "codex":
                # codex lists its levels PER MODEL: a model that is not listed, or lists no level, is not judged
                offered = (None if hit is None else True if last["effort"] in hit["efforts"] else
                           False if any(e != "inherit" for e in hit["efforts"]) else None)
            else:
                # the `claude` program lists ONE set of levels, for every model it runs (peer round 44 PR-MED-003) — so a
                # stored effort is held to it whether or not the stored model is one of the aliases: a delegate's model is
                # always a full id, and its effort was never judged. A model id that is merely not listed still stops nothing
                offered = (True if last["effort"] in efforts(claude_efforts) else False if claude_efforts else None)
            entry["last"] = {"model": last["model"], "effort": last["effort"], "in_catalog": in_catalog,
                             "effort_in_options": offered, "source": source}
            if in_catalog:
                models.sort(key=lambda m: m["model"] != last["model"])
                if offered:     # the last effort first, on the last model's own list only
                    hit["efforts"].sort(key=lambda e: e != last["effort"])
        out[role] = entry
    return out


def effort_gone(options, names):
    """The first of these roles whose answer holds an effort its model's own
    list is KNOWN not to hold (`effort_in_options` false, `roles_section`'s
    judgement) — or None. ONE test for a stored answer and for a fresh one
    (peer round 48 PR-MED-003): an effort that cannot be judged — the model
    not listed, no list read, `inherit` — is never a mismatch."""
    return next((r for r in names if (_dict(options.get(r)).get("last") or {}).get("effort_in_options") is False), None)


def routed_choices(rt, accounts, roots):
    """ON A ROUTED RUN, WHAT IS OFFERED IS WHAT IS TAKEN (peer round 49
    PR-LOW-001): each of `accounts.fallback_choices` is held to the helper's
    own folder rule (`route_dir_word`) with the roots the reading's router
    check used — the rule the worker's account and the ranker's pick were
    held to, since the run would be switched onto the folder. One that
    fails it leaves the choices and is listed, with the check it failed, on
    `accounts.fallback_choices_refused`. The ONE asking of that rule for the
    operator's fallback: the write step takes an answer only from the
    choices its own reading publishes (`fallback_choice`)."""
    canon = [c for c in (rt._canon_quiet(r) for r in roots) if c]
    kept = []
    for folder in accounts["fallback_choices"]:
        word, check = rt.route_dir_word(folder, canon)
        if word:
            accounts["fallback_choices_refused"].append({"dir": folder, "reason": "it fails the router's folder rule (%s)" % check})
        else:
            kept.append(folder)
    accounts["fallback_choices"] = kept


def fallback_choice(accounts, given):
    """THE OPERATOR'S FALLBACK, matched to one the reading offers (peer round
    48 PR-MED-004) — (the reading's own spelling of the folder, None), or
    (None, why). The question offers the probe's eligible profiles and
    `none`: so a folder is an answer only where it is, by its real path, one
    of `accounts.fallback_choices` — which on a routed run holds only the
    folders that pass the router's folder rule (`routed_choices`); one that
    failed it is refused with that reason."""
    choices = dict((os.path.realpath(c), c) for c in accounts.get("fallback_choices", []))
    refused = dict((os.path.realpath(r["dir"]), r["reason"]) for r in accounts.get("fallback_choices_refused", []))
    real = os.path.realpath(given)
    if real in refused:
        return None, ("--usage-fallback %s cannot take over: %s, and a routed run could not be switched onto it — repair the folder, "
                      "or answer another profile or `none`" % (given, refused[real]))
    folder = choices.get(os.path.realpath(given))
    if folder is None:
        return None, ("--usage-fallback %s is not a profile folder that can take over — this reading offers %s; the answer is one "
                      "of those, or `none`" % (given, ", ".join(sorted(choices.values())) or "no other profile"))
    return folder, None


# --- read ------------------------------------------------------------------------------------------------------

def probe_timeout(flags):
    timeout = PROBE_TIMEOUT_S
    if "--probe-timeout" in flags:
        try:
            timeout = float(flags["--probe-timeout"])
        except ValueError:
            timeout = -1.0
        if not 1.0 <= timeout <= 3600.0:
            refuse("--probe-timeout is a number of seconds from 1 to 3600")
    return timeout


def cmd_read(flags):
    base = flags["--base"]
    why = base_problem(base)
    if why is not None:
        stop("not-read", why)
    timeout = probe_timeout(flags)
    doc, _seen = read_document(base, load_helper(), flags.get("--plan"), timeout)
    sys.stdout.write(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")
    sys.stdout.flush()
    return 0


def read_document(base, rt, named, timeout):
    """(the read step's ONE document, what the write step takes from the
    same reading). `read` prints the first; `write` makes the same reading
    again before it creates anything — the path's feasibility, the plan, the
    accounts and the router are read by this one function, never a second
    way — and takes beside it the chosen plan's text and every run of the
    checkout, which the document does not carry."""
    doc = {"start_schema": START_SCHEMA, "generated": rt.now_iso(), "base": base}
    # THE START ITSELF, BEFORE ANYTHING IS ASKED (the plan's Critical Constraint 2; peer round 44 PR-MED-001): the caller's
    # own away grant, by its owner's test — the one `last-start store` asks before it writes. Where it refuses, no path
    # of this document is feasible and no plan question is put; everything else below is still read, as the inventory.
    # This is NOT `setup.offer`: that one also refuses a caller in a linked worktree, who may start a run and set up nothing
    start_why = own_grant_problem(base, "starts no run")
    doc["start"] = {"refused": start_why is not None, "reason": start_why or ""}
    probe_doc, status, detail = run_probe(base, rt, timeout)
    doc["probe"] = {"status": status, "detail": detail, "report_line": _dict(probe_doc).get("report_line")}
    try:
        probe_mod = load_file(probe_path(base), "probe_models_runtime")
    except Exception as e:
        probe_mod = None
        if status == "ok":
            doc["probe"].update(status="failed", detail="the probe script could not be loaded (%s)" % _said(e))
    probe_ok = doc["probe"]["status"] == "ok"
    doc["claude"] = claude_section(probe_doc)
    runs, others = runs_section(base, rt)
    doc["other_runs"] = dict((k, v) for k, v in others.items() if k != "owners")     # `owners` is the write step's (the rescan)
    chosen = None
    if probe_mod is not None:
        doc["plans"], chosen = plans_section(base, probe_mod, rt, runs, named)
    else:
        doc["plans"] = {"candidates": [], "chosen": None, "question": False, "reason": "the probe script could not be loaded"}
    if start_why is not None:
        doc["plans"]["question"] = False        # the plans are listed; which one is not asked of a composer that is away
    doc["plan"] = None
    if chosen is not None:
        plan = parse_plan(chosen[2], rt)
        found, refused = read_roots(chosen[2], base, rt)
        plan.update(file=chosen[0], path=chosen[1], digest=plan_digest(chosen[2]), read_roots=found, read_roots_refused=refused)
        doc["plan"] = plan
    last = read_last_start(base)
    doc["last_start"] = last
    accounts = accounts_section(probe_doc, probe_mod) if probe_ok else {
        "executor": None, "fallback": None, "second_account": False, "ask_fallback": False, "reason": "the probe did not answer", "bands": {},
        "fallback_choices": [], "fallback_choices_refused": [],
        "usage": {"executor": None, "fallback": None, "codex": None}}
    doc["accounts"] = accounts
    wt_parent = os.path.join(os.path.dirname(base), os.path.basename(base) + "-wt")
    roots = [wt_parent] + [r["root"] for r in (doc["plan"] or {}).get("read_roots", [])]
    account_dirs = [(accounts["executor"] or {}).get("profile_dir"), accounts["fallback"]]
    try:
        doc["router"] = router_section(base, rt, account_dirs, roots)
    except Exception as e:
        doc["router"] = {"state": "absent", "detail": "the router could not be read (%s)" % _said(e), "bin": None,
                         "codex_home": "ok", "status_read": None}
    router_on = doc["router"]["state"] == "on"
    if router_on:
        routed_choices(rt, accounts, roots)
    doc["peer_sign_in"] = (peer_sign_in(probe_doc, probe_mod, router_on) if probe_ok else
                           {"state": "unknown", "detail": "the probe did not answer"})
    # the paths (D7)
    claude, codex = _dict(_dict(probe_doc).get("claude")), _dict(_dict(probe_doc).get("codex"))
    # WHAT NO ANSWER CHANGES IS SAID AT THE PATHS (peer rounds 49 PR-LOW-005, 50 PR-LOW-003, 51 PR-LOW-001): every refusal
    # the write step makes of the CHECKOUT, and of a plan once one is CHOSEN, on nothing a screen asks — the two functions
    # the write step asks again, in its own words. Three rounds found one of these at a time; this is the class
    base_why = checkout_problem(base, rt, wt_parent)
    plan_why = plan_problem(base, rt, chosen[0], doc["plan"], chosen[2]) if chosen is not None else None
    fast_why = ""
    if start_why is not None:
        fast_why = start_why
    elif base_why is not None:
        fast_why = base_why
    elif not probe_ok:
        fast_why = "the probe: %s" % (doc["probe"]["detail"] or doc["probe"]["status"])
    elif claude.get("status") not in ("ok", "degraded") or not claude.get("pinned"):
        fast_why = "no `claude` binary is pinned (the probe reads claude %s)" % claude.get("status")
    elif doc["claude"]["pinned"] is None:
        # ONE READING OF THE PROGRAM (peer round 43 PR-MED-004): a fast path is feasible only on the program this document
        # CARRIES — the one a spawn is given. A pin the document cannot carry is no program to start a run with
        fast_why = ("the probe pinned a `claude` program by a path that is not absolute plain text — a relative PATH entry, "
                    "as a rule — and a spawn started in another folder could not be given it; put the program's folder on "
                    "PATH by its absolute path, or take the Custom path")
    elif codex.get("status") in (None, "absent"):
        fast_why = "the codex backend is absent"
    elif doc["peer_sign_in"]["state"] == "out":
        fast_why = doc["peer_sign_in"]["detail"]
    elif accounts["executor"] is None:
        fast_why = accounts["reason"]
    elif plan_why is not None:
        fast_why = plan_why
    elif doc["plan"] is None and not doc["plans"]["question"]:
        fast_why = doc["plans"]["reason"] or "no plan is chosen"
    paths = [{"path": p, "feasible": not fast_why, "reason": fast_why} for p in FAST_PATHS]
    # THE RUNGS ARE READ ONCE (peer round 41 PR-MED-001) — for the how-far question and for Same as last run alike: a
    # stored rung this host does not offer now is not started in one click
    gh_ok, gh_why = gh_ready(rt)
    rungs = [{"rung": r, "tokens": list(RUNG_TOKENS[r]), "offerable": r == "attended" or gh_ok,
              "reason": "" if r == "attended" or gh_ok else gh_why} for r in HOW_FAR]
    line, passes, findings = line_from_last(rt, last, line_account(accounts["executor"], router_on), accounts["fallback"], router_on)
    last_why = fast_why or ("" if passes else findings[0] if line is None else
                            "the stored start no longer passes the settings check: %s" % "; ".join(findings)[:300])
    if not last_why:
        stored_rung = next(r for r in rungs if r["rung"] == last["how_far"])
        if not stored_rung["offerable"]:
            last_why = "the stored start goes as far as `%s`, which this host does not offer now: %s" % (last["how_far"], stored_rung["reason"])
    # THE ROLES ARE READ ONCE TOO (peer round 42 PR-MED-006) — for the model-and-effort questions and for the repeat: a
    # stored effort the stored model's own list no longer holds is a KNOWN mismatch, and is not started in one click. An
    # effort that cannot be judged (the model not listed, or listing no level) does not stop the repeat
    answers, source = stored_answers(rt, last, probe_doc)
    role_options = roles_section(probe_doc, answers, source)
    if not last_why:
        on_line = [r for r, _b in PRESET_BACKENDS if r in last["roles"] and (r != "delegate" or last["path"] == "architect")]
        gone = effort_gone(role_options, on_line)
        if gone is not None:
            last_why = ("the stored %s effort `%s` is no longer among the efforts of %s — answer the model-and-effort questions "
                        "on the Standard or the Architect on path" % (gone, last["roles"][gone]["effort"], last["roles"][gone]["model"]))
    paths.append({"path": "last", "feasible": not last_why, "reason": last_why, "line": line if not last_why else None})
    # the Custom path is the wizard's, and is feasible wherever a start is: under the caller's own bound grant nothing is
    # asked on ANY path, so it reads not feasible there too, with the same reason
    paths.append({"path": "custom", "feasible": start_why is None, "reason": start_why or ""})
    doc["paths"] = paths
    # the four questions (D8)
    doc["questions"] = {
        "how_far": {"options": rungs,
                    "last": last["how_far"] if last["status"] == "ok" else None},
        "smoke": {"options": list(SMOKE), "last": last["smoke"] if last["status"] == "ok" else None},
        "roles": role_options,
    }
    doc["sign_ins"] = list(last["sign_ins"]) if last["status"] == "ok" else []
    doc["base_state"] = base_state(base, chosen[0] if chosen else None)
    doc["setup"] = setup_section(base)
    doc["census"], doc["finished_grants"] = grants_section(base, rt)
    return doc, {"chosen": chosen, "runs": runs, "other_runs": others, "router_on": router_on, "probe_doc": probe_doc}


# --- write: the step that creates the run (D12; Run isolation's sub-step 2b) -----------------------------------

class Stopped(Exception):
    """The write step stopped AFTER the journal was written: the step it was
    at, and why. The run is left as it stands, for the Resume contract and the
    close tooling."""
    def __init__(self, step, why):
        Exception.__init__(self, why)
        self.step, self.why = step, " ".join(str(why).split())[:600]


def git_do(base, parent_fd, *args):
    """(exit code, what git said) of the ONE git command of this script that
    changes a repository — the run branch and its worktree, made together.
    (None, why) when git could not be run. IT IS RUN FROM AN OPEN FOLDER
    (peer round 51 PR-MED-001): git's working directory is set from
    `parent_fd`, in the child and before git starts, and the repository is
    named by `--git-dir` — so a destination given as a bare name is made
    beneath the folder that is HELD, whatever that folder's path leads to by
    then, and nothing of the repository is checked out through a link."""
    env = dict((k, v) for k, v in os.environ.items() if k not in GIT_PLACE_NAMES)
    try:
        p = subprocess.run(["git", "--git-dir=%s" % os.path.join(base, ".git")] + list(args), stdin=subprocess.DEVNULL,
                           stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, timeout=300, env=env,
                           preexec_fn=lambda: os.fchdir(parent_fd))
    except (OSError, subprocess.SubprocessError) as e:
        return None, _said(e)
    return p.returncode, " ".join(p.stderr.decode("utf-8", "replace").split())[:300]


def open_wt_parent(wt_parent):
    """THE FOLDER THE RUN'S WORKTREE IS MADE IN, HELD BEFORE GIT IS ASKED
    (peer round 51 PR-MED-001) — (an open descriptor, None), or (None, why).
    The sibling folder is made where it is not there — as git would make it
    — and opened with no link followed at its own name; the base checkout's
    path is physical, so nothing above it is a link. Git then makes the
    worktree from THIS descriptor (`git_do`), so a link put at the folder's
    name after the start's first look at it has nothing checked out where it
    leads: the step stops here, with the journal written and no git change."""
    try:
        with contextlib.suppress(FileExistsError):
            os.mkdir(wt_parent, 0o777)
        return os.open(wt_parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | getattr(os, "O_CLOEXEC", 0)), None
    except OSError as e:
        return None, "the worktrees' folder %s is a link or cannot be opened (%s)" % (wt_parent, errno.errorcode.get(e.errno, "an error"))


def helper_call(*args):
    """(exit code, stdout text, stderr text) of the records helper beside
    this script, run AS A PROGRAM with the composer's own command line — the
    settings check, the two attestation records and their read-back, and the
    departure file's lint are the helper's, and no rule of them is copied
    here. (None, "", why) when it could not be run."""
    try:
        p = subprocess.run([sys.executable, str(_own_dir() / HELPER_NAME)] + list(args), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, timeout=120)
    except (OSError, subprocess.SubprocessError) as e:
        return None, "", _said(e)
    return p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace")


def write_capable():
    """Whether this host can make a new file of an open folder that is whole
    or not there: `dir_fd_capable`, and a hard link between two names of one
    open folder."""
    return dir_fd_capable() and os.link in os.supports_dir_fd


def create_in(dir_fd, name, text):
    """A NEW file of an open folder, whole or not at all: the bytes go into a
    temporary name of that folder, are flushed to the disk, and are then
    given the final name by a hard link — which fails where the name is
    taken, so nothing is ever written over. Raises OSError."""
    tmp = ".start.%s.tmp" % binascii.hexlify(os.urandom(8)).decode("ascii")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644, dir_fd=dir_fd)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(text.encode("utf-8"))
            fh.flush()
            os.fsync(fh.fileno())
        os.link(tmp, name, src_dir_fd=dir_fd, dst_dir_fd=dir_fd)
    finally:
        with contextlib.suppress(OSError):
            os.unlink(tmp, dir_fd=dir_fd)


def roots_problem(rt, base, wt_parent):
    """WHY THE RUN'S TWO ROOTS COULD NOT BE CARRIED (peer round 47
    PR-MED-002) — None, or ONE text that names the path. The base checkout
    and the worktree's folder are roots of every spawn's manifest: the
    builder joins them with `;`, the wrapper splits on it, and the helper's
    escape check takes each as a `--root`. So each is held to THAT reader's
    rule, asked of the helper by its name and never written a second time
    here — `check_value_safety` in its path form: no `;`, no `|`, no control
    character, no white space but the ASCII blank, no double quote. An
    ordinary blank in the checkout's path passes."""
    for what, value in (("the checkout's path", base), ("the worktree's folder", wt_parent)):
        why = rt.reason_of(rt.check_value_safety, "root", value, True)
        if why is not None:
            return ("%s %s cannot be a root of a spawn's manifest: %s — rename the folder, or use the Custom path (/execute-loop custom)"
                    % (what, _plain_or(value, "(a path that cannot be printed)"), " ".join(str(why).split())[:160]))
    return None


def plan_name_problem(rt, plan):
    """WHY A PLAN'S NAME STARTS NO FAST PATH — None, or the reason. ONE
    asking, for the paths `read` offers and for `write` (peer round 50
    PR-LOW-003): what is known of a chosen plan's name before the questions
    is said before them. `plan` is the plan as `read` names it, and the test
    is of its WHOLE PATH within the repository — every folder's name on it,
    and the file's. That path under the worktree is a recorded value bound
    for commands — no quote, backslash, `$`, backtick or control character —
    and it is the PEER's allow path: the helper's own rule, asked by its
    name (peer round 47 PR-MED-002)."""
    rel = plan_rel_of(plan)
    root = rel.rsplit("/", 1)[0] == PLAN_FOLDER      # the root folder's plan: only its file's name can be at fault
    if RUN_UNSAFE_RE.search(rel) or not _clean(rel):
        return ("the plan's %s holds a quote, a backslash, a `$`, a backtick or a control character, which no recorded value "
                "bound for a command may — rename %s, or use the Custom path (/execute-loop custom)"
                % (("file name", "the file") if root else ("path", "the file or the folder that holds it")))
    if not rt.allow_path_ok(rel):
        return ("the plan's path %s cannot be carried to a peer round: the records helper admits an allow path only in letters, "
                "digits and `._/@+-` (a blank, a comma, a `;` or a bracket in %s is refused there, after the build) "
                "— rename %s, or use the Custom path (/execute-loop custom)"
                % (("%s/%s" % (PLAN_FOLDER, _plain_or(rel.rsplit("/", 1)[1], "(a name that cannot be printed)")), "the file's name", "the file") if root
                   else (_plain_or(rel, "(a path that cannot be printed)"), "a name on that path", "the file or the folder that holds it")))
    return None


SETTINGS_PROBE = "probe=1"      # a line of the settings grammar's own shape, written nowhere: asks only whether a plan has the section a line reads back from


def base_branch(base, rt):
    """THE BASE CHECKOUT'S BRANCH AND COMMIT, as a run records them —
    (branch, commit, None), or (None, None, why no run starts from here).
    THE BRANCH IS READ BY ITS FULL NAME (peer round 47 PR-LOW-002): git's
    shortened spelling keeps `heads/` in front where a tag has the branch's
    name, and the close's readers put `refs/heads/` in front of what the
    journal records — so what is recorded is the full ref less exactly that,
    and a branch whose own name has a slash, or begins `heads/`, stays as it
    is. It must be one the close can use (`branch_problem`)."""
    code_b, ref = git(base, "symbolic-ref", "--quiet", "HEAD")
    ref = ref.strip()
    branch = ref[len("refs/heads/"):] if code_b == 0 and ref.startswith("refs/heads/") else ""
    if code_b != 0 or not branch or RUN_UNSAFE_RE.search(branch) or not _clean(branch):
        return None, None, ("the base checkout is on no branch a run can record (a detached HEAD, or a name with a quote in it) — a run "
                            "starts from a branch")
    code_k, short = git(base, "symbolic-ref", "--quiet", "--short", "HEAD")
    why = branch_problem(rt, branch, short.strip() if code_k == 0 else None)
    if why is not None:
        return None, None, why
    code_h, head = git(base, "rev-parse", "--verify", "--quiet", "HEAD^{commit}")
    head = head.strip()
    if code_h != 0 or not re.match(r"\A[0-9a-f]{40,64}\Z", head):
        return None, None, "the base checkout has no commit to start a run from"
    return branch, head, None


def checkout_problem(base, rt, wt_parent):
    """WHY NO FAST PATH STARTS FROM THIS CHECKOUT, whatever the plan and
    whatever is answered — None, or the first reason. ONE asking, for the
    paths `read` offers and for `write` (peer round 51 PR-LOW-001): a
    refusal no answer on either screen can change is said before the
    questions, in the words the write step would use after them. In order:
    the host can make a file of an open folder without following a link;
    the checkout's path can stand in a recorded value and is a root a
    spawn's manifest can carry, with the worktrees' folder beside it
    (`roots_problem`); git ignores the loops folder; the folder the
    worktrees are made in is no link and can be made; and the checkout is
    on a branch a run can record and the close can use, at a commit
    (`base_branch`). Read-only: nothing is made or changed."""
    if not write_capable():
        return "this host cannot make a file of an open folder without following a link — use the Custom path (/execute-loop custom)"
    if RUN_UNSAFE_RE.search(base):
        return ("the checkout's path holds a quote, a backslash, a `$`, a backtick or a control character, which no recorded "
                "value bound for a command may — use the Custom path (/execute-loop custom)")
    why = roots_problem(rt, base, wt_parent)
    if why is not None:
        return why
    code, _ = git(base, "check-ignore", "-q", "--", ".cursor/loops/x-active")
    if code != 0:
        return ("git does not ignore .cursor/loops/ (or could not say) — a run's records would show as changes of the base checkout; "
                "add `.cursor/loops/` to an ignore file first")
    # THE WORKTREES' FOLDER IS THE SIBLING FOLDER ITSELF (peer round 50 PR-MED-003). Git makes the run's worktree beneath it,
    # and the journal records the path as it is spelled: a link standing there is a location no record of the run says. The
    # base checkout's own path is physical (`base_problem`), so nothing above the folder can be a link
    if os.path.islink(wt_parent):
        return ("the worktree's folder %s is a symbolic link — git would make the run's worktree wherever it leads, at a path the "
                "run's records do not say; a fast path makes it in that sibling folder itself, and another location is the Custom "
                "path's question" % wt_parent)
    probe = wt_parent
    while not os.path.lexists(probe):
        probe = os.path.dirname(probe)
    if not os.path.isdir(probe) or not os.access(probe, os.W_OK | os.X_OK):
        return ("the worktree's folder %s cannot be made (%s is not a folder this user can write) — another location is the "
                "Custom path's question" % (wt_parent, probe))
    return base_branch(base, rt)[2]


def plan_problem(base, rt, plan, parsed, text):
    """WHY NO FAST PATH BUILDS THIS PLAN, whatever is answered — None, or
    the first reason. The second half of the one asking (`checkout_problem`
    is the first; peer round 51 PR-LOW-001), for a plan that is chosen —
    `plan`, as `read` names it: its path within the repository can be
    recorded and carried (`plan_name_problem`); its phases
    are read by the fixed heading rule; a phase is left to build; its
    release groups make a `groups=` key the close tooling reads, by the
    close helper's own rule; it has the section a settings line is written
    under and read back from; and no symbolic link stands on its path, in
    the base checkout or the committed tree, where every folder of that
    path is a folder (`plan_link_problem`)."""
    why = plan_name_problem(rt, plan)
    if why is not None:
        return why
    if not parsed["readable"]:
        return "the plan's phases cannot be read by the fixed heading rule: %s" % parsed["why"]
    spans = journal_phases(parsed)
    if spans is None:
        return "every phase of %s is done — there is nothing for a run to build" % plan
    if spans[1] is not None:
        listed = reason_none(rt._rc_groups, {"groups": spans[1]})
        if listed is None or listed[-1][0] != spans[3]:
            return "the plan's release groups do not make a `groups=` key the close tooling reads (%s) — use the Custom path" % spans[1][:120]
    if set_config_line(rt, text, SETTINGS_PROBE) is None:
        return ("%s has no `## %s` section the settings line can be written under and read back from — use the Custom path"
                % (plan, rt.LOOP_CONFIG_SECTION))
    return plan_link_problem(base, plan)


def confirmed_roots(parsed, roots):
    """THE READ ROOTS THE OPERATOR CONFIRMED, each matched to one this
    reading OFFERS (peer round 47 PR-MED-001) — (the reading's own spelling
    of each, None), or (None, why). A `--read-root` is recorded as confirmed
    on the second screen, and that screen shows only what `read` offers:
    the top folder of a git checkout the plan names, outside this
    repository, not the home folder, not one of its dot-folders, not a
    system folder. So each is matched by its real path to a root of
    `plan.read_roots` — the write step's own fresh reading — and anything
    else starts no run: a folder that is no checkout, a subfolder of one, a
    checkout the plan does not name, one that stopped being a checkout since
    the screen. A root the builder cannot carry (`plan.read_roots_refused`)
    is refused with that list's reason. A root found AFTER the start is not
    this flag's: Preflight step 2 confirms it and the spawns carry it."""
    offered = dict((os.path.realpath(r["root"]), r["root"]) for r in parsed.get("read_roots", []))
    refused = dict((os.path.realpath(r["root"]), r["reason"]) for r in parsed.get("read_roots_refused", []))
    out = []
    for given in roots:
        real = os.path.realpath(given)
        if real in refused:
            return None, "--read-root %s cannot be given to a spawn: %s" % (given, refused[real])
        if real not in offered:
            return None, ("--read-root %s is not a checkout this reading offers — the plan names %s; a read root is the top folder of a "
                          "git checkout the plan names, and one found after the start is confirmed and carried by Preflight step 2's "
                          "own rule" % (given, ", ".join(sorted(offered.values())) or "none"))
        if offered[real] not in out:
            out.append(offered[real])
    return out, None


def plan_link_problem(base, plan):
    """WHY THE PLAN'S PLACE IS NOT ONE A RUN IS GIVEN (peer round 47
    PR-HIGH-001) — None, or the reason, before anything is created. The
    worktree is checked out from the COMMITTED tree, and the write step then
    writes the plan and its settings line there: a symbolic link in that
    tree on the plan's path would be checked out as a link, and a write
    through it lands wherever it points — outside the worktree, where the
    link says so. THE WHOLE PATH IS TESTED (Decision 13): every folder from
    the checkout's top down to the plan's own plans folder, and the plan's
    file — for a root plan `.cursor`, `.cursor/plans` and the file, as
    before. So a link at any of them, in the base checkout as it stands or
    in the committed tree (one `git ls-tree` query of HEAD), starts no run:
    that layout is the Custom path's. A link at none of them — one the
    committed tree holds BESIDE the path, in a folder of it — is not on the
    path, and is not read: git's answer to that query lists it, and only
    the rows of the path's own names are looked at. AND IN THE COMMITTED TREE EACH FOLDER
    OF THE PATH IS A FOLDER, where the tree holds it at all: a path that is
    an ordinary file there and a folder in the base checkout would be
    checked out as the file, and the plan's folder could not be made
    beneath it. A folder the committed tree does not hold is made in the
    worktree (`open_plans`). The writes themselves follow no link either
    (`open_plans`, `put_in`) — this refusal is so that no run is left to
    recover. `plan` is the plan as `read` names it; its path has passed the
    allow-path rule (`plan_name_problem`), so git prints each entry's path
    as it is spelled."""
    parts = plan_rel_of(plan).split("/")
    rels = tuple("/".join(parts[:n]) for n in range(1, len(parts) + 1))
    for rel in rels:
        try:
            linked = stat.S_ISLNK(os.lstat(os.path.join(base, *rel.split("/"))).st_mode)
        except OSError as e:
            return "%s could not be looked at in the base checkout (%s)" % (rel, errno.errorcode.get(e.errno, "an error"))
        if linked:
            return ("%s is a symbolic link in the base checkout — a run's plan is written in its own worktree and never through a "
                    "link; use the Custom path (/execute-loop custom), or make it an ordinary %s and commit that"
                    % (rel, "file" if rel == rels[-1] else "folder"))
    code, out = git(base, "ls-tree", "HEAD", "--", *rels)
    if code != 0:
        return "git could not list the committed tree's entries on the plan's path, so whether one is a link is not known"
    # GIT LISTS MORE THAN THE PATH'S OWN NAMES (peer round 24 PR-MED-018): asked for a folder and for a path beneath it, it
    # prints every entry that stands directly in that folder — so only a row whose path IS one of the path's own names is
    # read. A link beside the plan's path — in the app's folder, in its plans folder — is no link on it
    for row in (r for r in out.split("\n") if r.split("\t", 1)[-1] in rels):
        if row.startswith("120000 "):
            return ("the committed tree holds a symbolic link on the plan's path (%s) — the worktree would be checked out with it, and "
                    "a run's plan is never written through a link; commit an ordinary file or folder in its place, or use the "
                    "Custom path (/execute-loop custom)" % _plain_or(row.split("\t", 1)[-1].strip(), "a path that cannot be printed"))
        if row and not row.startswith("040000 ") and row.split("\t", 1)[-1] in rels[:-1]:
            return ("the committed tree holds %s as no folder — a file, or another repository's entry — where the plan's path has a "
                    "folder: the worktree would be checked out with it, and the plan's folder could not be made beneath it; commit the "
                    "folder in its place, or use the Custom path (/execute-loop custom)" % row.split("\t", 1)[-1])
    return None


def hold_worktree(base, parent_fd, wt_parent, iso, head, branch_name):
    """THE RUN'S WORKTREE, HELD FROM ITS CHECK ON (peer round 49 PR-MED-001;
    round 50 PR-MED-002, PR-MED-003) — (an open descriptor on the worktree's
    own folder, None), or (None, why). The folder is opened ONCE, beneath
    the worktrees' folder as it is HELD (`open_wt_parent` — the descriptor
    git made the worktree from), with no link followed at the run's own
    name. Git is then asked OF THE FOLDER HELD (`git_at`), never
    of its path: its commit is the run's; its branch is the run's own,
    `loop/<run id>` — which no other checkout is on; the repository it
    belongs to is the base checkout's.
    A folder that merely stands at the path at the same commit — another
    checkout, put there by another writer — fails one of them. The path is
    then looked at again and must still name the folder that is held — a
    folder and no link, the same device and inode. So the folder the plan
    is written in is the worktree git made for THIS run, and nothing is
    written through a link or into another checkout."""
    worktree = os.path.join(wt_parent, iso)
    try:
        fd = os.open(iso, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | getattr(os, "O_CLOEXEC", 0), dir_fd=parent_fd)
    except OSError as e:
        return None, "its folder is a link or cannot be opened (%s)" % errno.errorcode.get(e.errno, "an error")
    why = None
    try:
        held = os.fstat(fd)
        code, back = git_at(fd, "rev-parse", "HEAD")
        code_r, ref = git_at(fd, "symbolic-ref", "--quiet", "HEAD")
        code_c, common = git_at(fd, "rev-parse", "--path-format=absolute", "--git-common-dir")
        now = os.lstat(worktree)
        if code != 0 or back.strip() != head:
            why = "it reads back otherwise"
        elif code_r != 0 or ref.strip() != "refs/heads/%s" % branch_name:
            why = "the folder at its path is not on the run's branch — it is not the worktree git made for this run, and nothing is written in it"
        elif code_c != 0 or not common.strip() or not _same(common.strip(), os.path.join(base, ".git")):
            why = "the folder at its path belongs to another repository — it is not the worktree git made for this run, and nothing is written in it"
        elif not stat.S_ISDIR(now.st_mode) or (now.st_dev, now.st_ino) != (held.st_dev, held.st_ino):
            why = "its path no longer names the folder that was opened and checked — nothing is written through it"
    except OSError as e:
        why = "its folder could not be looked at again (%s)" % errno.errorcode.get(e.errno, "an error")
    if why is not None:
        with contextlib.suppress(OSError):
            os.close(fd)
        return None, why
    return fd, None


def open_plans(root_fd, folder=PLAN_FOLDER, create=False):
    """An open descriptor on a checkout's plans folder — `folder`, its path
    within the checkout: the root `.cursor/plans`, or the plan's own
    (`apps/a/.cursor/plans`) — reached from the HELD descriptor of the
    checkout's own folder (`hold_worktree`, for the run's worktree) ONE NAME
    AT A TIME with no link followed, at EVERY folder of that path —
    `open_loops`' shape. With `create`, each folder the committed tree does
    not hold is made (a first plan git does not track yet, in a folder git
    does not track yet). Raises OSError: a link or a
    file where a folder belongs, or a folder that is not there. Every read
    and write of the plan is then named relative to this descriptor, so
    every one of them belongs to this run's worktree whatever the tree it
    was checked out from holds, and whatever its path names by then."""
    nofollow = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | getattr(os, "O_CLOEXEC", 0)
    held = [os.dup(root_fd)]
    try:
        for name in folder.split("/"):
            try:
                nxt = os.open(name, nofollow, dir_fd=held[-1])
            except FileNotFoundError:
                if not create:
                    raise
                os.mkdir(name, 0o777, dir_fd=held[-1])
                nxt = os.open(name, nofollow, dir_fd=held[-1])
            held.append(nxt)
        return held.pop()
    finally:
        for h in held:
            with contextlib.suppress(OSError):
                os.close(h)


def read_bits_in(dir_fd, name, cap=PLAN_CAP):
    """A regular file of an open folder, read WITHOUT FOLLOWING A LINK: (its
    bytes, its access bits) — both of the ONE open file, so the bits are
    those of the file the bytes came from. Raises OSError — a link at the
    name, a name that is no regular file, a file that is not there."""
    fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=dir_fd)
    with os.fdopen(fd, "rb") as fh:
        st = os.fstat(fh.fileno())
        if not stat.S_ISREG(st.st_mode):
            raise OSError(errno.EINVAL, "not a regular file")
        return fh.read(cap + 1), stat.S_IMODE(st.st_mode) & 0o777


def read_in(dir_fd, name, cap=PLAN_CAP):
    """The bytes alone (`read_bits_in`)."""
    return read_bits_in(dir_fd, name, cap)[0]


def plan_snapshot(base, plan, text):
    """THE PLAN'S BYTES FOR THE COPY, ONE SNAPSHOT (peer round 50 PR-MED-004)
    — (bytes, access bits, None), or (None, None, why). The plan — `plan`,
    as `read` names it — is read in ITS OWN plans folder of the base
    checkout, reached from the checkout one name at a time with no link
    followed at any folder of its path (`open_plans`), as a regular file and
    with the bits of the
    one open file (`read_bits_in`) — never by its path again, which another
    writer could have pointed elsewhere since it was looked at. And the
    bytes must be the text this start's reading parsed (`text`): what was
    validated — the phases, the settings section, the tasks — is what is
    copied, so a plan that changed since the reading, by a link or by an
    edit, starts no run."""
    folder, plan_file = plan_rel_of(plan).rsplit("/", 1)      # the plan's folder, and its file's own name in it
    try:
        root_fd = os.open(base, os.O_RDONLY | os.O_DIRECTORY | getattr(os, "O_CLOEXEC", 0))
        try:
            plans_fd = open_plans(root_fd, folder)
        finally:
            os.close(root_fd)
        try:
            data, bits = read_bits_in(plans_fd, plan_file)
        finally:
            os.close(plans_fd)
    except OSError as e:
        return None, None, ("%s could not be read in the base checkout's plans folder as an ordinary file, with no link followed (%s)"
                            % (plan, errno.errorcode.get(e.errno, "an error")))
    if len(data) > PLAN_CAP or text_of(data) != text:
        return None, None, ("%s is not the text this start read a moment ago — it changed while the start was being made; nothing was "
                            "created: run the command again" % plan)
    return data, bits, None


def put_in(dir_fd, name, data, bits=None):
    """A file of an open folder REPLACED WHOLE: the bytes go into a new file
    of that folder, are flushed to the disk, and are renamed over the name.
    The ENTRY is replaced, whatever it was — a link at the name is not
    followed, and what it pointed to is not touched. Raises OSError.
    `bits` are the access bits the file is to have (peer round 49
    PR-MED-002): the new file is made for its owner alone and given them
    BEFORE it takes the name — a plan is replaced with the bits of the file
    it is copied from or written over, so one kept private stays private and
    one git holds as executable stays so. The owner's own read and write
    are always among them: a run's plan is edited by the run, and they open
    it to nobody else. With none, the file is made as this script's other
    new files are — the journal's own contract."""
    tmp = ".start.%s.tmp" % binascii.hexlify(os.urandom(8)).decode("ascii")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644 if bits is None else 0o600, dir_fd=dir_fd)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            if bits is not None:
                os.fchmod(fh.fileno(), (bits & 0o777) | 0o600)
            os.fsync(fh.fileno())
        os.replace(tmp, name, src_dir_fd=dir_fd, dst_dir_fd=dir_fd)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(tmp, dir_fd=dir_fd)
        raise


def attested(rt, lines, iso, plan, key):
    """(state, record) of one attestation key in a policy log's lines — the
    helper's own identity-bound read (`read_authority`, the function its
    `attest-check` prints), asked in this process of lines the caller read
    itself. A read that cannot be made is `unread`."""
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return rt.read_authority(lines, iso, plan, key)
    except (Exception, SystemExit) as e:
        return "unread", {"reason": _said(e)}


def journal_q(value):
    """A STRING value as the journal's lossless rule writes it: in double
    quotes, with a backslash, a double quote and a line end escaped."""
    return '"%s"' % value.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")


def mint_iso(plan_file):
    """A new run id, in the shape Run isolation recommends: the plan's own
    name (without `plan-` and `.md`), the wall clock, and eight random hex
    digits — filename-safe, and distinct from every phase key. The id names
    the run's BRANCH too (`loop/<run id>`), and git takes no ref with two
    periods side by side: a run of periods in the plan's name is written as
    one (peer round 48 PR-LOW-001), so every plan name the allow path admits
    gives a branch git takes. The plan's own file name is not changed."""
    slug = re.sub(r"[^A-Za-z0-9._-]+", "-", plan_file[:-3] if plan_file.endswith(".md") else plan_file)
    slug = re.sub(r"\.{2,}", ".", slug)
    slug = (slug[5:] if slug.startswith("plan-") else slug).strip("-._")[:60].strip("-._") or "run"
    return "%s-%s-%s" % (slug, time.strftime("%Y%m%d-%H%M%S"), binascii.hexlify(os.urandom(4)).decode("ascii"))


def branch_problem(rt, branch, short):
    """WHY THE CLOSE COULD NOT USE THE BASE'S BRANCH (peer round 48
    PR-MED-001) — None, or the reason, before anything is created. The
    journal's `base_branch=` is read twice by the close, and a name must pass
    both or a group close parks after its merge:
      * its fetch and fast-forward leg admit a base branch only by the
        helper's own pattern (`_RC_LOSSLESS_BRANCH_RE`, asked by its name:
        printable ASCII, no blank) — git allows more;
      * its branch guard asks git for the SHORT name of the checkout's ref
        and compares it, as text, with the name recorded. Where a tag — or
        any other ref — has the branch's name, git's short name is not the
        branch's own (`heads/main` for `main`), and no spelling this script
        could record satisfies both the guard and the fetch.
    `short` is what `git symbolic-ref --quiet --short HEAD` printed, the
    guard's own question; None where it did not answer."""
    if not rt._RC_LOSSLESS_BRANCH_RE.match(branch):
        return ("the base checkout's branch %s holds a character outside printable ASCII, and the close's fetch and fast-forward "
                "take a base branch only in printable ASCII — a group close would park after its merge; rename the branch, then "
                "start again" % _plain_or(branch, "(a name that cannot be printed)"))
    if short != branch:
        return ("git's short name for the base checkout's branch %s is %s — a tag or another ref has the branch's name, and the "
                "close's branch guard compares that short name with the one the journal records: a group close would park after "
                "its merge; delete or rename the other ref, then start again"
                % (branch, _plain_or(short or "", "not given")))
    return None


def journal_phases(plan):
    """(the journal's `phases=` value, its `groups=` value or None, the
    first stage, the last stage) for a plan read by the fixed heading rule —
    or None when every phase is done. Run isolation's rules, Release groups:
    the range runs from the plan's first phase NOT DONE to its LAST phase; a
    stage is a phase's position in the plan; each heading is written without
    a `stage-<N>`-shaped word of its own and with its group's tag in square
    brackets; `groups=` is written on a tagged plan only — each group's last
    stage with its name, in plan order, a group that ends before the range
    left out."""
    phases, groups = plan["phases"], plan["groups"]
    first = next((p["stage"] for p in phases if not p["done"]), None)
    if first is None:
        return None
    last, tagged = phases[-1]["stage"], any(p["tag"] for p in phases)

    def shown(p):
        text = p["heading"]
        if p["tag"] is not None:
            m = SUFFIX_RE.search(text)
            text = text[:m.start()] if m else text
        text = "".join(ch if ord(ch) >= 0x20 and ord(ch) != 0x7f else " " for ch in text)      # one line of plain text, whatever the heading held
        text = " ".join(text.replace('"', "'").replace("\\", "/").replace(";", ",").split())
        name = groups[p["group"] - 1]["name"]
        return "stage-%d=%s%s" % (p["stage"], STAGE_WORD_RE.sub("stage ", text), " [%s]" % name if tagged and name != "untagged" else "")

    value = "stage-%d..stage-%d (%s)" % (first, last, "; ".join(shown(p) for p in phases if p["stage"] >= first))
    listed = ",".join("stage-%d:%s" % (g["stages"][-1], g["name"]) for g in groups if g["stages"][-1] >= first) if tagged else None
    return value, listed, first, last


def dirt_refusal(state, leave):
    """THE SOURCE-STATE GATE (Run isolation, creation order (3)), on the
    second screen's answer: None, or why no run is created. The plan's own
    file, untracked or changed, is expected and copied. Anything else the
    base checkout holds uncommitted is left where it is ONLY on the
    operator's answer (`--base-changes leave`: the run starts from the last
    commit) — a copy or a snapshot of other files is the Custom path's."""
    if state.get("status") != "ok":
        return "the base checkout's uncommitted state could not be read (%s), so the source-state gate cannot pass" % state.get("detail", "unread")
    other = state["tracked"] + state["untracked"]
    if other and not leave:
        return ("the base checkout holds %d uncommitted path%s beyond the plan's own file (%s%s) — the second screen's question: "
                "start from the last commit and leave them where they are (--base-changes leave), or stop; a copy of them into "
                "the run is the Custom path's" % (len(other) + state["more"], "" if len(other) + state["more"] == 1 else "s",
                                                  ", ".join(_plain_or(p, "a path that cannot be printed") for p in other[:3]),
                                                  ", …" if len(other) + state["more"] > 3 else ""))
    return None


def beside_refusal(other, own_iso, plan, beside):
    """THE CLAIM'S RESCAN (Run isolation, the ownership marker): None, or why
    this start does not go on beside the runs that claim the checkout. A run
    that builds the same plan refuses — `plan`, as `read` names it, by
    `reserves` on what each run's records say (`other["owners"]`): the plan
    at that path, or, for a run whose records do not place its plan, any
    plan of that file name; a loops folder that cannot be listed
    refuses; a `branch`, `none` or unreadable-mode run — one that edits the
    base checkout itself — refuses unless the operator was asked and its id
    was passed with --beside. Worktree runs are gone beside, and printed."""
    if other.get("problem"):
        return "whether another run claims this checkout is not known: %s" % other["problem"]
    rest = [r for r in other["runs"] if r["iso"] != own_iso]
    rel, owners = plan_rel_of(plan), other["owners"]      # `runs_section` gives every run it lists an entry
    same = [r["iso"] for r in rest if reserves(*owners[r["iso"]], rel)]
    if same:
        return "run %s already builds %s — that run is resumed, not started again" % (", ".join(_plain_or(i) for i in same), plan)
    odd = [r for r in rest if r["mode"] != "worktree" and r["iso"] not in beside]
    if odd:
        what = ("edits this checkout itself" if odd[0]["mode"] in ("branch", "none") else
                "has a marker that does not say it is a worktree run, so it may edit this checkout itself")
        return ("run %s (%s) %s — that is asked before anything is created: put it to the operator on the second screen and pass "
                "--beside %s on their yes" % (_plain_or(odd[0]["iso"]), odd[0]["mode"], what, _plain_or(odd[0]["iso"], "<its id>")))
    return None


def census_bound(base, rt):
    """[(iso, scope, plan, log_root)] of every run the records helper's own
    `away census` reads `bound`, or None when the census cannot be read."""
    try:
        code, text, _err = captured(rt.cmd_away_census, {"--base": base})
    except Exception:
        return None
    lines = [l for l in text.split("\n") if l]
    if code != 0 or not lines or not lines[-1].startswith("census: logs="):
        return None
    out = []
    for line in lines[:-1]:
        if line.startswith("census: iso="):
            kv = rt.parse_kv(line[len("census: "):])[0]
            if kv.get("state") == "bound":
                out.append((kv.get("iso", ""), kv.get("scope", ""), kv.get("plan", ""), kv.get("log_root", "")))
    return out


def claimants_line(runs, own_iso):
    """The departure file's `Confirmed claimants:` line, by its identity
    contract (the departure companion, item 8): every OTHER live marker of
    the checkout, each as the plan key of its journal's `plan=` — or
    `unknown:<iso-id>` where the journal names none, or a key the line
    cannot carry (a comma, a double quote, white space, a leading
    `unknown:`). Never left out, never `none` while one stands."""
    names = []
    for run in runs:
        if run.get("marker") != "live" or run["iso"] == own_iso:
            continue
        key = plan_key(run.get("plan")) if run.get("journal") not in ("none", "unreadable") else None
        fits = key is not None and not re.search(r'[,"\s]', key) and not key.startswith("unknown:")
        names.append(key if fits else "unknown:%s" % run["iso"])
    return "Confirmed claimants: %s" % (", ".join(names) if names else "none")


def rotate_logs(dir_fd, first, last, stamp):
    """Preflight step 9 inside the run's own log root: every regular file
    named `stage-<N>-….log`, N a stage of this run, is renamed with a time
    suffix, so the run's logs hold only its own lines. Returns the names it
    renamed. A new log root holds none."""
    done = []
    for name in sorted(os.listdir(dir_fd)):
        m = re.match(r"\Astage-([0-9]+)-.+\.log\Z", name)
        if m is None or not first <= int(m.group(1)) <= last:
            continue
        if not stat.S_ISREG(os.stat(name, dir_fd=dir_fd, follow_symlinks=False).st_mode):
            continue
        target, n = "%s.%s" % (name, stamp), 1
        while True:
            try:
                os.stat(target, dir_fd=dir_fd, follow_symlinks=False)
            except FileNotFoundError:
                break
            n += 1
            target = "%s.%s-%d" % (name, stamp, n)
        os.rename(name, target, src_dir_fd=dir_fd, dst_dir_fd=dir_fd)
        done.append(target)
    return done


def set_config_line(rt, text, line):
    """A plan's text with its ONE settings line — the helper's bullet, under
    the level-2 section the helper reads it from (both names are the
    helper's own). An existing line is overwritten and any further one
    removed (replace, never stack); with none, the line goes directly under
    the section's own line. None when the plan has no such section outside
    fenced blocks, or when the result does not READ BACK through the
    helper's own discovery (`loop_config_candidates`) as exactly one line
    that says what was written."""
    section_name, bullet = rt.LOOP_CONFIG_SECTION, rt.LOOP_CONFIG_BULLET
    lines, section, in_fence, head = text.split("\n"), None, False, None
    for n, raw in enumerate(lines):
        row = raw.rstrip()
        if row.lstrip().startswith(FENCE):
            in_fence = not in_fence
        elif not in_fence and row.startswith("## ") and not row.startswith("###"):
            section = row[3:].strip()
            if section == section_name and head is None:
                head = n
    if head is None:
        return None
    found = [n - 1 for n, _text in rt.loop_config_candidates(text)]
    if found:
        lines[found[0]] = bullet + line
        for n in reversed(found[1:]):
            del lines[n]
    else:
        lines.insert(head + 1, bullet + line)
    new = "\n".join(lines)
    back = rt.loop_config_candidates(new)
    return new if len(back) == 1 and back[0][1] == line else None


def agent_tasks(plan, answers):
    """The open operator tasks answered `agent`, in the plan's order, each
    as the plan reading gives it (v52.0, plan-loop-decide-in-place T2.2).
    `answers` is [(ref, word)] as `write` took them — the composer's, passed
    with `--operator-task`. Nothing of a task's words is read: which task's
    act may be the agent's, a staging task among them, is the composer's
    test before it passes the answer."""
    words = dict(answers)
    return [t for t in plan["operator_tasks"] if words.get(t["ref"]) == "agent"]


def records_declaration(rt, plan_rel):
    """THE PLAN'S OWN FOLDER AS A RECORDS PATH (Decision 12) — (the draft's
    `Records paths:` line, what the start says where the declaration does
    not do its work), each "" where there is none. The built-in records set
    holds the ROOT plans folder alone, so a plan in another plans folder
    would send a merge whose only both-sides change is the plan's own file
    down the full fix cycle; a declared prefix — the plan's folder, which
    also holds its `completed/` — makes that change a records change.
    A root plan gets no line. THE HELPER'S RULES ARE ASKED, BY NAME, AND
    NONE IS WRITTEN HERE: `parse_records_paths` is its own test of a
    declaration — one refused entry refuses a departure file's whole
    records read, so a prefix it refuses (a character outside the records
    alphabet in a folder's name, which the allow path admits: `@`, `+`; a
    protected location) is NOT written, and the start says so; and
    `records_path_class` is its test of a changed file's whole path, asked
    of the plan's own with the prefix declared — where the plan's file
    would still not class as a records file (such a character in the file's
    own name) the line is written, for the folder's other files, and the
    start says a plan-only change takes the full fix cycle. A rule that
    cannot be asked is a refusal."""
    folder, _leaf = plan_rel.rsplit("/", 1)
    if folder == PLAN_FOLDER:
        return "", ""
    prefix = folder + "/"
    try:
        declared, why = rt.parse_records_paths(prefix)
        classed = why is None and rt.records_path_class(plan_rel, "records", declared)
    except Exception as e:
        declared, why, classed = None, "the records helper's rule could not be asked (%s)" % _said(e), False
    if why is not None:
        return "", ("the draft carries NO `Records paths:` line for the plan's folder %s — the records helper's own rule refuses that "
                    "prefix (%s), and one refused entry would refuse the whole records read: at a merge, a change to the plan's own "
                    "file alone takes the full fix cycle, not the records route" % (prefix, " ".join(str(why).split())[:300]))
    line = "%s %s" % (rt.AWAY_RECORDS_PATHS_LABEL, prefix)
    if not classed:
        return line, ("the draft declares the plan's folder %s a records path, and the plan's own file %s still does not class as a "
                      "records file by the records helper's rule for a path (a character outside letters, digits and `._/-` in its "
                      "name): at a merge, a change to the plan's own file alone takes the full fix cycle, not the records route"
                      % (prefix, _plain_or(plan_rel, "(a path that cannot be printed)")))
    return line, ""


def departure_draft(d):
    """The DRAFT departure file of the run's first grant (D6, D9, D16) —
    (text, how many lines are still the composer's). Every line this script
    can fill is filled: the answers of the start screens, the values a
    fast path does not ask (`DEPARTURE`, which `preset` prints), and — for a
    plan outside the root plans folder — the `Records paths:` line that
    declares the plan's own folder (`records_declaration`). An answer
    nobody gave carries its REFUSING value; the usage fallback, which has
    none, is left out when it is not settled. What needs judgment — the
    stops' dispositions, the deploy sections, the per-path lines, and which
    open decision is of a costly-to-undo kind — is ONE
    line each that begins `COMPOSER:`. No line here claims a `done`, an
    `agent` or a confirmation that was not passed on the command line, and
    the file holds no item 7 section: on a scope that reaches a merge that
    section is the composer's to write, and `away lint` says so."""
    lines, todo = [], [0]
    add = lines.append

    def left(text):
        todo[0] += 1
        add("COMPOSER: %s" % text)

    scope, plan = d["tokens"], d["parsed"]
    add("# Away departure — grant 1 (a draft)")
    add("")
    add("Run: %s" % d["iso"])
    add("Plan: %s" % d["plan"])
    add("Written: %s by scripts/loop-start.py write (path=%s), before the first spawn." % (d["ts"], d["path"]))
    add("")
    # THE COMMAND SHOWN IS ONE THE SCRIPT TAKES (peer round 70 PR-LOW-002): `preset` needs its path — the one this run was
    # started on, the stored path on a repeat and never `last`, which prints whatever start is stored when it is run
    preset_shown = "preset --path %s" % d["real_path"]
    add("A line that begins `COMPOSER:` is still the composer's to write, and is replaced before `away lint` and `away grant`. Every "
        "other answer is the operator's — given on the start screens or, on a repeat, accepted with the stored start it names — or a "
        "value a fast path does not ask (`python3 scripts/loop-start.py %s` prints those). An answer nobody gave carries its "
        "refusing value." % preset_shown)
    add("")
    add("## What the run will do")
    add("")
    left("the intent line, then for each release group below what the scope covers for it (the start summary's text).")
    for i, g in enumerate(plan["groups"], 1):
        if not g["done"]:
            add("- %s — %s" % (g["name"], "; ".join(_plain_or(p["heading"], "a phase") for p in plan["phases"] if p["group"] == i and not p["done"])))
    # THE OPERATOR TASKS ANSWERED `agent` ARE NAMED (v52.0, plan-loop-decide-in-place Decision 6, T2.2): the run takes each,
    # so the start summary's text says which. Every task so answered is named, by the answers the composer passed — the
    # script reads no task's words, so it cannot tell a staging task from any other; `agent_recordable` is its one test
    taken = agent_tasks(plan, d["operator_tasks"])
    if taken:
        add("- Operator tasks the run takes, each on the `agent` answer given for it at the start: %s. Each is performed when the plan "
            "reaches it, under one pre-approval record written right after the grant; item 2 lists each with its plan line."
            % "; ".join(_plain_or(t["id"], "a task") for t in taken))
    add("")
    add("## While you are away")
    add("")
    left("the nudge line and the `watcher:` line, each as it reads now.")
    add("- A watcher takeover is off for this run (the Answers block): if the composer's process ends, the watcher notifies and the run is left as it stood.")
    # THE GOODBYE LINE AGREES WITH THE TAKEOVER ANSWER ABOVE IT (peer round 51 PR-LOW-002): the companions' fixed line says "and a
    # watcher may take the run over to park it", and the departure companion itself leaves those words out where no watcher
    # takes a run over. A fast path's takeover is off, so they are left out here; "back" and the stop command stay
    add("- Closing this session or quitting the app is not a way to stop this run: its roles are built to run on. Say \"back\" here to "
        "end the grant and take the run back. From outside this session, run from the base checkout: "
        "python3 scripts/loop-watchdog.py stop --iso %s — it stops the run's roles and any watcher takeover." % d["iso"])
    add("")
    add("## 1. Plan decisions")
    add("")
    # WHAT BECOMES OF AN OPEN DECISION (v52.0, plan-loop-decide-in-place Decision 14): under the grant this file is written
    # for, the run decides it when it is reached and lists the choice — it is not a stop. The two that still wait for the
    # operator are the composer's to mark, since this script reads no task's words: one of a costly-to-undo kind, and one
    # the operator keeps ("hold for me"), which is a `Stop:` line under item 2
    if plan["decisions"]:
        left("class each open decision below by the costly-to-undo kinds, from the task's own words (the departure companion, call 1): "
             "one of a costly kind is listed first and marked as pausing the run if left open; one the operator answered \"hold for me\" "
             "is written under item 2 as a `Stop:` line with the `park` disposition.")
    for t in plan["decisions"]:
        add("- %s (plan line %d) — open: the operator's answer is written on the task as its `Chosen:` line. With none, the run decides "
            "it when it is reached and lists the choice (the decisions list, shown at the end of the run) — unless the choice is of a "
            "costly-to-undo kind, which pauses the run for the operator when it is reached, or the operator keeps the decision, "
            "which is a `Stop:` line under item 2."
            % (_plain_or(t["id"] or t["text"][:80], "a task"), t["line"]))
    for t in plan["pending_hardening"]:
        add("- %s (plan line %d) — pending hardening: not built until a scoped plan review clears it." % (_plain_or(t["id"] or t["text"][:80], "a task"), t["line"]))
    if not plan["decisions"] and not plan["pending_hardening"]:
        add("None open; no task is pending hardening.")
    add("")
    add("## 2. Stops")
    add("")
    add("No stop is open and no hold stands: the run has no record yet.")
    left("one `Stop:` line for each planned stop ahead, by the dependency read (the departure companion, item 2, The stops' dispositions)%s"
         % (". The plan's open operator tasks:" if plan["operator_tasks"] else "; the plan has no open operator task."))
    for t in plan["operator_tasks"]:
        # a task answered by its place carries that name here, so its answer line below can be told from its neighbour's;
        # one answered `agent` is the run's to take and gets no `Stop:` line (the departure companion, item 2), and says so
        add("- %s (stage %d, plan line %d)%s%s" % (_plain_or(t["id"] or t["text"][:80], "a task"), t["stage"], t["line"],
                                                   "" if t["ref"] == t["id"] else " — answered as %s" % t["ref"],
                                                   " — answered `agent`: the run takes it, and it gets no `Stop:` line" if t in taken else ""))
    add("")
    add("## 3. Production-affecting items ahead")
    add("")
    left("the items ahead that will follow the executor's recommendation, or none.")
    add("")
    add("## 4. Tools, logins and permissions")
    add("")
    add("- gh: %s." % d["gh"])
    add("- Tier: perms=scoped.")
    add("- This computer: %s." % d["setup"])
    left("the identity line, the live smoke tool, and each write command the scope needs that is not yet allowed.")
    add("")
    add("## 5. Usage")
    add("")
    add("- Worker account: %s." % d["account"])
    add("- Fallback: %s." % d["fallback_said"])
    add("- Router: %s." % d["router"])
    add("")
    if "merge" in scope:
        left("items 6 and 7 go here, as the sections `## 6.` and `## 7.` — the CI gate and the target branches; every deploy a merge can "
             "fire, the release machinery set and the per-path procedures (the departure companion, items 6 and 7). They are never asked "
             "on a fast path: the rung chosen is the operator's confirmation of them as you read them.")
        add("")
    add("## 8. Other live runs")
    add("")
    add("Bound grants of other runs: %s." % d["bound"])
    if "production" in scope:
        left("for each production path, the other runs whose bound production grant covers it (the foreign departure read).")
    add("")
    add(d["claimants"])
    add("")
    add("## 9. Scope")
    add("")
    # HOW THE TWO ANSWERS WERE ACCEPTED, AND NO QUESTION THAT WAS NOT PUT (peer round 70 PR-LOW-003): a repeat shows no first
    # screen — the operator accepted the stored answers by choosing the path — and on the other two paths a question left
    # with one option is said, not asked. The four token lines keep their `in` / `out` form and claim no choice
    if d["path"] == "last":
        add("Accepted by choosing Same as last run — the answers stored at run %s on %s: how far — %s; smoke tested "
            "by the %s. Scope: %s. The answer is a ceiling." % (d["stored"][0], d["stored"][1], d["how_far"], d["smoke"], ",".join(scope)))
    else:
        add("The answers of this start: how far — %s; smoke tested by the %s. Scope: %s. The answer is a ceiling."
            % (d["how_far"], d["smoke"], ",".join(scope)))
    add("")
    for token in ("smoke", "merge", "staging", "production"):
        add("- %s: %s" % (token, ("in — the agent smoke tests" if token == "smoke" else "in — the rung reaches it")
                          if token in scope else ("out — the operator smoke tests" if token == "smoke" else "out — the rung stops before it")))
    left("whatever your own check narrows is said here and in the start summary; nothing is widened. A narrowed scope is the one the "
         "grant is bound with: the tokens still `in`, in this order, in place of the `scope=` the write step printed — that one is the "
         "answers' ceiling. With no token left no grant is bound, and this file is not used.")
    add("")
    add("## Answers")
    add("")
    if d["fallback_line"]:
        add(d["fallback_line"])
    else:
        left("the usage fallback is not settled — ask the operator which profile takes over, or none. A NAMED profile is set on the run "
             "BEFORE the grant binds (the departure companion, call 1): one `OWNERSHIP: config-change key=profile-fallback from=none "
             "to=<dir>` record, then the `profile-fallback=` group on the plan's settings line and its `config check` — the fallback in "
             "force is the settings line's, never this file's; the write step's `left: fallback` lines give the commands. `none` "
             "changes nothing on the run. Then write here the one line that begins with the fallback's label; the grant does not "
             "bind without it.")
    add("Watcher takeover: off")
    # THE PLAN'S OWN FOLDER, DECLARED A RECORDS PATH (plan-master-check-and-nested-plans, Decision 12) — for a plan outside
    # the root plans folder, and only where the records helper's own rule admits the prefix (`records_declaration`)
    if d["records_line"]:
        add(d["records_line"])
    if "merge" in scope:
        add("Ungated merge: merge")
    for cls, word in (("records-merge", "yes"), ("pr-fix-cycles", "yes limit=3"), ("ci-advisory-fix", "yes"), ("foreign-merge", "yes")):
        add("Pre-approval: %s %s" % (cls, word))
    merge = d["operator_merge"]
    add("Pre-approval: operator-merge %s" % {"yes": "yes", "none-listed": "no (nothing listed)"}.get(merge, "no"))
    if merge == "yes":
        left("write each merge the second screen SHOWED under item 2 in the fixed merge-stop form, as `pre-approved` — the operator's "
             "yes on that screen covers those and no other: a merge the plan lists that was not on it is written `around` or `park` by "
             "the dependency read, and is a late find.")
    elif merge == "no":
        left("write each merge the plan lists under item 2 in the fixed merge-stop form, `around` or `park` by the dependency read — the operator's no.")
    elif merge is None:
        left("whether the plan lists a merge of the operator-merge class was not said: with none listed that line reads `no (nothing listed)`; "
             "a listed merge was not answered, and stays `no`.")
    for surface, word in d["sign_ins"]:
        add("Sign-in: %s %s" % (surface, word))
    for task, word in d["operator_tasks"]:
        add("Operator task: %s %s" % (task, word))
    if "merge" in scope:
        left("the `Host refuses out-of-date merge:` line, and for each production path its Class, Unpinned production accepted (%s), "
             "Pre-merge staging procedure, Pre-production step, Repo rules holding production and Receipt lines."
             % ("yes on each production path: the rung is through production" if "production" in scope else "no: the rung stops before production"))
    return "\n".join(lines) + "\n", todo[0]


def cmd_write(flags):
    """`write` (the module docstring). Every refusal BEFORE the journal
    leaves through `stop` — ONE stderr line, exit 3, nothing on stdout, and
    the marker this call made removed; a stop AFTER it prints what was done
    and where it stopped, and leaves the run as it stands."""
    base = flags["--base"]

    def not_started(why):
        stop("not-started", why)

    # --- the command line: the answers ---
    path = _choice(flags, "--path", WRITE_PATHS)
    named = flags.get("--plan")
    if named is None:
        refuse("--plan <plan> is required: the plan `read` chose, as `read` printed it (`plans.chosen`) — its file name, or its "
               "path within the repository")
    roles = None
    last_run = flags.get("--last-run")
    if path == "last":
        given = [f for f in ANSWER_FLAGS + ("--delegate-model", "--delegate-effort", "--how-far", "--smoke") if f in flags]
        if given:
            refuse("--path last takes its answers from the stored last start, never from %s" % given[0])
        # THE REPEAT NAMES THE STORED START IT WAS CHOSEN ON (peer round 70 PR-HIGH-001): a repeat — clicked on the path
        # question, whose label carries the stored answers, or typed — accepts the answers of ONE stored start, the
        # `last_start.run` of the reading made before it was taken. The answers still come from the store alone; the flag
        # only says which stored start they are
        if last_run is None or not ISO_RE.match(last_run):
            refuse("--path last names the stored start it repeats: --last-run <run id>, the `run` of `last_start` as `read` printed it")
    else:
        if last_run is not None:
            refuse("--last-run goes with --path last: it names the stored start a repeat was chosen on")
        roles = answered_roles(path, flags)
        how_far, smoke = _choice(flags, "--how-far", HOW_FAR), _choice(flags, "--smoke", SMOKE)
    if flags.get("--base-changes") not in (None, "leave"):
        refuse("--base-changes takes `leave`: start from the last commit and leave the base checkout's other uncommitted changes where they are")
    merge_word = flags.get("--operator-merge")
    if merge_word not in (None, "yes", "no", "none-listed"):
        refuse("--operator-merge is one of yes | no | none-listed")
    # A YES FOR THE LISTED MERGES NAMES THE PLAN IT WAS GIVEN ON (peer round 71 PR-MED-001): the block the operator accepted
    # was read from one text of the plan, and the departure file — the listing a merge start is checked against — is
    # written after this step from the plan as it then stands. So the yes carries `plan.digest` of the reading that
    # screen was built on, and a plan that is another text by now starts nothing: the screen is put again
    plan_seen = flags.get("--plan-seen")
    if plan_seen is not None and not re.match(r"\A[0-9a-f]{64}\Z", plan_seen):
        refuse("--plan-seen is `plan.digest` as `read` printed it: 64 hex digits")
    if merge_word == "yes" and plan_seen is None:
        refuse("--operator-merge yes names the plan it was given on: --plan-seen <digest>, `plan.digest` of the reading the "
               "second screen was built on")
    fallback_word = flags.get("--usage-fallback")
    if fallback_word is not None and fallback_word != "none" and not (os.path.isabs(fallback_word) and _plain(fallback_word)):
        refuse("--usage-fallback is `none` or an absolute profile folder with no double quote")
    beside = flags.get("--beside", [])
    if not all(ISO_RE.match(b) for b in beside):
        refuse("--beside names a run id")
    roots = [os.path.normpath(r) for r in flags.get("--read-root", [])]
    for r in roots:
        if not os.path.isabs(r) or RUN_UNSAFE_RE.search(r) or any(ch in r for ch in ROOT_REFUSED_CHARS):
            refuse("--read-root is an absolute folder path a spawn can be given: no quote, backslash, `$`, backtick, `;`, `|` or `:` in it")
    sign_ins, task_words = [], []
    for raw in flags.get("--sign-in", []):
        surface, _eq, word = raw.rpartition("=")
        if not SURFACE_RE.match(surface) or word not in ("done", "skip"):
            refuse("--sign-in is <surface>=done|skip — a surface in plain words (letters, digits, blank, . _ : / @ -), at most 80 characters")
        sign_ins.append((surface, word))
    for raw in flags.get("--operator-task", []):
        task, _eq, word = raw.rpartition("=")
        if not task or not _plain(task, 40) or word not in ("done", "skip", "agent"):
            refuse("--operator-task is <task ref>=done|skip|agent — the task's `ref`, as `read` lists it")
        task_words.append((task, word))
    for pairs, what in ((sign_ins, "--sign-in"), (task_words, "--operator-task")):
        if len(set(p[0] for p in pairs)) != len(pairs):
            refuse("%s names the same thing twice" % what)
    # ... AND SO DOES AN ANSWER ABOUT A TASK OF THE PLAN (peer round 72 PR-MED-001): a task is answered by its `ref`, and
    # under one `ref` the plan can come to hold another task — its text edited, or its place shifted by a task put in
    # above it. `done`, `skip` or `agent` was said of the task the screen showed; an `agent` answer is a pre-approval
    if task_words and plan_seen is None:
        refuse("--operator-task answers a task of the plan it was given on: --plan-seen <digest>, `plan.digest` of the reading the "
               "second screen was built on")
    shapes = flags.get("--shape", [])
    if not all(_plain(s) for s in shapes):
        refuse("--shape is one command shape: plain text with no double quote, at most 400 characters")
    timeout = probe_timeout(flags)

    # --- nothing is created before these pass ---
    why = base_problem(base)
    if why is not None:
        not_started(why)
    # NOTHING IS CREATED UNDER THE CALLER'S OWN BOUND GRANT (the plan's Critical Constraint 2): the write step's own asking
    # of the setup script's test, before the probe is run or anything is made
    why = own_grant_problem(base, "creates no run")
    if why is not None:
        not_started(why)
    rt = load_helper()
    wt_parent = os.path.join(os.path.dirname(base), os.path.basename(base) + "-wt")
    # WHAT NO ANSWER CHANGES IS ASKED BY ONE FUNCTION, HERE AND AT THE PATHS (peer round 51 PR-LOW-001): of the checkout,
    # before the probe is run; of the chosen plan, below. `read` says the same reason at its three fast paths, before a
    # question is put; this is the write step's own asking, on this call's own reading
    why = checkout_problem(base, rt, wt_parent)
    if why is not None:
        not_started(why)
    doc, seen = read_document(base, rt, named, timeout)
    if doc["start"]["refused"]:
        not_started(doc["start"]["reason"])
    chosen = seen["chosen"]
    if chosen is None:
        not_started(doc["plans"]["reason"] or "%s is not a plan a run can be started for" % named[:80])
    # THE PLAN, THREE WAYS (Decisions 8 to 10): `plan`, as this call's own reading names it — what is printed; `plan_rel`, its
    # path within the repository, `/` between its parts — where it is read, copied and recorded; and `plan_file`, its file's
    # own name inside its plans folder — the run id's stem, and the name every write in an open plans folder is made by
    plan, _base_plan, plan_text = chosen
    plan_rel = plan_rel_of(plan)
    plan_dir, plan_file = plan_rel.rsplit("/", 1)
    # A BARE FILE NAME GIVEN TO `write` IS A ROOT PLAN'S (peer round 9 PR-MED-012). `read` prints a bare name for a plan of
    # the root plans folder and for no other (Decision 10), and this step holds nothing of that reading but the name: where
    # the name now resolves to a plan in another folder — the root plan moved there since, its bytes and so its digest
    # unchanged — the screens' answers were given for a plan at another path, and nothing is created on them
    if "/" not in named and plan_dir != PLAN_FOLDER:
        not_started("--plan %s is a bare file name, which `read` prints for a plan of the root plans folder alone, and it now "
                    "names %s — the plan this start was read for is no longer where it was, or the name is not a reading's. "
                    "Nothing was created: read again, and pass the name `read` prints" % (named[:80], plan))
    parsed = doc["plan"]
    if plan_seen is not None and parsed.get("digest") != plan_seen:
        not_started("%s is not the text the second screen was built on — it changed since that reading (--plan-seen names another "
                    "text), so an answer given on what it listed then is not an answer for what it lists now. Nothing was created: "
                    "read again, read the plan again, and put the second screen's plan items to the operator again" % plan)
    why = plan_problem(base, rt, plan, parsed, plan_text)
    if why is not None:
        not_started(why)
    last = doc["last_start"]
    # A REPEAT NEVER TAKES ANOTHER START'S ANSWERS (peer round 70 PR-HIGH-001). Between the reading the repeat was chosen
    # on and this call, another start of the checkout may have stored its own rung, smoke answer and roles — a wider
    # ceiling among them. The stored start this call finds must be the one the repeat was chosen on, by its run id; where
    # it is not, nothing is created and the path is put to the operator again, on a fresh reading
    if path == "last" and last.get("status") == "ok" and last["run"] != last_run:
        not_started("the stored last start is not the one this repeat was chosen on — it is run %s's now, stored %s, where --last-run "
                    "names %s: another start of this checkout stored its answers since the reading. Nothing was created: read again "
                    "and put the path to the operator again" % (last["run"], last["date"], last_run))
    offered = path_of(doc, path)
    if not offered.get("feasible"):
        not_started("the %s path is not feasible: %s" % (path, offered.get("reason") or "no reason was given"))
    if path == "last":
        real_path, how_far, smoke, line = last["path"], last["how_far"], last["smoke"], offered["line"]
    else:
        real_path = path
        rung = next(r for r in doc["questions"]["how_far"]["options"] if r["rung"] == how_far)
        if not rung["offerable"]:
            not_started("how far `%s` is not offerable on this host now: %s" % (how_far, rung["reason"]))
        # A FRESH ANSWER IS HELD TO THE SAME READING AS A STORED ONE (peer round 48 PR-MED-003): an effort the role's model is
        # KNOWN not to offer now starts no run — `roles_section`'s own judgement, on this call's reading of the probe
        unoffered = effort_gone(roles_section(seen["probe_doc"], roles, "this start's answers"), [r for r, _b in PRESET_BACKENDS if r in roles])
        if unoffered is not None:
            not_started("the %s effort `%s` is not among the efforts %s offers now, as the probe reads them — answer with one of the "
                        "role's effort options (`read` lists them), or `inherit`"
                        % (unoffered, roles[unoffered]["effort"], roles[unoffered]["model"]))
    accounts, router_on = doc["accounts"], seen["router_on"]
    fallback = accounts["fallback"]
    if fallback_word is not None:
        if not accounts["ask_fallback"]:
            not_started("--usage-fallback answers a question that is not asked here: the ranker picked the fallback (%s)" % fallback)
        fallback = None
        if fallback_word != "none":
            fallback, why = fallback_choice(accounts, fallback_word)
            if why is not None:
                not_started(why)
    if path != "last" or fallback_word not in (None, "none"):
        if path == "last":
            roles = dict((r, {"model": v["model"], "effort": v["effort"]}) for r, v in last["roles"].items())
        groups = line_groups(real_path, roles, line_account(accounts["executor"], router_on), fallback, router_on)
        line = render_line(groups)
        passes, findings = check_line(rt, line, line_written(groups))
        if not passes:
            not_started("the settings line this start would write does not pass the settings check (%s); nothing was created" % "; ".join(findings)[:300])
    tokens = [t for t in scope_of(how_far, smoke).split(",") if t != "none"]
    # EACH ANSWER NAMES ONE TASK, by the `ref` the reading gives it (peer round 50 PR-LOW-001): its id where that is its own, else its place
    known = dict((t["ref"], t) for t in parsed["operator_tasks"])
    for task, word in task_words:
        if task not in known:
            not_started("--operator-task %s is not an open [operator] task of %s — each is named by its `ref`, as `read` lists it "
                        "(%s)" % (task, plan, ", ".join(_plain_or(r, "?") for r in sorted(known)[:8]) or "the plan has none"))
        # AN `agent` ANSWER MUST BE ONE THE COMPOSER CAN RECORD (peer round 49 PR-LOW-003): it is honoured by one pre-approval
        # record that names the task by its ID token, and the reading says per task whether it has one (`agent_recordable`).
        # Whether the ACT may be the agent's at all is not judged here (round 50 PR-LOW-002): the composer's, before it offers
        if word == "agent" and not known[task]["agent_recordable"]:
            not_started("--operator-task %s=agent cannot be recorded: an `agent` answer is honoured by a pre-approval record that names "
                        "the task by its ID token — letters, digits, `.`, `_` and `-`, one task alone — and this task's heading gives "
                        "none; answer `done` or `skip`, or give the task an ID of its own in the plan" % task)
    phases_value, groups_value, first, last_stage = journal_phases(parsed)      # a range there is: `plan_problem` passed
    leave = flags.get("--base-changes") == "leave"
    why = dirt_refusal(doc["base_state"], leave) or beside_refusal(seen["other_runs"], None, plan, beside)
    if why is not None:
        not_started(why)
    if set_config_line(rt, plan_text, line) is None:
        not_started("%s has no `## %s` section the settings line can be written under and read back from — use the Custom path"
                    % (plan, rt.LOOP_CONFIG_SECTION))
    roots, why = confirmed_roots(parsed, roots)
    if why is not None:
        not_started(why)

    # --- (1) the base's recorded state: its branch and commit as they stand NOW (`base_branch`, asked a second time — the
    # values recorded are this reading's), and its status as git prints it ---
    branch, head, why = base_branch(base, rt)
    if why is not None:
        not_started(why)
    # THE STATUS THE JOURNAL KEEPS IS THE ONE ITS READERS COMPARE IT WITH (peer round 73 PR-REG-001): Run isolation defines
    # `base_status` as the full output of a plain `git status --short`, and recovery and the merge preflight compare it byte
    # for byte with that same command's output then. So it is read with no option of this script's: with the gate's own
    # options (rounds 70 and 71 had put them here) a repository whose settings hide untracked files or submodule changes
    # recorded more than a plain listing shows, and an untouched base failed the comparison. What the gate counted beyond
    # this listing is in the source line below, by its count
    code_s, status = git(base, "status", "--short")
    if code_s != 0:
        not_started("git status could not be read in the base checkout")
    # THE RECORDED STATUS IS ONE THE JOURNAL'S READERS READ WHOLE (peer round 49 PR-LOW-006). Every reader of a journal splits
    # it where `str.splitlines()` does and takes a key's FIRST line; `base_status=` is written before `worktree=`, `branch=`,
    # `plan=` and `log_root=`. With `core.quotePath` off git prints a path's bytes above 0x80 as they are, so a changed file
    # whose NAME holds a Unicode line separator would begin a line of its own there — and could say any of the four. The set
    # is the helper's own (`LINE_TERMINATORS`), asked by its name; the line feed is the one the journal's rule escapes
    if any(ch in rt.LINE_TERMINATORS for ch in status if ch != "\n"):
        not_started("a path git lists as changed in the base checkout holds a line-end character other than the line feed — a Unicode "
                    "line separator, shown as it is where `core.quotePath` is off — and the journal's readers would read what follows it "
                    "as a line of the journal; rename, commit or remove that file, or turn `core.quotePath` on")
    status = status[:-1] if status.endswith("\n") else status
    code_t, _ = git(base, "ls-files", "--error-unmatch", "--", plan_rel)
    plan_bytes, plan_bits, why = plan_snapshot(base, plan, plan_text)
    if why is not None:
        not_started(why)
    # WHETHER THE COMMITTED PLAN IS THE PLAN THIS START READ IS ASKED OF THE TWO TEXTS (peer round 72 PR-MED-002), not of
    # the status listing: an index flag on the plan's file (`assume-unchanged`, `skip-worktree`) hides a local edit from
    # `git status`, and the worktree would then be given the committed plan while the reading, the digest, the journal's
    # phases and the scope are all of the local one. Where the texts differ the local plan is the one carried
    code_c, committed = git(base, "show", "%s:%s" % (head, plan_rel)) if code_t == 0 else (1, "")
    plan_committed = code_c == 0 and committed.replace("\r\n", "\n").replace("\r", "\n") == plan_text
    # ... and whether an index flag is what hides it is asked of the index entry (round 73 PR-REG-002): a checkout attribute
    # — `ident`, a filter — makes the two texts differ on a clean checkout, with no edit and no flag
    code_v, tag = git(base, "ls-files", "-v", "--", plan_rel) if code_t == 0 else (1, "")
    plan_flagged = code_v == 0 and (tag[:1] == "S" or tag[:1].islower())

    loops_fd, why = open_loops(base, create=True)
    if loops_fd is None:
        not_started(why or "the checkout has no .cursor folder")
    try:
        return _write_run(loops_fd, rt, dict(
            base=base, flags=flags, doc=doc, parsed=parsed, plan=plan, plan_rel=plan_rel, plan_dir=plan_dir, plan_file=plan_file,
            plan_bytes=plan_bytes, plan_bits=plan_bits, plan_text=plan_text,
            plan_committed=plan_committed, plan_flagged=plan_flagged, path=path, real_path=real_path,
            how_far=how_far, smoke=smoke, tokens=tokens, line=line, fallback=fallback, fallback_word=fallback_word, router_on=router_on,
            beside=beside, roots=roots, sign_ins=sign_ins, task_words=task_words, shapes=shapes, merge_word=merge_word, leave=leave,
            branch=branch, head=head, status=status, plan_tracked=code_t == 0, wt_parent=wt_parent, phases_value=phases_value,
            groups_value=groups_value, first=first, last_stage=last_stage, not_started=not_started))
    finally:
        with contextlib.suppress(OSError):
            os.close(loops_fd)


def reason_none(fn, *args):
    """A helper function's answer, or None where it refused (it leaves by
    exit, its line on standard error): its rule is asked, not copied."""
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return fn(*args)
    except (Exception, SystemExit):
        return None


def path_of(doc, name):
    return next((p for p in doc["paths"] if p["path"] == name), {})


def _write_run(loops_fd, rt, w):
    """Sub-step 2b from the claim on, then the settings line, the
    attestations, the rotation, the draft departure file and the stored
    start — inside the open loops folder."""
    base, doc, parsed, plan_file, not_started = w["base"], w["doc"], w["parsed"], w["plan_file"], w["not_started"]
    loops = os.path.join(base, ".cursor", "loops")
    names = set(os.listdir(loops_fd))
    for _try in range(8):
        iso = mint_iso(plan_file)
        worktree = os.path.join(w["wt_parent"], iso)
        if not any(n == iso or n.startswith(iso + "-") or n.startswith(iso + ".") for n in names) and not os.path.lexists(worktree):
            break
    marker, journal_name, branch_name = iso + "-active", iso + "-isolation", "loop/%s" % iso
    # THE BRANCH'S NAME IS PUT TO GIT'S OWN RULE BEFORE THE CLAIM (peer round 48 PR-LOW-001): a name git refuses could never
    # be made, and a journal written for it would be a run nobody can create
    code, _ = git(base, "check-ref-format", "refs/heads/%s" % branch_name)
    if code != 0:
        not_started("git does not take %s as a branch name (`git check-ref-format`), so the run it names could not be made — "
                    "rename the plan's file, or use the Custom path (/execute-loop custom)" % _plain_or(branch_name, "the run's branch"))
    wt_plan = os.path.join(worktree, *w["plan_rel"].split("/"))      # the worktree holds the plan at the path the base checkout has it at
    log_root = os.path.join(loops, iso)
    policy_log = os.path.join(loops, iso + "-policy.log")
    created = rt.now_iso()
    session = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    made = [False]

    def drop_marker():
        """The marker THIS call made, removed — which is legal only until the journal exists (`made` is cleared there)."""
        if made[0]:
            with contextlib.suppress(OSError):
                os.unlink(marker, dir_fd=loops_fd)

    def give_up(why):
        """A refusal between the claim and the journal: the marker this call made is removed, and nothing else."""
        drop_marker()
        not_started(why)

    try:
        return _claim_and_build(loops_fd, rt, w, iso, worktree, marker, journal_name, branch_name, wt_plan, log_root, policy_log, created,
                                session, made, give_up)
    except Exception:
        drop_marker()       # a failure this script did not name, between the claim and the journal: the marker does not outlive it
        raise


def _claim_and_build(loops_fd, rt, w, iso, worktree, marker, journal_name, branch_name, wt_plan, log_root, policy_log, created, session, made, give_up):
    # (`plan` is the plan as the reading names it, for what is said; `plan_file` its file's own name in its plans folder, for
    # every write made in that open folder — `cmd_write` says the three)
    base, doc, parsed, plan, plan_file = w["base"], w["doc"], w["parsed"], w["plan"], w["plan_file"]
    loops = os.path.join(base, ".cursor", "loops")
    # --- (2) the claim, and its rescan ---
    try:
        create_in(loops_fd, marker,
                  "iso=%s\nmode=worktree\ncheckout=%s\ncreated=%s\nowner_kind=composer-session\nowner_session=%s\nowner_note=%s\nplan=%s\n"
                  % (iso, journal_q(base), journal_q(created), session if re.match(r"\A[A-Za-z0-9-]{1,80}\Z", session) else "none",
                     journal_q("started by scripts/loop-start.py write (path=%s); the run-lifetime owner is the composer's session, "
                               "whose identity record is %s-composer" % (w["path"], iso)), journal_q(os.path.join(base, *w["plan_rel"].split("/")))))
        made[0] = True
    except OSError as e:
        give_up("the ownership marker %s could not be made (%s)" % (marker, errno.errorcode.get(e.errno, "an error")))
    runs, other = runs_section(base, rt)
    why = beside_refusal(other, iso, plan, w["beside"])
    if why is None and not any(r["iso"] == iso for r in other["runs"]):
        why = "the marker this start made does not read back as a live claim"
    if why is not None:
        give_up(why)
    contenders = [r for r in other["runs"] if r["iso"] != iso]
    # --- (3) the source-state gate, on a fresh reading ---
    state = base_state(base, plan)
    why = dirt_refusal(state, w["leave"])
    if why is not None:
        give_up(why)
    # the plan's own file, by this same reading: as committed where git tracks it and it is unchanged — else it is expected, and
    # copied. Unchanged is the status listing's word AND the texts' (round 72 PR-MED-002): the plan at the pinned commit is the
    # text this start read
    w["plan_sync"] = "from-head" if w["plan_tracked"] and not state["plan"] and w["plan_committed"] else "copied-base-retained"
    # --- (4) the name-collision check ---
    code, _ = git(base, "show-ref", "--verify", "--quiet", "refs/heads/%s" % branch_name)
    if code != 1:
        give_up("the branch %s is already there, or git could not say — run the command again: a new run id is minted" % branch_name)
    code, listed = git(base, "worktree", "list", "--porcelain")
    if code != 0 or os.path.lexists(worktree) or ("worktree %s\n" % worktree) in listed:
        give_up("the worktree path %s is already taken, or git could not list the worktrees — run the command again: a new run id is minted" % worktree)
    if journal_name in set(os.listdir(loops_fd)):
        give_up("a journal named %s is already there — run the command again: a new run id is minted" % journal_name)
    for value in (worktree, wt_plan):
        if RUN_UNSAFE_RE.search(value):
            give_up("the run's path %s holds a character no recorded value bound for a command may — use the Custom path" % _plain_or(value))
    # --- (5) the journal, BEFORE any git change ---
    other_dirt = len(state["tracked"]) + len(state["untracked"]) + state["more"]
    unlisted = w["plan_tracked"] and not state["plan"] and not w["plan_committed"]     # not the committed text, and no status lists a change
    hidden = unlisted and w["plan_flagged"]                                            # ... behind an index flag: an edit git was told not to look at
    source = ("base %s at %s on %s; the plan %s" % ("clean" if not other_dirt and not state["plan"] and not hidden else "not clean", w["head"], w["branch"],
                                                   "tracked at that commit" if w["plan_sync"] == "from-head" else
                                                   "copied from the base checkout as it is checked out there — its text is not the committed blob's, though no "
                                                   "change is listed and no index flag is set (a checkout attribute or filter); the base copy kept"
                                                   if unlisted and not hidden else
                                                   "copied from the base checkout, where it is untracked or changed (the base copy kept)"
                                                   + (" — changed there though git's status does not list it: an index flag on the file" if hidden else ""))
              + ("; %d other uncommitted path%s left in the base checkout on the operator's answer at the second screen"
                 % (other_dirt, "" if other_dirt == 1 else "s") if other_dirt else ""))
    rows = ["iso=%s" % iso, "state=intent", "mode=worktree", "created=%s" % journal_q(created), "base=%s" % journal_q(base),
            "base_branch=%s" % journal_q(w["branch"]), "base_head=%s" % w["head"], "base_status=%s" % journal_q(w["status"]),
            "worktree=%s" % journal_q(worktree), "branch=%s" % journal_q(branch_name), "branch_start=%s" % w["head"],
            "plan=%s" % journal_q(wt_plan), "plan_sync=%s" % w["plan_sync"], "log_root=%s" % journal_q(log_root + "/"),
            "phases=%s" % journal_q(w["phases_value"])]
    if w["groups_value"] is not None:
        rows.append("groups=%s" % w["groups_value"])
    if w["roots"]:
        rows.append("read_roots=%s" % journal_q("%s — operator-confirmed %s at the second screen" % ("; ".join("%s (read-only)" % r for r in w["roots"]), created[:10])))
    rows.append("source_state=%s" % journal_q(source))
    if contenders:
        asked = [r["iso"] for r in contenders if r["mode"] != "worktree"]
        rows.append("collision_confirm=%s" % journal_q(
            "%s: active %s%s" % (created[:10], ", ".join("%s (%s)" % (r["iso"], r["mode"]) for r in contenders),
                                 "; operator-confirmed at the second screen: %s" % ", ".join(asked) if asked else
                                 "; a fast path goes on beside worktree runs unasked, and says so")))
    # THE JOURNAL IS ONE ITS READERS READ LINE FOR LINE (peer round 49 PR-LOW-006): no row holds a character `splitlines()`
    # ends a line at — the helper's own set, the line feed included, which the journal's rule writes escaped. The status
    # was held to it before the claim; this is every row, where the journal is written
    if any(ch in rt.LINE_TERMINATORS for row in rows for ch in row):
        give_up("the journal this start would write holds a line-end character inside a value, which its readers would read as a "
                "line of the journal — nothing is written; use the Custom path (/execute-loop custom)")
    try:
        create_in(loops_fd, journal_name, "\n".join(rows) + "\n")
    except OSError as e:
        give_up("the journal %s could not be written (%s)" % (journal_name, errno.errorcode.get(e.errno, "an error")))

    # --- from here on nothing is removed: a stop says where, and leaves the run to the Resume contract and the close tooling ---
    made[0] = False
    journal_path, state_now = os.path.join(loops, journal_name), ["intent"]
    out = ["start: run %s — path=%s plan=%s scope=%s" % (iso, w["path"] if w["path"] == w["real_path"] else "last (%s)" % w["real_path"],
                                                        plan, ",".join(w["tokens"]) or "none"),
           "did: marker — %s" % os.path.join(loops, marker)]
    for r in contenders:
        out.append("did: beside — run %s (%s) claims this checkout too; this start goes on beside it" % (_plain_or(r["iso"]), r["mode"]))
    out.append("did: journal — %s, written before any git change" % journal_path)

    def flush():
        _out(out)
        del out[:]

    def set_state(word):
        # THE JOURNAL IS REWRITTEN IN THE FOLDER THIS START HOLDS OPEN (peer round 48 PR-MED-005), never by the folder's path
        # again: its `state=` line replaced, every other line as written, the whole put in a new file of that open folder and
        # renamed over the journal's name — the bytes the helper's own writer (`_rc_rewrite_journal`) gives, which a suite
        # row holds them to
        try:
            put_in(loops_fd, journal_name, ("\n".join(["state=%s" % word if n == 1 else row for n, row in enumerate(rows)]) + "\n").encode("utf-8"))
        except OSError as e:
            raise Stopped("the journal's `%s` write" % word, "the journal could not be rewritten (%s)" % errno.errorcode.get(e.errno, "an error"))
        rows[1] = "state=%s" % word
        state_now[0] = word

    wt_fd = [None, None]        # the run's worktree, and the folder it is made in: each held from here to the step's end
    try:
        flush()
        # GIT MAKES THE WORKTREE BENEATH A FOLDER THAT IS HELD (peer round 51 PR-MED-001): the worktrees' folder is made where
        # it is not there and opened with no link followed BEFORE git is asked, and the one `git worktree add` is run from
        # that descriptor with the run's id as its destination — never by the folder's name, which another writer could have
        # pointed elsewhere since the start first looked at it. A link there stops the step with no git change made
        wt_fd[1], why = open_wt_parent(w["wt_parent"])
        if wt_fd[1] is None:
            raise Stopped("the branch and the worktree", "`git worktree add -b %s` was not run: %s — nothing of the repository was "
                          "checked out anywhere" % (branch_name, why))
        code, said = git_do(base, wt_fd[1], "worktree", "add", "-q", "-b", branch_name, iso, w["head"])
        # THE WORKTREE'S OWN FOLDER IS HELD FROM GIT'S CHECK ON (peer round 49 PR-MED-001): opened once with no link followed,
        # the commit read back while it is held, the path then looked at again — and the plan's folder is reached from THAT
        # descriptor below, never from the worktree's path a second time
        wt_fd[0], why = (hold_worktree(base, wt_fd[1], w["wt_parent"], iso, w["head"], branch_name) if code == 0
                         else (None, said or "git made no worktree"))
        if wt_fd[0] is None:
            raise Stopped("the branch and the worktree", "`git worktree add -b %s` did not leave the worktree at %s (%s)"
                          % (branch_name, w["head"][:12], why))
        try:
            os.mkdir(iso, 0o755, dir_fd=loops_fd)
        except FileExistsError:
            pass
        except OSError as e:
            raise Stopped("the log root", "%s could not be made (%s)" % (log_root, errno.errorcode.get(e.errno, "an error")))
        set_state("created")
        out.append("did: branch and worktree — %s at %s, in %s" % (branch_name, w["head"][:12], worktree))
        # EVERY WRITE OF THE PLAN BELONGS TO THIS RUN'S WORKTREE (peer round 47 PR-HIGH-001): the worktree's plans folder is
        # reached from the worktree's own folder with no link followed, and the plan is read, copied and rewritten by its
        # name in THAT open folder — a link the committed tree brought with it is never written through. EACH WRITE KEEPS
        # THE PLAN'S ACCESS BITS (peer round 49 PR-MED-002): the base plan's on the copy, the worktree plan's own on the rewrite
        plans_fd = None
        try:
            try:
                plans_fd = open_plans(wt_fd[0], w["plan_dir"], create=w["plan_sync"] != "from-head")
                if w["plan_sync"] != "from-head":
                    put_in(plans_fd, plan_file, w["plan_bytes"], w["plan_bits"])
                raw, bits = read_bits_in(plans_fd, plan_file)
                # THE TEXT THE SETTINGS LINE GOES INTO IS THE TEXT THIS START READ (round 72 PR-MED-002), whichever way the
                # plan came to the worktree: the phases recorded, the scope and the digest a screen's answer named are its
                if text_of(raw) != w["plan_text"]:
                    raise Stopped("the plan copy", "%s in the worktree is not the text this start read — as %s it differs from the plan "
                                  "the reading, the journal's phases and the scope were taken from"
                                  % (plan, "committed" if w["plan_sync"] == "from-head" else "copied"))
                # NOTHING IS OPENED TO GROUP OR OTHER THAT THE BASE PLAN KEEPS CLOSED (peer round 50 PR-LOW-005). On the copy
                # these ARE the base plan's bits; where the plan is as committed they are what git's checkout gave the file —
                # the process's default, since git carries the executable bit and nothing of group or other. So group and
                # other keep only what BOTH give, and the owner's bits stay as git set them
                bits = (bits & 0o700) | (bits & w["plan_bits"] & 0o077)
            except OSError as e:
                raise Stopped("the plan copy", "%s could not be %s in the worktree without following a link (%s)"
                              % (plan, "read as committed" if w["plan_sync"] == "from-head" else "written and read back",
                                 errno.errorcode.get(e.errno, "an error")))
            out.append("did: plan copy — %s (%s)" % (wt_plan, "as committed" if w["plan_sync"] == "from-head" else "copied from the base checkout; the base copy is kept"))
            set_state("active")
            out.append("did: journal — state=active")
            flush()
            # --- the settings line, written once and passed by the helper's own check ---
            crlf = b"\r\n" in raw
            new = set_config_line(rt, raw.decode("utf-8", "surrogateescape").replace("\r\n", "\n"), w["line"])
            if new is None:
                raise Stopped("the settings line", "the worktree's plan copy has no `## %s` section the line reads back from" % rt.LOOP_CONFIG_SECTION)
            try:
                put_in(plans_fd, plan_file, (new.replace("\n", "\r\n") if crlf else new).encode("utf-8", "surrogateescape"), bits)
            except OSError as e:
                raise Stopped("the settings line", "%s could not be rewritten (%s)" % (wt_plan, errno.errorcode.get(e.errno, "an error")))
        finally:
            if plans_fd is not None:
                with contextlib.suppress(OSError):
                    os.close(plans_fd)
        code, said, err = helper_call("config", "check", "--plan", wt_plan, "--context", "spawn")
        if code != 0:
            raise Stopped("the settings check", "`config check --plan %s` exited %s (%s)" % (wt_plan, code, " ".join((said + " " + err).split())[-300:]))
        out.append("did: settings line — written to the worktree's plan copy; `config check` passed")
        # THE DRAFT'S TASK LISTS ARE READ FROM THE PLAN THE DRAFT NAMES (peer round 47 PR-LOW-001): the worktree's copy as the
        # settings check passed it — the settings line moved every task's line from where the base checkout's plan had it
        w["final"] = parse_plan(new, rt)
        if not w["final"]["readable"]:
            raise Stopped("the settings check", "the worktree's plan copy is no longer read by the fixed heading rule (%s)" % w["final"]["why"])
        # --- the run-start attestations (Preflight step 13), and their read-back ---
        # THE POLICY LOG IS MADE IN THE FOLDER THIS START HOLDS OPEN (peer round 48 PR-MED-005). The helper BUILDS and
        # validates each record — `emit` with no `--log` prints the line it would append — and this step publishes both in ONE
        # new file of the held loops folder: exclusive, whole or not at all, never through a link at the log's name, which
        # the helper's own append would follow. They are read back from that same open folder, through the function
        # `attest-check` prints (`read_authority`), so `bound` is said of the file that was written
        runkey = "stage-%d" % w["first"]
        attestations, records = (("high-auto", "on"), ("gates", "executor")), []
        for key, value in attestations:
            code, said, err = helper_call("emit", "OWNERSHIP:config-snapshot", "--run", runkey, "--role", "composer",
                                          "iso=%s" % iso, "plan=%s" % wt_plan, "epoch=%s" % created, "key=%s" % key, "value=%s" % value)
            record = said[:-1] if said.endswith("\n") else said
            if code != 0 or "\n" in record or not record.startswith("OWNERSHIP: config-snapshot "):
                raise Stopped("the %s attestation" % key, "the helper's emit exited %s and printed no one record (%s)"
                              % (code, " ".join((err or said).split())[:300]))
            records.append(record)
        policy_name = iso + "-policy.log"
        try:
            create_in(loops_fd, policy_name, "".join(r + "\n" for r in records))
            back = read_in(loops_fd, policy_name, LAST_START_CAP).decode("utf-8").splitlines(True)
        except (OSError, UnicodeDecodeError) as e:
            raise Stopped("the attestations", "%s could not be made new in the loops folder and read back (%s) — a file or a link of "
                          "that name there is not this start's, and nothing was written through it"
                          % (policy_name, errno.errorcode.get(getattr(e, "errno", None), "an error")))
        for key, value in attestations:
            state, info = attested(rt, back, iso, wt_plan, key)
            if state != "bound":
                raise Stopped("the %s attestation" % key, "the policy log reads `%s` for key=%s where it was written bound (%s)"
                              % (state, key, " ".join(str(_dict(info).get("reason", "")).split())[:200]))
            out.append("did: attestation — key=%s value=%s config_hash=%s (%s)" % (key, value, _dict(info).get("config_hash", "?"), policy_log))
        # --- the log rotation (Preflight step 9), inside the run's own log root ---
        root_fd = None
        try:
            root_fd = os.open(iso, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | getattr(os, "O_CLOEXEC", 0), dir_fd=loops_fd)
            rotated = rotate_logs(root_fd, w["first"], w["last_stage"], time.strftime("%Y%m%d-%H%M"))
            out.append("did: log rotation — %d file%s renamed in %s%s" % (len(rotated), "" if len(rotated) == 1 else "s", log_root,
                                                                         "" if rotated else " (a new log root)"))
            flush()
            lint = _write_draft(root_fd, rt, w, iso, wt_plan, log_root, policy_log, runkey, created, runs, out) if w["tokens"] else None
        except OSError as e:
            raise Stopped("the log root", "%s could not be opened or read (%s)" % (log_root, errno.errorcode.get(e.errno, "an error")))
        finally:
            if root_fd is not None:
                with contextlib.suppress(OSError):
                    os.close(root_fd)
        flush()
    except Exception as e:
        # a step that said why it stopped — or ANY failure this script did not name: after the journal neither leaves without
        # the line that says where the run stands
        step, why = (e.step, e.why) if isinstance(e, Stopped) else ("a step that failed in a way this script does not name", type(e).__name__)
        flush()
        _out(["stopped: at %s — %s. The journal %s reads state=%s; the run %s is left as it stands and nothing is removed. It is taken "
              "up by the Resume contract's recovery (Run isolation: Pause / crash / resume) — a second `write` does not repeat this one"
              % (step, why, journal_path, state_now[0], iso)])
        stop("stopped", "at %s: %s" % (step, why))
    finally:
        for held in wt_fd:
            if held is not None:
                with contextlib.suppress(OSError):
                    os.close(held)

    # --- the stored last start (D13): after the settings line has passed its check. Its failure leaves the run whole ---
    store_argv = (["last-start", "store", "--base", base, "--plan", wt_plan, "--iso", iso, "--path", w["path"], "--how-far", w["how_far"],
                   "--smoke", w["smoke"]] + [x for s, _w in w["sign_ins"] for x in ("--sign-in", s)] + [x for s in w["shapes"] for x in ("--shape", s)])
    store_flags = {"--base": base, "--plan": wt_plan, "--iso": iso, "--path": w["path"], "--how-far": w["how_far"], "--smoke": w["smoke"]}
    if w["sign_ins"]:
        store_flags["--sign-in"] = [s for s, _w in w["sign_ins"]]
    if w["shapes"]:
        store_flags["--shape"] = list(w["shapes"])
    left = []
    try:
        out.extend("did: %s" % l for l in store_last_start(base, rt, store_flags))
    except (SystemExit, Exception) as e:
        if not isinstance(e, SystemExit):
            _stderr_line("start: last-start not stored: %s" % type(e).__name__)
        left.append("left: the last start was NOT stored (the line on standard error says why) — the run is whole without it; store it "
                    "with: python3 scripts/loop-start.py %s" % " ".join(shlex.quote(a) for a in store_argv))
    # --- what the run is, and what is left for the composer ---
    out += ["run: iso=%s" % iso, "run: runkey=%s" % runkey, "run: worktree=%s" % worktree, "run: plan=%s" % wt_plan,
            "run: log_root=%s" % log_root, "run: policy_log=%s" % policy_log, "run: claude_bin=%s" % doc["claude"]["pinned"]]
    out += ["run: read_root=%s" % r for r in w["roots"]]
    left += ["left: in your own shell, before any helper call: export LOOP_NOTIFY=%s" % dict(PRESET_SETTINGS)["notify"],
             "left: the identity write — python3 scripts/loop-watchdog.py identity --base %s --iso %s" % (shlex.quote(base), iso)]
    if w["tokens"]:
        todo, words, records_note = lint
        settled = bool(w["fallback"]) or w["fallback_word"] == "none"
        asks = "" if settled else (" The usage fallback is not settled: ask it — the grant does not bind without its line, and a NAMED "
                                   "profile is set on the run first (the `left: fallback` lines).")
        allows = "records-merge,pr-fix-cycles:3,ci-advisory-fix,foreign-merge" + (",operator-merge" if w["merge_word"] == "yes" else "")
        ident = "--run %s --role composer --policy-log %s --iso %s --plan %s --log-root %s" % (
            runkey, shlex.quote(policy_log), iso, shlex.quote(wt_plan), shlex.quote(log_root))
        left += ["left: the departure draft %s — %d line%s that begin%s `COMPOSER:` to replace.%s" % (
                     os.path.join(log_root, "away-1-departure.md"), todo, "" if todo == 1 else "s", "s" if todo == 1 else "", asks)]
        if records_note:
            # WHERE THE RECORDS-PATH DECLARATION DOES NOT DO ITS WORK, THE START SAYS SO (Decision 12): the composer's start
            # summary carries it to the operator — the run goes on either way
            left.append("left: records paths — %s. Say so in the start summary" % records_note)
        if not settled:
            # A FALLBACK NAMED AFTER THIS STEP REACHES THE RUN'S SETTINGS BEFORE THE GRANT BINDS (peer round 49 PR-MED-003): the
            # departure companion's own route for a named profile (call 1) — the record, then the settings line — printed as the
            # commands it takes; the fallback in force is the settings line's `profile-fallback=`, never the departure file's line.
            # THE COMMAND IS PRINTED WHOLE FOR EACH FOLDER THE READING OFFERS (round 50 PR-LOW-004), its `to=` argument quoted as
            # the log's path is: a folder whose name holds a blank reaches the helper as one argument, and no folder is typed in
            choices = _list(doc["accounts"].get("fallback_choices"))
            log = shlex.quote(os.path.join(log_root, "%s-probe.log" % runkey))
            if choices:
                left += ["left: fallback — to name %s, BEFORE the lint and the grant: python3 scripts/loop-journal.py emit "
                         "OWNERSHIP:config-change --run %s --role composer --log %s key=profile-fallback from=none %s"
                         % (c, runkey, log, shlex.quote("to=%s" % c)) for c in choices]
                left += ["left: fallback — then add the group profile-fallback=\"<that folder>\" to the settings line of %s, after its "
                         "notify= group, and pass: python3 scripts/loop-journal.py config check --plan %s --context spawn"
                         % (wt_plan, shlex.quote(wt_plan)),
                         "left: fallback — then the draft's own line, that folder or `none`; an answer of `none` changes nothing on the run"]
            else:
                left += ["left: fallback — this reading offers no profile that can take over (accounts.fallback_choices is empty): the "
                         "answer is `none`, which changes nothing on the run — write the draft's own line"]
        left.append("left: then — python3 scripts/loop-journal.py away lint %s" % ident)
        # THE GRANT IS BOUND WITH THE SCOPE THE COMPLETED FILE SAYS (peer round 50 PR-MED-001): the command below carries the
        # answers' tokens, which are a ceiling (D8) — the helper records whatever `scope=` it is given, and reads nothing of
        # the file's per-token list. So the line before it says what a narrowed scope is bound with, and when none is bound
        left.append(SCOPE_NOTE % ",".join(w["tokens"]))
        left.append("left: then — python3 scripts/loop-journal.py away grant %s scope=%s allows=%s" % (ident, ",".join(w["tokens"]), allows))
    else:
        left.append("left: no grant — attended, with the operator smoke testing: no departure file is written")
    # THE OPERATOR TASKS ANSWERED `agent`, NAMED ONCE (v52.0, plan-loop-decide-in-place Decision 6, T2.2) — for the composer's
    # start summary, and for the one record each needs. They are the answers the composer passed, every one of them: which
    # task is a staging task is not read here. An `agent` answer is admitted only for a task whose id is a token the record
    # can carry (`agent_recordable`), so each name printed is that record's `path=`. With no grant there is no record
    taken = [t["id"] for t in agent_tasks(w["final"], w["task_words"])]
    if taken and w["tokens"]:
        left.append("left: the operator tasks answered agent — %s: name each in the start summary as the run's to take, and right after "
                    "the grant write ONE pre-approval record per task, allow=operator-task with path=<the task's name as printed here> "
                    "(the departure companion, item 2)" % "; ".join(taken))
    elif taken:
        left.append("left: the operator tasks answered agent — %s: no grant is bound, so each answer is a skip — say so to the operator; "
                    "no record is written" % "; ".join(taken))
    # THE WAKE LINE BEFORE THE RECEIPT (peer round 56 PR-MED-001): the write step has rotated the first phase's probe log, so
    # what the composer appends first is its line 1 — Preflight step 10 gives that place to the `Wake:` line
    left.append("left: the composer's own — the card's read; the wake mode, its line the probe log's first; then the card's receipt; "
                "the worktree's toolchain, then the harness probe; the first task file and the first spawn, started with --iso %s "
                "and --claude-bin as above" % iso)
    out += left
    out.append("start: created run=%s" % iso)
    flush()
    return 0


def _write_draft(root_fd, rt, w, iso, wt_plan, log_root, policy_log, runkey, created, runs, out):
    """The draft departure file, written new in the run's log root and read
    back through the helper's own `away lint`: (lines left for the
    composer, the lint's words, what the start says of the records-path
    declaration — "" where it has nothing to say). A lint word a draft need
    not have stops the write step."""
    doc, accounts, setup = w["doc"], w["doc"]["accounts"], w["doc"]["setup"]
    records_line, records_note = records_declaration(rt, w["plan_rel"])
    bound = census_bound(w["base"], rt)
    ex = accounts["executor"] or {}
    fallback_line, fallback_said = "", "not settled — asked of the operator; the grant does not bind without its answer"
    if w["fallback"]:
        fallback_line = "Usage fallback: %s" % w["fallback"]
        fallback_said = "%s — %s" % (w["fallback"], "the operator's answer at the start" if w["fallback_word"] else "the ranker's pick, with the worker's account removed")
    elif w["fallback_word"] == "none":
        fallback_line = "Usage fallback: none — the operator's answer at the start; the run stops on exhaustion (stop 4)"
        fallback_said = "none — the operator's answer at the start"
    rung = next(r for r in doc["questions"]["how_far"]["options"] if r["rung"] == "merge")
    text, todo = departure_draft({
        "iso": iso, "plan": wt_plan, "ts": created, "path": w["path"], "real_path": w["real_path"], "tokens": w["tokens"], "parsed": w["final"],
        "stored": (_plain_or(doc["last_start"].get("run"), "a run id that cannot be printed"), _plain_or(doc["last_start"].get("date"), "a date that cannot be printed")),
        "how_far": w["how_far"], "smoke": w["smoke"],
        "gh": "authenticated" if rung["offerable"] else "not ready — %s" % _plain_or(rung["reason"], "it did not answer"),
        "setup": ("every set-up entry reads present" if not setup.get("lacks") else "missing — %s" % ", ".join(setup["lacks"])) if setup.get("status") == "ok"
                 else "the set-up rows could not be read",
        "account": "%s (%s)" % (_plain_or(ex.get("profile") or "", "the ranker's pick"), ex.get("profile_dir") or "the default account"),
        "fallback_line": fallback_line, "fallback_said": fallback_said,
        "router": "on" if w["router_on"] else "not in use (%s)" % _plain_or(doc["router"].get("detail") or "", "absent"),
        "bound": "the census could not be read" if bound is None else
                 ("; ".join("%s (scope=%s)" % (_plain_or(b[0]), _plain_or(b[1], "?")) for b in bound if b[0] != iso) or "none"),
        "claimants": claimants_line(runs, iso), "operator_merge": w["merge_word"], "sign_ins": w["sign_ins"], "operator_tasks": w["task_words"],
        "records_line": records_line})
    try:
        create_in(root_fd, DRAFT_NAME, text)
    except OSError as e:
        raise Stopped("the departure draft", "%s could not be written (%s)" % (os.path.join(log_root, DRAFT_NAME), errno.errorcode.get(e.errno, "an error")))
    code, said, err = helper_call("away", "lint", "--run", runkey, "--role", "composer", "--policy-log", policy_log, "--iso", iso,
                                  "--plan", wt_plan, "--log-root", log_root)
    rows = [l[len("away-lint: "):] for l in said.split("\n") if l.startswith("away-lint: ")]
    words = [r for r in rows if not r.startswith("file=")]
    if code != 0 or not rows or not rows[-1].startswith("file=%s warnings=" % DRAFT_NAME):
        raise Stopped("the departure draft's lint", "`away lint` exited %s (%s)" % (code, " ".join((said + " " + err).split())[:300]))
    # THE WORDS A DRAFT MUST HAVE, and no other: no item 7 section yet — on a scope that reaches a merge it is the composer's to
    # write; on a build-only scope the file holds none by its own rule, and the lint says the same word of every such file —
    # and, where the fallback is not settled, its missing line
    expected = ["item7-section-not-found"] + ([] if fallback_line else ["usage-fallback-missing"])
    if sorted(words) != sorted(expected):
        raise Stopped("the departure draft's lint", "`away lint` says %s of the draft where a draft has only %s" % (", ".join(words) or "nothing", ", ".join(expected)))
    out.append("did: departure draft — %s; `away lint`: %s" % (os.path.join(log_root, DRAFT_NAME), ", ".join(words)))
    if records_line:
        out.append("did: records paths — the draft declares the plan's own folder a records path (`%s`): the built-in records set "
                   "holds the root plans folder alone" % records_line)
    return todo, words, records_note


def main(argv):
    # the role guard: first, whatever follows the script's name
    if os.environ.get("LOOP_ROLE"):
        _stderr_line(ROLE_REFUSAL)
        return 2
    if os.environ.get("LOOP_SEAT"):
        _stderr_line("REFUSE: start: refused: %s" % SEAT_REFUSAL)
        return 2
    _configure_std_streams()
    if host_unserved():
        _stderr_line(HOST_REFUSAL)
        return 3
    sub, flags = parse_argv(argv)
    try:
        if sub == "read":
            return cmd_read(flags)
        if sub == "preset":
            return cmd_preset(flags)
        if sub == "last-start show":
            why = base_problem(flags["--base"])
            if why is not None:
                stop("not-read", why)
            sys.stdout.write(json.dumps(read_last_start(flags["--base"]), indent=2, ensure_ascii=False) + "\n")
            return 0
        if sub == "write":
            return cmd_write(flags)
        _out(store_last_start(flags["--base"], load_helper(), flags))
        return 0
    except Exception as e:
        # never a traceback: any failure this script did not name is ONE line too (a refusal has already left, by exit)
        what = errno.errorcode.get(e.errno, "an operation") if isinstance(e, OSError) and e.errno else type(e).__name__
        stop("failed", "%s while running `%s`; nothing more was done" % (what, sub))


def host_unserved(name=None):
    """A Windows host, until the suite has passed on one (the plan's T10.5)."""
    return (os.name if name is None else name) == "nt"


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
