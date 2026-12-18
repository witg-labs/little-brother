# Human in the Loop

Two working habits for any agent setup. They were adopted on 2026-12-18 after a comparison against OpenAI's ChatGPT Skydive, a real-time desktop agent. The product itself was passed on: handing an agent live control of your own screen trades away the control this whole system exists to keep. These two practices were worth keeping on their own merits, and they cost nothing.

## 1. Show the step, do not describe it

When a step belongs to the human (a dashboard only they can click, a code only they can enter, a browser takeover), send a screenshot with the exact control marked: a circle, an arrow, a highlight. A paragraph of directions makes the human hunt for the button. A marked image ends the hunt.

If you cannot mark an image, name the control by its exact on-screen label and give its position relative to a landmark the human can already see. Never send directions you have not checked against the current screen.

## 2. Show the brief before the run

Before any substantial delegated run (a browser task, a research pass, a build), show the human the brief as three lines:

- **Do:** the outcome, in the user's own words where possible.
- **Leave alone:** the explicit do-not-touch list.
- **Done looks like:** the checkable result that ends the run.

Ten seconds of correction before the run beats an hour of undoing after it. A run the human scripted themselves in the same message does not need the pause; the brief is already theirs.

## Why these two

Both habits keep the human in control without slowing the work down: the first at the moment of action, the second at the moment of commitment. Everything else in a real-time desktop agent (the live screen feed, the voice control, the reaction speed) is a product feature. These are method, and method travels to any agent, on any platform.
