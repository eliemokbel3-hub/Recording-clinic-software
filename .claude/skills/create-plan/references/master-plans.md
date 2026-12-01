# Master plans

Read this whole file when a run writes a master plan, writes a plan whose `Parent plan` is one, or reviews one. When a master is proposed, and what it holds: `/create-plan` Step 0.2.

## The check
Every master is checked as a plan before any stage plan is written; it is saved whether or not the check runs. One pass, no rounds, five tests:

1. **Coverage.** Every Agreed Scope item is in exactly one stage's `Covers:`, or is Deferred or Excluded.
2. **`Alongside:` and `Not with:`.** Each claim is read against the code and — where an exploration was consumed — its file lists: files two stages both change; registries each stage adds an entry to — a changelog, a briefing, a sweep or limits table — which are named on the master as shared, with how the later merge resolves; numbered artefacts such as migrations; and what one release ships.
3. **`Depends on:`.** No cycle; a stage that waits on its own exploration, or on another stage's result, says so.
4. **Decisions.** A decision that binds more than one stage is on the master once, and each open proposal is on a stage's `Settle at planning:` line. Where there is no exploration file, the master itself holds what a fresh stage session needs.
5. **The outcome**, stated as two separate claims: which plans can be written now, and at the same time; and which must not be built at the same time.

Show the corrections, then apply them. Ask only where a correction adds, merges or reorders a stage, or reverses a decision the operator recorded. Then write one dated line in the master's `Current State / Handoff Note`: what the check corrected, and the outcome. `Review History` is not written — the check is not a review round.

Under a headless or loop invocation the check runs and asks nothing: a correction that needs an answer is written as an open point in that note. The offer is not made; the prompts are printed.

Then name the cross-family pass, `/peer-loop plan review`, in one line, with when it pays: four or more stages, or stages built at the same time under away grants.

## The offer
Asked once, after the check, through the host's question tool where it has one: write the stage plans in separate sessions now — all that can be written at the same time, or one — or not now. Declining starts nothing.

- Only a stage that can be planned now is offered a session. One that waits (test 3) is named with what it waits for and gets none.
- Where the host gives the agent a tool that starts a separate session the operator can open, a yes starts a session per plan, each given the brief. Where it does not, a prompt per plan is printed, with which may be pasted at the same time.
- A started session must be able to read the master and, where one was consumed, the exploration. Where it would not share this checkout, they are committed first — ask before committing.

## The brief
The brief is also the printed prompt. It gives:
- the host's command for `/create-plan`;
- the path of the master, and of the exploration where one was consumed — it names no file that does not exist;
- the stage, by name, and the master as the plan's `Parent plan`;
- that the master is not edited;
- that on saving, the session reports the plan's path, where it was saved (the checkout or branch, and the commit if there is one), the files its tasks name, and anything that contradicts the master;
- the sibling plans being written at the same time.

## Who keeps the master
The session that wrote the master keeps it. Each stage plan is its own run of `/create-plan` and records the master as its `Parent plan`.

**A stage session** — started from the offer, or told that another session keeps the master — edits nothing on the master and ends with its report. Any other run that saves a stage plan lists it on the master: its path on its stage line and on the `Follow-up plans` line, where `/load-plan` looks; `/create-plan` Step 4's commit line then names both files.

**On a report**, the master's session writes the path on the stage line and on `Follow-up plans`, re-reads test 2 against the reported files, corrects the master, and says what changed. The stage's `Plan written` box is ticked only when the plan the report describes is in the master's own checkout: the file opens at that path and, where the report names another checkout or branch, it is the reported revision — the same commit or the same contents. An older file at that path does not count. Until then the line also names where the plan is (the branch or checkout reported), and the session asks before it brings the plan over.

A report is the stage session's closing message. Where the host does not carry it to the master's session, the operator pastes it there, or says the plan is saved and that session reads the saved plan itself.

**The exploration file** is kept until the last stage plan is written: the offer to delete it is not made after a master, nor after a stage plan that is not the last.
