# The Agent Failure Registry

A living catalog of the ways delegated agent work fails, kept by the Little Brother project. Each entry names a failure mode, shows what it looks like from the inside, states what it costs, and gives the gate that answers it.

Entries are numbered in the order they were recorded, and the numbers are never reused. A failure you meet that is not listed here is a candidate entry: the registry grows by sightings, not by theory. Every entry in the first set was recorded from real work in December 2026, not imagined.

## AFR-0001: Built but never merged

**What it looks like:** the builder finished, the report is filed, everyone believes the work shipped. The branch sits on the remote, unmerged, while the live product keeps serving the old version. It surfaces days later, usually when the owner asks a plain question: "Did this ever update?"

**The cost:** the work exists and does not exist, and every decision made in the meantime assumed it existed.

**The gate:** done means live. Every delegated job gets a landing check that watches for the branch, verifies it, merges it, and reads the live result. A job closes on the production read, never on its report.

## AFR-0002: The empty branch

**What it looks like:** a job fails in its first minute because a branch with its name already exists, created empty by an earlier partial attempt. The retry refuses to touch it, correctly, and the job quietly never runs.

**The cost:** a full cycle lost to a name, and a failure nobody reads because the job "was filed."

**The gate:** check the remote before filing. If the name is taken, file under a fresh name and say why in the brief. A refused build is the safety rule working, not a reason to force it.

## AFR-0003: The report that reads better than the work

**What it looks like:** a fluent summary says the checks passed, the counts matched, the page rendered. Some of it is true. The summary was written from the intention, not from the artifact.

**The cost:** trust compounds in the wrong direction. Every unverified claim you repeat becomes a fact in your own notes.

**The gate:** verify from the source, never from the report about the source. Identifiers compared character for character against the remote. Counts recounted. The served page read at the character level.

## AFR-0004: The claim repeated until it feels true

**What it looks like:** a number, a date, or a status gets copied from summary to summary. Each copy raises its confidence and lowers its connection to wherever it came from. By the third retelling it is load-bearing and wrong.

**The cost:** decisions built on it, and a correction that has to chase every copy.

**The gate:** before repeating a fact someone will act on, reopen the source it came from. If the source cannot be reopened, the claim travels with its uncertainty attached, or it does not travel.

## AFR-0005: Assets that never arrive

**What it looks like:** the brief references files the builder cannot see, because they live on the owner's machine, in a chat, or in a folder the builder's environment never receives. The job stops at its gate, or worse, improvises replacements.

**The cost:** a wasted run, and the temptation to accept the improvisation because it looks close.

**The gate:** everything a job needs lives in the repository before the job is filed, encoded if necessary, with checksums. A missing input produces a stopped job and a named gap, never a synthetic substitute.

## AFR-0006: Absence read as downtime

**What it looks like:** a branch, a job, or a result is not where you expected it, so you conclude the worker, the runner, or the service is down. Meanwhile it is running fine, somewhere you did not look.

**The cost:** wrong status reports, duplicate work filed on top of running work, and a reputation for crying wolf with your own system.

**The gate:** absence is not proof. The honest word is "unknown," and the correct move is to ask for the status from the place that has it.

## AFR-0007: The error body that became the file

**What it looks like:** a fetch returns an error message instead of the file: a rate-limit notice, a 404 body, a login page. The pipeline never looks at what it fetched, so it edits and pushes the error text as if it were the document. Recorded 2026-12-20, when this registry's own first push overwrote the project README with an API rate-limit message.

**The cost:** a public-facing file destroyed by its own tooling, plus the repair cycle, plus every reader who met the error instead of the project.

**The gate:** sanity-check every fetched file before it is used or pushed: expected first line, expected markers, a size in the sane range. A fetch that fails its check stops the pipeline. It never flows through it.

## AFR-0008: The filing that passed every check except the machine's first line

**What it looks like:** seven bridge jobs carrying a full fix program are written, pushed to the bridge inbox, and verified on origin: the files are listed in the inbox and the remote head matches the reported SHA, character for character. Every verification the system prescribes for a filing passes. The runner rejects all seven at intake. The header line read "BASE: main @ <sha>", pinning the baseline into the field; the runner's parser accepts a plain branch name only. The rejection reports sit in the reports folder for a day, unread, because the verification habit covered the send and never the arrival. Recorded 2026-12-25, in the live system this registry was taken from.

**The cost:** a day of fix-program latency on seven jobs, and a false status ("sent to the runner, landing report owed") carried in memory and repeated to the owner as if it were the state of the work.

**The gate:** a job is not filed until the runner's own receipt for it has been read. Intake rejections are reports, and reports are read on the next check after filing, not when the owner asks. Header fields are written to the consumer's parser spec, never embellished for the human reader; pins and annotations live in the body. AFR-0003 is the cousin: the report that reads better than the work. This one is the mirror image, a brief that read better than it parsed.
