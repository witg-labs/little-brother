# Evidence Levels for Memory

Most memory systems store facts flat: a thing the user said, a thing a
source said, and a thing the agent inferred all sit in the file with the
same weight. That is how a guess becomes a fact. It gets written once,
read back as memory, and cited by the next ten entries.

Little Brother grades every stored fact by how much checking stands
behind it. The level travels with the fact, in the entry itself, as
`(L<level>, source, YYYY-MM-DD)`. Anyone, human or agent, can see at a
glance how far a fact may be trusted and what would raise it.

This scale is identical in the Hard Memory template
(`modules/evidence-levels/` there). Same levels, same meanings, in both
repos, so a fact graded in one system reads the same in the other.

## The scale

| Level | Name | Meaning |
|---|---|---|
| L0 | Unverified | Agent-inferred, extracted, or still in staging. Never citable as a source for anything else. |
| L1 | Stated | The owner stated it. Recorded with the date it was stated. |
| L2 | Corroborated | Stated, and a second, independent source or record agrees. |
| L3 | Verified | Checked against a primary source or record, or by a live verification run, with the source and the check date recorded. |

## Promotion rules

1. A fact enters memory at the level its evidence earns, never higher.
   An agent extraction enters at L0. A fact the user states enters at
   L1. Nothing enters at L2 or L3 without the second source or the
   check actually happening.
2. A fact promoted out of a staging or intake area enters at L1 at
   minimum, because the user approved it at the gate. It enters at L3
   only when the gate check ran against a primary source or record,
   not against another summary.
3. Raising a level is a dated act. When a fact is corroborated or
   verified, update the level, the source, and the date in the entry.
   The entry records what changed, the same way a changed fact records
   what it superseded.
4. L0 facts are leads, not memory. They live in staging, topic files,
   or a clearly marked unverified section. They are never quoted to
   the user or to another agent as established, and never used as the
   source for another entry.

## Demotion and conflict

1. When a stronger source contradicts a stored fact, the fact is
   demoted or replaced at once, and the entry records what it
   superseded. A correction from the user demotes any level: the
   user's word about their own life outranks a record about it until
   the record is checked.
2. When two sources conflict and neither is clearly stronger, both
   claims are kept, the conflict is named in the entry, and the level
   drops to the lower of the two until the conflict is resolved.
   Conflicts are shown, not smoothed.
3. A fact whose source can no longer be found drops to L1 at best
   (stated, source lost) and is flagged for re-verification by the
   freshness check.

## Where the level lives

- `memory/MEMORY.md`: append the level to the entry, in the same
  parenthetical as source and date.
- People and topic files: the same parenthetical on any fact that
  carries a source.
- Registers: a `level` column, next to the source and verified date,
  on any register holding facts someone will act on.

## Worked example

A website lists a man's birth year as 1902. The agent extracts it into
staging: L0, a lead. The user confirms the year from family knowledge:
the entry is promoted at L1, source "stated by user", dated. The
signed draft card is then read and agrees: the entry rises to L3,
source "draft card, signed 1942", with the check date recorded. If a
census later shows 1903, both years stay in the entry, the conflict is
named, and the level drops until a stronger record settles it.
