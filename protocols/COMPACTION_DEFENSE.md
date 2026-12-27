# Compaction Defense

Long conversations with an AI agent eventually hit a size limit, and the platform compresses them: older turns are replaced by a summary, and the conversation continues from the summary. This is called compaction, and it is not free. This protocol is how the system keeps compaction from costing anything that matters.

## What compaction actually costs

Three separate costs, and only the first is obvious:

1. **The summary pass.** Compressing a long conversation is itself a large model operation, paid in the same currency as the work.
2. **The detail the summary drops.** A summary is a retelling, not a copy. Exact numbers, identifiers, wording decisions, and the reasoning behind a ruling are the first things a retelling loses.
3. **The recovery work.** After compaction, the agent (or the human) re-reads files and re-asks questions to rebuild what the summary dropped. This cost is paid quietly, in the turns after the event, and it is where summary errors enter the record: a dropped detail gets reconstructed from plausibility instead of from the source.

A system that carries its state in the conversation pays all three, every time. A system that carries its state in files pays almost none of them.

## The principle

**The chat is disposable. The files are the state.**

Anything durable, a decision, a status, an identifier, a verified outcome, belongs in the system's files at the moment it becomes true, not in the conversation that produced it. A conversation is a workbench. Nobody expects the workbench to be the archive.

## The four rules

**1. One intake, many workbenches.**
Keep one conversation for intake and verdicts: receiving work, making decisions, accepting results. Work that will run long gets its own conversation, scoped to its topic, started when the work starts. A single thread that carries every topic of a busy day is the thread that compacts, and it compacts carrying state from all of them.

**2. Close out at completion, not later.**
When a piece of work lands, write its state into its file in the same pass: the status, the identifiers, the receipt, the one open question. Do not leave state in the conversation for a nightly process to find. A scheduled sweep is a backstop for what discipline missed, never the mechanism itself.

**3. Pointer briefs, not summaries.**
When work must move between conversations, or a conversation must continue past its natural end, hand over pointers, not a retelling: the file that holds the state, the receipt that proves the outcome, the record IDs, and the single open question. A pointer brief is short because it carries no detail. It loses nothing because the detail never left the files.

**4. Measure by what a fresh start loses.**
The defense is working when a brand-new conversation, given only the files, starts at the same strength as the conversation that did the work. Test it that way: if a fresh session has to ask what happened, the state was in the chat, and rule 2 failed somewhere. Fix the file, not the summary.

## What this does not do

Compaction is the platform's mechanism. It cannot be switched off, configured away, or negotiated with, and a long enough single thread will always reach it. This protocol does not prevent compaction. It makes compaction a non-event: the summary can drop whatever it likes, because nothing it carried was the only copy.

It also does not replace the memory layer. It is the discipline that keeps the memory layer complete: memory written at landing is memory the sweep never has to reconstruct.

## Failure modes

- **The marathon thread.** Every topic routed through one conversation because it is convenient. The fix is routing at the start of the work, not after the thread is already heavy.
- **The deferred write.** "I will file that later" is how state ends up living only in a chat. Later is after the compaction.
- **The narrative handoff.** A long, careful summary written by hand feels thorough and costs like a compaction, with the same losses. If the handoff is longer than the list of files it points to, it is a summary wearing a brief's clothes.
- **Trusting the summary.** After a compaction, treat every specific in the summary as a lead, not a fact, and check it against the files before acting on it. The summary's confidence is not evidence.

## Where this sits in the system

Compaction defense is a companion to the automation layer (protocols/AUTOMATION.md): the sweep and the receipts watcher are the backstops, and this protocol is the discipline that gives them less to rescue. It assumes the memory layer and the receipts exist. Without files worth pointing to, a pointer brief points at nothing.
