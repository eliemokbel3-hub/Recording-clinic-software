# The fast paths
Previous: s24-visibility-resume-config.md.

Contents, in order: the path and the plan; the read step; the two screens; the write step and after; late finds.

## The fast paths

Standard (architect off), Architect on and Same as last run are the FAST paths: their rules are here and nowhere else. Custom is the setup wizard, then Preflight and the departure batch, whole; of this file only **The path** and **Which plan** apply to it. On a fast path the composer reads this file, the core and the card, what the first spawn needs, and the paragraphs this file names — each ONE paragraph, found by its bold name in the index, or by its number or name in the section listed there. It reads no wizard, Preflight or departure file whole. The start script, `scripts/loop-start.py`, does the mechanical half: its header (`--help`) states every field and flag.

**What stands where the wizard's confirm stood (stated ONCE, here).** On a fast path the operator's own path choice and their answers on the two screens are the confirmation. Where another file says the wizard's close table, its confirm, wizard-confirmed, wizard-resolved, a wizard default or "at wizard close" — or that the departure batch's answers are the confirmation — read on a fast path: the screens' answers, and the settings line the write step wrote from them. `autocommit=on` and the workers' grant list are confirmed that way.

**The path.** A session that owes a bound grant's reminder line starts nothing, whatever a reading would say. Every other start runs the read step first, a typed path word included. A path the operator typed is taken where the reading marks it feasible. Otherwise ONE question under the structured-question contract (Setup wizard): the path — `Standard (architect off)` first, `Architect on`, `Same as last run`, `Custom` — showing only the paths the reading marks feasible, the others named in its text with their reasons. Same as last run's label carries the stored answers: how far, who smoke tests, each role's model and effort; with the agent stored to smoke test it is feasible only where question 2 would offer the agent. With ONE feasible path there is no question: the composer says in one line why the others are not, and takes it — Custom, where the reading chose a plan and no fast path is feasible, the read step fails, or the script does not serve the host — but where an agent started the skill it still asks: that path, or stop. Where the reading says the start is refused (the caller composes a run whose away grant is its own), nothing is asked and nothing starts: the composer prints the reason.

**Whose act.** A fast path starts only on the operator's own act: a path word they typed after the command, or their click on this question. When an agent started the skill, or the word came from anywhere but the operator's own message, the word chooses nothing and the question is asked.

**Which plan.** The plan the operator names — the second word after a path word, read as a plan's name and as nothing else, and passed as typed; else the one the reading chose, the root plans folder's only `Active` plan with no run of its own; else, where `plans.question` is true, ONE question first — which plan, of the `Active` candidates with no run — and the read step is run again with the pick named by its path, `.cursor/plans/<file>`, never by its bare name. A name has two forms: a path — relative to the repository, or absolute under the main checkout — to a plan in any `<folder>/.cursor/plans/` of the repository; or a bare file name, which chooses a plan only where one plan of the repository has it. Where the reading chose none and asks none — a named plan it does not choose included — nothing starts, and Custom is not taken in its place: the composer prints `plans.reason`. Every write command's `<plan>` is `plans.chosen`, as printed. With no reading, Custom settles the plan (Setup wizard, **Q1**).

**The read step.** One call, one JSON document, nothing written — run, as EVERY call of the script is, with no change of directory (from a linked worktree, the main checkout's copy by its path):

```bash
python3 scripts/loop-start.py read --base "<abs main checkout>"
python3 scripts/loop-start.py read --base "<abs main checkout>" --plan <plan>
```

The composer asks from the document and works no field out again by hand; a value the reading could not get is null with its reason — a late find, or the Custom path, never a guess.

**The first screen** — Standard and Architect on only; ONE call, in this order. Each question's first option is the reading's last answer where it is still offered; a model, or a listed effort with no button, is typed through "Other", and an effort the model's list does not hold is asked again; a question left with one option is not asked, and its answer is said.
1. *How far may this run go on its own?* — attended; away up to merge; away up to staging; away through production. Only the rungs the reading marks offerable are shown. The answer is a CEILING: the composer's own check may narrow it; nothing widens it.
2. *Who smoke tests?* — the agent, or the operator. "The agent" is offered only where the composer's host has a live tool it can drive.
3. *Worker model and effort* — on Architect on the architect's, then the delegate's, in a second call; the delegate's model is passed as a FULL model id, an alias resolved first.
4. *Reviewer model and effort.*

The two answers are scope tokens (**Which scope tokens can be offered**): the agent puts `smoke` in scope; the rungs add `merge`, then `staging`, then `production`. Attended with the operator smoke testing binds no grant; attended with the agent smoke testing binds one whose scope is `smoke` alone — a bound grant, as the start summary says.

**What is not asked.** No cloud host; monitor delivery, the account, the usage fallback and the router by the script's rules; every departure pre-approval `yes` but `operator-merge`; the ungated merge `merge`; `Watcher takeover: off`; the deploy lines (**After the write**, item 7). The script owns the values and prints them for a path:

```bash
python3 scripts/loop-start.py preset --path standard
```

**Between the screens** the composer reads the plan ONCE, for three things and nothing else: the command shapes its workers need, derived as the Close's Grants rule derives them; the merges the plan lists for the `operator-merge` class (the pre-departure check, item 2); and the sign-ins the run will need. For each open operator task it applies item 2's act test for `agent`.

**The second screen** follows the first in back-to-back calls and is shown only when it has something on it. Each item is asked once; an unanswered one keeps its refusing value.

| On the screen | From | Asked as | Passed as |
|---|---|---|---|
| Each open `[decision]` task | `plan.decisions` | its options, the recommended one first, then `hold for me` (**Call 1**: a costly kind first, marked) | no flag: written on the task (**After the write**, item 2) |
| Each sign-in | `sign_ins`, and the composer's reading | `done \| skip` | `--sign-in <surface>=<answer>` |
| Each operator task doable now; each staging task ahead | `plan.operator_tasks`, each named by its `ref` | `skip`; `done` only if doable now; `agent` only where a grant will bind and the act test and `agent_recordable` both hold; pre-filled for a staging task (item 2) | `--operator-task <task ref>=<answer>` |
| "Set up this computer" | `setup.yes` | ONE yes for the list, each command shown | no flag: each command run as printed, before the write |
| Finished runs still holding a grant | `finished_grants` | ONE question, "end them", each run with its scope, closed date and last activity | no flag: on yes each run's printed command, then its report (**The report after an end**) |
| Worker command shapes not confirmed in this repo before | the derived shapes, less the stored ones | ONE yes or no for the set | `--shape "<command shape>"`, once per derived shape confirmed now or stored |
| The merges the plan lists | the composer's reading | ONE yes or no for the block, each merge shown with its listing; a mixed wish is a no | `--operator-merge <answer>`; `none-listed` where it lists none |
| Folders outside the repo the plan names | `plan.read_roots` | ONE confirm for the set | `--read-root "<abs checkout>"` |
| Uncommitted work in the base checkout beyond the plan's file | `base_state` | start from the last commit and leave it, or stop | `--base-changes leave` |
| A `branch` or `none` run on the checkout | `other_runs.ask` | start beside it, or stop | `--beside <run id>` |
| The usage fallback, only where `accounts.ask_fallback` is true | `accounts.fallback_choices`, then `none`, then `later` | which profile takes over; `none` is the operator's to give | `--usage-fallback none`, or the folder chosen; `later`: no flag (item 8) |

A checkout on `plan.read_roots_refused`, and a folder on `accounts.fallback_choices_refused`, is said with its reason and never offered. A stored shape not derived for this plan is never granted; a derived shape the last start holds is not asked again. `setup.start_service`, where not null, is run without asking (Preflight step 17, **What starts the watcher**). Where `setup.offer` reads no, no set-up is asked or run, and the reason is said. No set-up question is put twice in a session (Preflight step 15, **The runner's permission**). A command shape derived only AFTER this screen blocks the first worker, so it is asked at once, through the question tool.

**The write step** — one call: it creates the run, or nothing and says why. Every required answer is passed, one said without a question too; a second-screen flag is passed as its row says, else left out:

```bash
python3 scripts/loop-start.py write --base "<abs main checkout>" --plan <plan> --plan-seen <plan.digest> --path last --last-run <last_start.run>
python3 scripts/loop-start.py write --base "<abs main checkout>" --plan <plan> --plan-seen <plan.digest> --path standard --how-far <attended|merge|staging|production> --smoke <agent|operator> --executor-model <model> --executor-effort <effort> --peer-model <model> --peer-effort <effort>
python3 scripts/loop-start.py write --base "<abs main checkout>" --plan <plan> --plan-seen <plan.digest> --path architect --how-far <attended|merge|staging|production> --smoke <agent|operator> --executor-model <model> --executor-effort <effort> --peer-model <model> --peer-effort <effort> --delegate-model <full model id> --delegate-effort <effort>
```

Every later command takes the run's values from the `run:` lines, never from memory. The `left:` lines are what stays the composer's; across steps their order is **After the write**'s, not the print's. A stop after the journal exists removes nothing: its line says where it stopped, and the run is the Resume contract's.

**After the write**, in this order — the first worker starts once items 1 to 5 are done; items 6 to 9 are worked beside its build:
1. The `LOOP_NOTIFY` export and the identity write (their `left:` lines); a non-zero exit of the identity write is read by Preflight step 17, **The exit code is read, three ways**.
2. Each answered `[decision]` task: `Chosen: <option> (<date>); rationale: the operator's answer at the start`, written on the task in the worktree's plan copy and, once a grant is bound, recorded as the departure batch records one; one left open, or held for the operator: **Call 1**. An operator task's answer is applied by the pre-departure check's item 2 — each `agent` one by its `left:` line; with no grant bound — or in item 8's staging case — `agent` is a `skip`, said to the operator.
3. The card's read; the wake mode — Preflight step 10, **Wake-mode resolution** — its line the probe log's FIRST; then the card's receipt. All come before ANY spawn, the harness probe's included.
4. From step 5, **Confirm each chosen backend is installed and authenticated**: on an `architect=on` run the delegate's definition; on any path whose `peer_sign_in.state` is `unknown`, the codex check, before the first codex peer round. Then the worktree's toolchain, step 16's **Role settings shield** lines, and the harness probe — step 6, **Harness probe**. Beside it: the lessons consult (step 12) and the first task file.
5. The first spawn, after the probe has ended and its result is applied, started with the run's id and the pinned program from the `run:` lines and, under `router=on`, the reading's `router.bin`.
6. Under `router=on`, before the first codex peer round: Preflight step 15, items (b) and (c).
7. On every grant: the pre-departure check's item 2 `Stop:` lines, and its item 8's listing — on a production scope with the foreign departure read. On a scope that reaches a merge: its items 4 (its first part), 6 and 7. They are worked out and WRITTEN, never asked: the rung chosen is the operator's confirmation of items 6 and 7 as the composer reads them — each workflow's reading, the set of release files, and `Unpinned production accepted: yes` on each production path where the rung is through production. A write command not yet allowed is a late find.
8. The departure file: every `COMPOSER:` line replaced, then the lint, then the grant — the two commands as their `left:` lines print them (**The grant**: its warnings). A file that still holds a `COMPOSER:` line is never bound. Where the bound scope lacks `staging`, each staging task answered `agent` is first made a `skip` (off the summary's line, its item 2 line given a `Stop:` disposition, its answer changed), with no pre-approval. The printed `scope=` is the answers' ceiling: a scope the composer's check narrowed is bound with the tokens the completed file still marks `in`, and where none is left no grant is bound and the file is not used. A usage fallback named only now reaches the run before the grant binds, by the `left: fallback` lines, which are not printed where the second screen settled it.
9. **The start summary**, printed after the grant — after the first spawn where none binds — and waiting for no reply: what the run will do, by release group — each with its phase headings, the current one marked; the merges it will take; the operator tasks it takes; the deploy lines as read, an unpinned production step named as such; the role table, settings, caps and scope from the settings line; the account, the fallback, the router's state with `router.picks` and `router.skipped`, or why it is absent; the usage baseline from `accounts.usage` (**Usage checkpoint**); that `claude -p` draws on subscription limits; each command shape the workers hold, marked "approved now" or "approved earlier, at run <id> on <date>"; the production-affecting items ahead; what was narrowed; any run it started beside; what waits for the operator; each `plan.pending_hardening` task; one advisory line on the composer's context headroom (Preflight step 3).

**Late finds.** After the screens, anything that needs the operator is recorded as the pause it is — the must-pause pair, before anything is said (Notify-at-gate). If the run can go on without it: ONE chat line and one notice, and the run goes on with what does not depend on it; under a bound grant the `Waiting for you:` line and the watcher's repeated notice follow (**The reminder line**); with none bound, nothing repeats. If nothing can proceed: the question tool, at once. No answer is ever inferred: the refusing value stands until the operator answers. An answer that changes a line of a departure file already bound is applied as **Widening** allows: its same-scope correction where nothing has run under the grant and no restriction is lifted; else the line stands until its full re-departure. The file is never edited under its grant. A readiness failure the composer cannot fix itself is a late find (**Setup-remediation classification**).
