# Novel continuity graph · JSONL v1

[Commands and examples](README.md) · [Change file 1](example/01.jsonl) · [Change file 2](example/02.jsonl) · [Generated output](example/graph.jsonl)

## Authority and identity

The graph is a derived index. Follow the active project's rules and the [shared order of authority](../../Shared/base_narration_instructions.md#continuity-and-authority). Resolve conflicts using player instructions and corrections, current play, applicable saves, project profiles and rules, then relevant original canon. A graph row has only the authority of its source. Record a player correction in approved Markdown before indexing it. Never create a player decision, dialogue or private thought to fill a gap.

One graph covers **one exact project name and one run**. The full identity of a record is `(project, run, id)`. A shared name, appearance or canon source creates no link across runs. Keep a crossover in its own project. Record the permitted editions, cutoffs and scope of every collection in the project index. A replay or fork has a new run ID and its own graph.

Give each character, group, item, place, event, scene, obligation or other recurring subject a stable ID. A change of title, allegiance, owner or location usually changes an edge. Use names and aliases only for lookup. If an alias is secret, store who learned it as a POV edge. An index label alone confers no knowledge.

## File contract

Use UTF-8, one JSON object per physical line, LF on write and a trailing newline. Escape newlines inside strings. Blank lines, duplicate keys, comments, unknown record types and extra fields are invalid. Locally declared IDs, node kinds and predicates match `[a-z][a-z0-9_.-]*`. All text fields must be nonblank. Node and edge IDs share a namespace and are never reused.

There are two representations.

- **Reviewed input** uses one `changes/NNNN.jsonl` per logical save. Exactly one `save` row comes first. Every row specifies `lines`. The header supplies the default `path`. Override it on individual rows to cite another file. Omit `sha256`.
- **Compiled output** concatenates validated blocks in order. Every row has an explicit `path`, `lines` and `sha256`. A `save` row supplies version, project, run and number until the next header. The compiler sorts object keys and preserves row order. Keep the whole file when querying. A lone matching line has no checkpoint context.

| `type` | Additional required fields | Meaning |
| --- | --- | --- |
| `save` | `v` integer 1, `project`, `run`, `save` nonnegative integer | Boundary of a baseline or completed checkpoint. Cite the identity or handoff. Optional `inherits` selects shared canon. The first number defines earliest coverage. Subsequent numbers increase by one. |
| `node` | `id`, `kind`, `name` | Entity declared before use. Optional `aliases` is an array of strings. Use `kind: character` for POV holders. |
| `edge` | `id`, `subject`, `predicate`, `layer`, one of `object` or `value` | A directed claim. Subject and object are node IDs. Value is literal text. Story edges may specify `overrides`. Only POV edges also require `holder`, `stance` and `basis`. |
| `end` | `target`, `reason` | Closes one active edge by ID. Reason is `changed`, `resolved`, `corrected` or `withdrawn`. Cite the change. |

A change file may use `"extract":true` in place of both `object` and `value`. Python copies the exact normalized excerpt into `value` and removes `extract`. Use this only for intentionally quoted material, such as a short player-supplied line. An entire paragraph can include details a listener never heard.

**Evidence** uses a repository-relative path with forward slashes and a one-based inclusive pair `[first,last]`. The target is a nonblank Markdown passage. Count physical lines, including blanks and table separators. The digest is the lowercase SHA-256 hex of the selected UTF-8 lines joined by LF, without an additional final newline. The reader strips a leading UTF-8 BOM and normalizes line endings. The digest covers the passage, not unrelated edits elsewhere in the file.

Cite the passage that supports this particular claim. To represent several grounds for a complex conclusion, create an event node and individual edges with their own citations. Project evidence under `Projects/` must match the selected project. The curator must confirm the scope of shared sources. Avoid templates, duplicate exports, unsupported deductions and research from another adaptation.

## Shared canon inheritance

A story can reference several **read-only canon graphs in the same repository**. A parent is a standalone v1 graph containing only canon edges and shared evidence. Its project identifies the collection and its run identifies the edition or curated subset. Keep the graph and its evidence outside `Projects/`. Nested imports are rejected, including cycles. Local graphs without imports keep their existing format and default behavior.

### Declare and pin sources

The optional `inherits` field on a `save` header is a nonempty list of references. The [crossover example](example/crossover/story/01.jsonl) declares two. Each input reference has exactly these fields.

| Field | Contract |
| --- | --- |
| `as` | A short unique alias using the ID syntax, such as `ds` or `op` |
| `path` | Repository-relative path to the compiled shared `.jsonl` graph |
| `project`, `run` | Exact parent identity, checked against the file |
| `at` | Nonnegative integer naming an existing checkpoint in **that parent** |

The compiler adds `sha256` to each reference. It hashes the canonical JSONL bytes of the parent from the first header through the selected block inclusive, using the same sorted keys, compact separators and final LF as `encode`. This pin is distinct from the source excerpt digest on the story header. Appending later chapters leaves earlier pins valid. A change inside the pinned range, including a relocated citation, requires a reviewed rebuild of the affected story. Check the diff against the previous revision before accepting new pins. To preserve incompatible editions, keep separate parent paths and run IDs.

At each save, omitted aliases carry forward. Add an alias at its first applicable save, or repeat its reference with the same or a higher cutoff. Never rebind an alias, lower its cutoff or mount one identity twice. Start a separate run for a different continuity. An unavailable dependency, invalid reference, wrong identity or pin mismatch fails validation. No write occurs on a failed update.

### Resolve identities and changes

- An inherited ID is `alias:local_id`. Node declarations and original edge IDs stay in their home graph. A story may reference imported nodes directly using `subject`, `object` and `holder` from the first story save that exposes them. Names and aliases are searchable. Ambiguous results require a qualified ID or `--canon <alias>`.
- A story may never close a parent edge with `end`. Give a changed state its own `story` edge and cite the story passage. In the **effective** view, an active story claim shadows the same subject and predicate for single-valued fields (`at`, `mode`, `next_turn`). For other predicates, an identical active target or literal is shown once. Distinct targets can coexist.
- For a specific exception on a multi-valued predicate, add `"overrides":"alias:edge_id"` to the replacing story edge. The original must be active when the override begins and have the same subject and predicate. This hides only that original edge while the replacement is active. Closing the replacement exposes the current baseline again. If the divergence persists, record the continuing exception. The original canon view always preserves its own answer.
- The effective view applies these rules before filtering by entity. Each row retains its original `layer`. Canon plans can appear in this view. Use the story view to check what actually happened and a POV query to check who learned it.

### Read across worlds

`--at` always selects a story checkpoint when querying a story. Its declarations select the corresponding canon checkpoints. `--layer canon` combines local canon rows with the approved parents. `--canon <alias>` restricts the result to one parent and accepts that parent's bare IDs or aliases. `--layer effective` returns one snapshot. Use `--history` separately on story and canon to inspect how each changed. POV and narrator queries never include inherited claims automatically.

Canon and effective results list the selected references under `inherits`. Each inherited match has a `canon` alias and qualified IDs. Its `since` and `ended.save` numbers refer to the parent timeline. Story matches use the story timeline. Citations point to the original Markdown in either case. The GitHub reader resolves a single commit for the whole query. It verifies parent pins at that commit. Local reads additionally verify the actual Markdown excerpts.

## What is true, and for whom?

| Layer | Include | Keep separate |
| --- | --- | --- |
| `story` | Established states, played events, a promise actually made | A promise's fulfillment requires separate evidence |
| `canon` | Applicable source-world rules, original chronology, scheduled or conditional events | A scheduled event can be displaced by play |
| `narrator` | Handoff, pending decisions, timing uncertainty, possible consequences, unresolved threads | A character gains no access just because the narrator has it |
| `pov` | A particular character's knowledge, belief, thought or explicit lack of knowledge | Other characters need their own records, even in the same room |

A POV row's `holder` is a character ID. Use `stance` of `knows`, `believes`, `suspects`, `thought` or `unaware` and a short `basis` describing how the information reached that person or why the limit is established. Hearsay may establish that someone heard a report without confirming its contents. A private thought remains private. Use `unaware` only for an explicit boundary, describing the topic without revealing the answer. A missing edge means **unrecorded**. It cannot prove ignorance, absence, death or denial.

```jsonl
{"type":"edge","id":"empty_guess","subject":"lantern","predicate":"fuel","value":"empty","layer":"pov","holder":"mali","stance":"suspects","basis":"Mali found a dry oil can.","lines":[5,5]}
```

In the sample, the story and Kit's POV later say `full`. Mali's belief remains active until evidence changes **her** position. The query filters are writing aids. Anyone with the graph can read all its layers. Never use them as access controls or publish private material to a public repository.

## Time, updates and contradictions

1. A snapshot represents the **end of a save**. An edge added at save `s` and closed at `e` is active when `s ≤ requested save < e`. Without a closure it persists. Events and their historical consequences can remain true after their temporary states end.
2. Process rows in file order. Close a superseded edge, then add its replacement under a fresh ID. A resolved obligation may need only an `end`. Close incompatible POV records separately, as evidence permits. A change in world state never updates an observer automatically.
3. `at`, `mode` and `next_turn` allow one active answer per `(layer, holder, subject, predicate)`. Other predicates allow multiple distinct targets or values, such as two affiliations. The compiler rejects a repeated active claim in the same scope. Check other mutually exclusive states during review. For two conflicting reports, retain each speaker and its source instead of choosing one as established.
4. A correction recorded today closes the erroneous edge with `corrected`. A historical query still reports what the index held then. For a transcription error in the index itself, fix the reviewed mapping, rebuild and inspect the historical diff. Git preserves the previous transcription.
5. Save number orders disclosure and recording. Story dates and event order are independent. For a flashback, add an event with `occurred_on` or `before` and link participants. Keep the present scene's clock unchanged. Preserve words such as “about” or “Day 74” when no exact date exists.
6. Replaying the same compiled block is a no-op. A different block with the same number, a gap, an unknown reference, a second closure or stale evidence fails the batch. A header alone can acknowledge a reviewed save with no graph changes. Never invent placeholders for unreviewed saves. The CLI validates in memory before replacing one file atomically. Use one writer per checkout.

## Suggested story vocabulary

The following conventions are extensible. Define and reuse a project's terms to prevent accidental synonyms.

| Need | Suggested representation |
| --- | --- |
| Location, condition, equipment | `character → at → place`, `character → carries → item`, `character → condition → text` |
| Dialogue, causality and parallel events | `event → speaker → character`, `event → caused → event`, `event → before → event`, `event → occurred_at → place` |
| Relationship or faction | `character → trusts → character`, `character → member_of → group`. Record reverse claims independently. |
| Divergence | Keep the planned event in canon. Record the played event in story and link it to the original with `diverges_from`. Keep possible downstream effects in narrator until resolved. |
| Open promise | Give the promise an ID. Connect the promisor and recipient. Close its `pending` edge when fulfilled or withdrawn. Keep the original promise event. |
| Resume point | Use a stable scene node with `mode`, `next_turn`, `viewpoint`, `clock`, `last_action` and `pending_reply` in narrator. Cite the exact exchange in Markdown. |

## Read contract

A query selects the exact project and run, one covered checkpoint and one view. The default is the latest indexed story snapshot. `--pov` selects only rows for one holder, including the stance and basis. Treat an `unaware` row as a constraint. `--history` additionally returns ended matches and their closing evidence up to the requested save. No later closure is exposed.

`--entity` selects incident edges in either direction. An exact node ID wins, otherwise lookup uses NFC-normalized, case-insensitive names and aliases from that checkpoint. Ambiguity fails. `--predicate` is exact. For a second hop, query the returned endpoint ID in the same project, run, layer, save and Git revision. A connection does not establish a new fact by transitivity.

The JSON response carries the scope and a `matches` list. Each match includes `since` and its evidence. Historical closures appear under `ended`. Remote results also have a commit SHA and source URLs. Zero matches means the chosen slice contains no matching claim. Check source coverage before answering. Reject unknown versions. A future incompatible format needs a new version and a reviewed migration.
