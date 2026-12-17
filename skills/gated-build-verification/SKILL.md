---
name: gated-build-verification
description: Verify a delegated build gate by gate, recomputing each gate from the artifacts themselves rather than accepting the builder's report.
---

# Gated Build Verification

## Recompute each gate from the artifacts

- Read gate numbers from the branch files and output data themselves, never from the completion report alone. The report is a set of claims to check, the same way a reported commit hash is checked against the remote.
- Recompute any claimed pattern before accepting it. A claim of steady improvement fails when the values worsen at any step, and a variance or error of exactly zero fails when it is zero by construction rather than by measurement.
- Compare old and new results side by side for every gate that claims an improvement. A gate run only on the new build, with no baseline, is unproven rather than passed.

## Check scope and counts against the brief

- Compare delivered scope against the brief's target before judging quality, reading the coverage fields in the output data. A whole-system target shipped with partial coverage fails the gate however good the covered part looks.
- Count what actually ran for each gate and compare it with the count the brief required. A gate that required 35 samples and ran 3 is an under-run, even when the 3 look good.
- Check engagement before accepting an equality result: when new and old outputs are identical, require proof the new path actually ran (new records matched, new code paths hit). An unengaged path also produces identical output.

## Audit the harness before judging the build

- Cross-check test fixture labels against the authoritative source for those fixtures before treating a wrong result as a build defect. Mislabeled fixtures produce wrong verdicts that belong to the harness.
- Confirm the harness feeds complete input. Truncated or filtered fixtures starve the code under test and mimic quality failures.
- Name a suspected harness bug as a hypothesis, with the cases it explains, and rerun those cases after the harness fix before changing the verdict on the build.

## Require an explicit verdict per gate

- Close every gate with one PASS or FAIL line stating the criterion and the measured number beside it. Bare numbers, failure lists without verdicts, and narrative summaries are not gate results.
