# Quickstart: your first ten minutes

You have cloned the repo. This page gets a working agent running on whichever platform you use. Every route below ends at the same place: the setup interview in `INTERVIEW.md`, run by the agent, one question at a time.

## Already running the Hard Memory template?

If you already use the [Hard Memory template](https://github.com/witg-labs/hard-memory-template) (the memory-and-rules substrate by the same author), do not start over. Little Brother is the operating system that runs on top of that substrate: your existing AGENTS, SOUL, USER, and MEMORY files stay exactly as they are, and you adopt only the layers you are missing.

Tell your agent:

> I already run the Hard Memory template. My existing memory files are the source of truth and are not to be rewritten. Audit them against Little Brother's CORE_RULES.md, tell me which layers I already have and which I am missing (setup interview, handoff contract, branch verifier, memory linter, modules), and propose adopting the missing ones, one at a time, for my yes or no.

The usual outcome: your memory and rules carry over untouched, and you add the interview protocol for future changes, the linter for your commits, and whichever modules fit. If you are starting from zero, ignore this section; the interview below builds the memory from scratch, and the Hard Memory template remains available afterward as a deeper reference for registers, people files, and evidence standards.

## The universal first prompt

Whatever the platform, the conversation starts with these words (attach or paste the files named in your platform's steps first):

> You are setting up as my personal agent using the Little Brother system. Attached are its core files: CORE_RULES.md, INTERVIEW.md, and the five blank memory templates (AGENTS, SOUL, IDENTITY, USER, MEMORY). Read CORE_RULES.md first and follow it from now on. Then run the setup interview from INTERVIEW.md at Express depth unless I ask for more. Ask one open question at a time, record my answers in my words, and show me each memory file as you draft it. Nothing goes live, and no rule activates, until I say yes. When the interview is done, give me back the five filled files so I can save them as the start of my memory folder.

If the agent starts asking rapid-fire questions, producing a summary instead of interviewing, or inventing facts you did not give it, it has not absorbed CORE_RULES.md. Say: "Stop. Re-read CORE_RULES.md, then continue the interview." The system expects to be corrected; that correction habit is the whole maintenance model.

## Claude (Tier 2, the reference setup)

1. Create a Project for your agent. Put the five templates and CORE_RULES.md in the project's knowledge, and paste the universal first prompt as the first message.
2. Run the interview. As files are filled in, replace the blank templates in the project knowledge with your filled versions.
3. Ongoing: start each session in the project. Your filled files are the memory; keep the only master copies somewhere you control (a folder, a private repo), and update the project copies when they change.
4. If your Claude setup has tools, files, or scheduling, you are at full Tier 2: the linter, the handoff contract, and delegated builders all apply as written.

## ChatGPT (Tier 2, close second)

1. Create a Project and add the same files to it.
2. Paste the universal first prompt. Run the interview in that project.
3. Turn on memory features if your plan offers them, but treat your files as the real memory regardless: platform memory is a convenience layer, the files are the record you can inspect, correct, and move.
4. Download the filled files at the end of the interview and keep your master copies outside the platform.

## Gemini (Tier 2 for research-heavy use)

1. Put the repo files in a Drive folder. Start a chat, attach CORE_RULES.md, INTERVIEW.md, and the templates (or point the chat at the folder where your setup allows it).
2. Paste the universal first prompt and run the interview.
3. Gemini's strength is the research lane: Drive, and NotebookLM for turning sources into briefings and media. Lean on it there. Its agent and scheduling features are thinner than the reference setup, so expect to drive delegation more manually.

## Perplexity (Tier 1 in full, Tier 2 in part)

1. Create a Project and add CORE_RULES.md, INTERVIEW.md, and the five templates as Project sources. Put a short pointer in the Project instructions: read CORE_RULES.md first, follow it, and run the interview one question at a time. The full rules live in the uploaded files, not pasted into the instructions.
2. Paste the universal first prompt and run the interview in that Project. Perplexity Computer, on the tiers that offer it, can create and update the Project's files as the memory fills in.
3. Know the limit before you rely on it: no local file tree, no git, no running the linter or verify scripts, and no scheduled background checks of your own design. The verification gate is a habit Perplexity follows there, not machinery it runs. Its strength is cited web research, so it works best as the research lane inside the system. The home base is still an agent that can read and write files and run tools.

## Grok (Tier 1)

1. Start a chat and attach CORE_RULES.md, INTERVIEW.md, and the templates.
2. Paste the universal first prompt and run the interview.
3. Expect the memory and interview layers in full, and the automation layer only partially: no persistent files between chats unless your setup provides them, so end each significant chat by asking for the updated memory files and saving them yourself.

## Local or open-weight models (Tier 1, maximum privacy)

1. Use a front end that can load files into context or a project folder.
2. Same prompt, same interview. Weaker models need the verification rules more, not less: keep the linter in your routine (`python3 tools/memory_lint.py memory`) because the agent checking its own work is also the weaker model.
3. Nothing leaves your machine, which for some people is the entire point.

## After the interview, whichever platform

- Save the five filled files as your master memory folder. That folder is your system; platforms come and go.
- Run the linter against it before you rely on it.
- Pick one module at most to start. Defaults exist for a reason.
- When the agent gets something wrong, correct it once, in plain words, and have it record the correction in the file it belongs in. That single habit is the maintenance plan.
