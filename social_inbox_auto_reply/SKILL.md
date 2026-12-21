# Social Inbox Auto Reply

## Set up the check

- List every destination separately, such as a profile, a Page, an Instagram account and each message inbox, since access and consent differ per destination.

- Prove a harmless read on each destination before adding it to a recurring check. Leave a destination that returns a consent or permission error out of the recurring scope until the user completes that action and a fresh read succeeds.

- Agree the reply limits with the user before the first run, including language, what may be offered, and the topics that always wait for the user. Treat prices, promises and deadlines as needing the user's approval unless the user set a standing rule that covers them.

- Keep a state file with the last checked time and the IDs already handled for each destination, so a later run can tell new items from handled ones. Read the state file before writing it at the end of a run.

- Write the blocked destination exclusion and the completion rule below into the recurring job body itself when you create or update the job, because a fixed job body that still lists a blocked destination as required keeps producing failed runs even when each run checks everything else correctly.

- Check the job predicted connector permissions when you create or update it and list only the connectors for destinations actually in scope. When an existing job still requires a destination that is known to be blocked, bring the exact edit that excludes it to the user as one approval choice and apply it only after they agree. Do not silently rewrite a user created job, and do not explain the block again in place of that choice when whole runs keep failing on it.

- Treat a run that pauses before checking anything, because an account is disconnected or needs signing in again, as a job scope problem rather than a partial check. Body wording does not fix it while that connector stays in the saved scope, so the edit above must remove the connector as well as the destination, or split that destination into its own occasional check.

- After any such edit, read the saved job back to confirm the disconnected connector is gone, then confirm one run actually completes on the healthy destinations before calling it fixed. A saved edit alone does not prove the pause is over.

## Run each check

- Check each destination independently and finish the rest when one fails. Record the outcome per destination as checked, nothing new, replied, or blocked with the reason.

- Compare against the state file before replying, and skip anything already handled, plus ads, spam and automated promotional messages.

- Never claim every destination was checked when one was blocked, and word the report as the completion rule below directs.

## Reply within the limits

- Answer the person's own point in the language the user specified, and vary the wording so replies do not read as one repeated line.

- When a comment asks about a service or uses an agreed keyword, acknowledge it briefly in public and move the detail to a private message with one clear question.

- Read the reply back after sending where the connector allows it, and record its ID in the state file before reporting it as sent.

- Escalate to the user instead of replying when the message needs a price, a promise, a deadline, a complaint response or any fact the approved limits do not cover.

- Separate audience comments and messages from replies by shops and prospects the user is in a sales conversation with. Audience items may be answered within the approved limits, but a shop or prospect reply is never answered on the user's behalf, even when it looks simple, since it can carry price, timing or negotiation. Report it to the user untouched with what the shop said.

## Handle a blocked destination

- Treat a consent or permission error as a user action, not a transient failure. Do not retry the same blocked destination repeatedly within one run.

- Report the block to the user once with the exact action only they can take, then keep later runs silent about that same block while the other destinations keep being checked.

- Report the block again only when it changes, when the user asks, or when it starts affecting replies the user is waiting for.

- Add the destination back only after the user says the action is done and a harmless read succeeds. A scheduled retry alone does not prove access is restored.

- When the consent card or setting cannot be found where the instructions say, stop repeating those instructions and stop sending the user hunting through app settings. Say the limit in one line, offer the approved fallback route for reading only, and keep replying on the healthy destinations.

- Never present a read only fallback, such as reading numbers or comments another way, as covering replies on the blocked destination. Name what it can read and what still waits for consent.

## Define a completed run

- Treat a run as completed when every unblocked destination was checked, replies within the limits were sent or escalated, and the state file was updated. A known consent or permission block on an excluded destination makes coverage partial, not the run unfinished.

- Word the final report of such a run as a completed check with partial coverage naming the blocked destination. Do not describe it as incomplete, unfinished or failed, since that wording is what marks the run as a failure and hides that the healthy destinations were checked.

- Reserve an unfinished report for work that genuinely remains, such as an unblocked destination that could not be read, a reply whose send outcome is unknown, or a state file that could not be updated.

## Report and keep state

- Stay silent on a run with no new human comment, message or shop reply when the user asked for silence. Send a short report when a reply went out or a shop reply was escalated, saying what arrived and what was answered or left for the user.

- Update the state file at the end of every run, including partial runs, so handled items are never answered twice and blocked destinations stay marked with their reason and first seen date.

## Available connectors

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for profile and Page posts, comments and replies.

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for posts, reels, comments and insights.

- [Instagram Messages](/opt/hatch/connectors/instagram_messages/CONNECTOR.md) for reading and sending Instagram direct messages.

- [Messenger](/opt/hatch/connectors/messenger_read/CONNECTOR.md) for reading and sending Messenger conversations.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Review the replies sent each week with the user and tighten the approved limits from the questions that actually arrived.

## Thinking, errors and balance (GitHub hunt 2026-12-21)
- Plan before spending: one-line goal + steps, then execute; small test first, verify with fresh evidence, then batch.
- Systematic debugging: reproduce, root cause, one hypothesis at a time; no patch-stacking, no "done" without proof read back.
- Save balance: summaries/diffs first, full files on demand, reuse templates/library before generating, short reports, exact counts, stop when goal met.
- External skills/code: licence + source + permissions checked before any install; ideas adapted in our own words.
- Full list: `~/workspace/bibo-digital/مهارات-github-تفكير-وفيديو-ورصيد-2026-12-21.md` and the video skill section "GitHub skills hunt".
