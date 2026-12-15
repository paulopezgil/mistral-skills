# The learning path

The learning path is the human layer's plan: the ordered path the user will actually walk. It is a planning artifact, not a deliverable card: it defines what will be learned, in what order, and how each unit connects to the agent layer.

## Structure

One entry per **unit** (typically a chapter or concept group), each with:

- **Unit name** and source units covered (chapters, sections, slides).
- **Learning outcomes**: explicit and testable, phrased as "after this unit, you can ...". Outcomes, not topics, define the unit.
- **Layer mapping**: which agent-layer reference file(s) the unit feeds, or curriculum-only (soft skills, career content, biographies: they stay in the human layer).
- **Deliverables**: exercises, flashcards to create, concept-map nodes to add.

## Sequencing rules

- Sequence for humans, not for the source or the skill: **difficulty gradient** (prerequisites before advanced), **motivation before detail** (why the concept matters before its mechanics), explicit prerequisite units.
- Merge or split source units where it helps pacing; one session = one unit. A unit that cannot be taught and quizzed in one session is too big.
- Mark optional units (reference material the user may skip).

## Output

Record the path as `learning/learning-path.md`: a table of units in order (name, outcomes, source units, layer mapping, deliverables) plus a status column (todo / in progress / done) used by progress tracking.

## Validation

- Every source unit appears in exactly one unit (or is explicitly optional or skipped, with a reason).
- Every learning outcome is testable by a quiz question.
- The order respects prerequisites.
