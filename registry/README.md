# The Agent Failure Registry

A public catalog of the ways delegated AI agent work fails, kept by the
Little Brother project.

Most systems publish their wins. This registry publishes the other half:
the failures, recorded while they were still expensive, each one converted
into a gate that binds the work that comes after it. An entry is not a
story about a bad day. It names a failure mode, shows what it looks like
from the inside, states what it costs, and gives the rule that answers it.
If the gate is not written down, the failure is not finished.

Every entry in the first set was recorded from real work in December 2026.
None of them were imagined, and several of them were recorded by the
system they describe, about itself.

## The entries

- **AFR-0001: Built but never merged.** The work shipped, everyone
  believed it, and the branch sat unmerged while the live product served
  the old version. Gate: done means live, verified on the production read.
- **AFR-0002: The empty branch.** A job fails in its first minute because
  an earlier partial attempt left an empty branch with its name. Gate:
  check the remote before filing.
- **AFR-0003: The report that reads better than the work.** A fluent
  summary written from the intention, not from the artifact. Gate: verify
  from the source, never from the report about the source.
- **AFR-0004: The claim repeated until it feels true.** A fact copied from
  summary to summary until it is load-bearing and wrong. Gate: reopen the
  source before repeating, or carry the uncertainty with the claim.
- **AFR-0005: Assets that never arrive.** The brief references files the
  builder cannot see, and the job improvises or stops. Gate: everything a
  job needs lives in the repository before the job is filed.
- **AFR-0006: Absence read as downtime.** Something is not where you
  expected it, so you conclude the system is down. It is running fine,
  somewhere you did not look. Gate: absence is not proof; the honest word
  is "unknown."
- **AFR-0007: The error body that became the file.** A fetch returns an
  error message instead of the file, and the pipeline pushes the error as
  if it were the document. Gate: sanity-check every fetched file before
  it is used.
- **AFR-0008: The filing that passed every check except the machine's
  first line.** Seven jobs verified perfectly on the sending side,
  rejected at intake over one header field. Gate: a job is not filed
  until the runner's own receipt for it has been read.

The full text of every entry, with its cost and its gate, is in
[REGISTRY.md](REGISTRY.md).

## How the registry grows

Entries are numbered in the order they are recorded, and numbers are
never reused. A failure you meet that is not listed here is a candidate
entry: the registry grows by sightings, not by theory. A candidate earns
its number when it has happened in real work, cost something real, and
produced a gate that can be stated in one paragraph and enforced.

## Citation

The registry is archived with the Little Brother releases on Zenodo.
Cite all versions (concept DOI, always resolves to the latest):
[10.5281/zenodo.25650335](https://doi.org/10.5281/zenodo.25650335).
The current deposit: DOI
[10.5281/zenodo.25650336](https://doi.org/10.5281/zenodo.25650336)
(release 2026.12.26, registry complete through AFR-0008).

Kept by Jequan Davis, Written In The Genome, as part of
[Little Brother](https://github.com/witg-labs/little-brother), a personal
AI operating system.
