# Mockup brief

Read this whole file before making any mockup that `/explore` offered. It says what the options are, what each must be, how they are made, and what record is left in the repo.

A declined offer writes nothing: no file, no README.

## Read first
- Who uses the thing, and what they come to it to do.
- The project's design doc — `docs/design-system.md`, or the one `AGENTS.md` names — and the existing screens.

Where the project has a design system, every option sits on it and the options differ in structure. Where it has none, they may differ in look as well.

## The options: wildly different directions
- Each option is a direction of its own: a different idea of how the thing is organised or how it is used. All of them differ from each other, the safe one included. None is another option recoloured or toned down.
- Make four by default. At least two are ambitious, and at least one is safe and conventional.
- Four is a default, not a cap: add a direction you have a strong idea for. A number the user asks for wins.
- Build them so their parts can be combined: the user may pick one, or take parts of several.

## What every option must be
The six points below are fixed wording; under each is what it means in practice.

1. **Beautiful, clean and polished.** Finished work, not a wireframe: things line up, spacing and type are consistent, colour is used with intent, and nothing is left as a placeholder.
2. **Ambitious for at least a few of the options.** An ambitious option takes a real risk — a new layout, a new way of working through the task — and is not a safe option with more decoration.
3. **Not dense, with room to breathe.** Generous space around and between groups. Show less at once before making anything smaller; when a view feels full, move something out of it.
4. **Separators where needed.** A rule, a gap or a change of surface where one group ends and the next begins — and none where the spacing already says so.
5. **Never everything dumped in one long section.** Split the content into named parts in a clear order — sections, tabs, steps or panels — so a thing is found without scrolling past everything else.
6. **Fitted to what is being designed.** Each option suits this thing and these users, in its look and in its form: a terminal screen is mocked as a terminal screen, a document as a document, a phone screen at phone width.

Content looks real and is invented: believable names, numbers and dates. No lorem ipsum, and no real person, email, account or secret. Show at least one awkward case — long text, an empty state, or many items.

## Medium
Use the best medium your tool offers — an artifact, a canvas, a design tool, a rendered preview. Where it offers none, write one self-contained HTML file per option: it opens from disk, with no build step and no network fetch, its styles, scripts and images inline.

## The record
In every medium, write `<slug>-mockups/README.md` under the `docs/design/` of the app the work belongs to, beside that app's design doc — or under the repo root's `docs/design/` where the repo has no app folders. Fallback HTML files live in that folder. Write the README before showing the options. It says:
- what was mocked, and for which exploration;
- for each option: its letter, its name, one line, and where it lives (a file or a link);
- that the data is invented.

After the choice, add the chosen option, the date and why. A mix is recorded as what was taken from which option. The rejected options stay listed.

```md
# Clinic booking screen — four mockups
For the exploration `.cursor/plans/explore-clinic-booking.md` (2026-03-02). All data is invented.

| Option | Direction | One line | Where |
|---|---|---|---|
| A | Week grid | the week as a grid; a booking is a block you drag | `a-week-grid.html` |
| B | Conversation | one question at a time, the answer books the slot | `b-conversation.html` |
| C | Timeline | each practitioner is a lane; gaps are what you see | `c-timeline.html` |
| D | Form | the safe one: a short form, then a confirmation | `d-form.html` |

Chosen 2026-03-03: B, with C's lanes as its "pick a time" step — fewest steps for a first visit, and the lanes show who is free.
```

When you remind the user to commit the exploration scratch, name this folder with it: the recorded choice points into it.

## Before showing
Read each option against the six points, and the set against "wildly different directions". Where your tool can render an option, look at it, and fix what you see.

## Presenting
Show the options with one line each on what it bets on and what it gives up, then your recommendation. Say that parts can be combined. Then wait: the user picks one, or a mix.
