# How This Breaks

Every gate in this system exists because a specific failure already happened. This page is the failure gallery: what each one looks like from the inside, what it costs, and the rule that answers it. If you adopt the template, expect to meet all of these. They are not edge cases; they are the weather.

## 1. Built but never merged

**What it looks like:** the builder finished, the report is filed, everyone believes the work shipped. The branch sits on origin, unmerged, while the live product keeps serving the old version. It is discovered days later, usually by the owner asking a plain question: "Did this ever update?"

**The cost:** the work exists and does not exist, and every decision made in the meantime assumed it existed.

**The gate:** done means live. Every delegated job gets a landing check that watches for the branch, verifies it, merges it, and reads the live result. A job is not closed by its report; it is closed by the merge and the production read.

## 2. The empty branch

**What it looks like:** a job fails in the first minute because a branch with its name already exists, created empty by an earlier partial attempt. The retry refuses to touch it, correctly, and the job quietly never runs.

**The cost:** a full cycle lost to a name, and a failure message nobody reads because the job "was filed."

**The gate:** check origin before filing. If the name is taken, file under a fresh name and say why in the brief. A refused build is a success of the safety rule, not a reason to force it.

## 3. The report that reads better than the work

**What it looks like:** a fluent summary says the checks passed, the counts matched, the page rendered. Some of it is true. The summary was written from the intention, not from the artifact.

**The cost:** trust compounds in the wrong direction. Every unverified claim you repeat becomes a fact in your own notes.

**The gate:** verify from the source, never from the report about the source. Hashes are compared character for character against origin. Counts are recounted. The served page is read at the character level. A report is evidence of what the builder believed; the source is evidence of what happened.

## 4. The claim repeated until it feels true

**What it looks like:** a number, a date, a status gets copied from summary to summary. Each copy raises its confidence and lowers its connection to wherever it came from. By the third retelling it is load-bearing and wrong.

**The cost:** decisions built on it, and a correction that has to chase every copy.

**The gate:** before repeating a fact someone will act on, reopen the source it came from. If the source cannot be reopened, the claim travels with its uncertainty attached, or it does not travel.

## 5. Assets that never arrive

**What it looks like:** the brief references files the builder cannot see, because they live on the owner's machine, in a chat, in a folder the container never receives. The job stops at its gate, or worse, improvises replacements.

**The cost:** a wasted run, and the temptation to accept the improvisation because it looks close.

**The gate:** everything a job needs lives in the repository before the job is filed, encoded if necessary, with checksums. If an input is missing, the correct outcome is a stopped job and a named gap, never a synthetic substitute.

## 6. Absence read as downtime

**What it looks like:** a branch, a job, or a result is not where you expected it, so you conclude the worker, the runner, or the service is down. Meanwhile it is running fine, somewhere you did not look.

**The cost:** wrong status reports, duplicate work filed on top of running work, and a reputation for crying wolf with your own system.

**The gate:** absence is not proof. The honest word is "unknown," and the correct move is to ask for the status from the place that has it. Never let a missing result write a conclusion.

## The pattern underneath

Every failure above is the same failure wearing different clothes: a claim outran its evidence. The whole system, the briefs, the gates, the landing checks, the receipts, exists to keep those two things in that order. Evidence first, claim second, and the claim never gets to be louder than what was actually checked.
