# One Piece shared manga graph

Use `OnePiece` as the project and `manga` as the run. A story can mount [graph.jsonl](graph.jsonl) as `op` and address `op:garp`, `op:koby` or `op:egghead` directly. Select a checkpoint in the story’s `inherits` header using the [shared canon instructions](../../../Utilities/KnowledgeGraph/README.md#share-canon-across-stories).

This author reference covers the [world timeline](../../Canon/op_base_timeline.md) through chapter 1201, with selected material from [fundamental laws](../../Canon/op_fundamental_laws.md), the [Marines sourcebook](../../Canon/Marines/00_index.md) and [the two-year separation](../../Canon/op_during_timeskip_context.md). Follow the [collection index](../../INDEX.md) for source scope. The story retains its own changes and character knowledge.

## Choose the last applicable milestone

Numbers are graph saves. Each row adds to the earlier checkpoints. Milestones group disclosures and broad historical changes. They do not specify a precise story day or guarantee a spoiler-free reading order. Author vocabulary, names of places, power categories and supporting chapter references can appear ahead of their on-page explanation.

| Save | Coverage added |
| ---: | --- |
| 0 | Geography and travel, communications, powers, institutions and Marine grades |
| 1 | East Blue through Loguetown |
| 2 | Reverse Mountain through Arabasta |
| 3 | Jaya and Skypiea |
| 4 | Water Seven and Enies Lobby through the departure and Banaro Island, before Thriller Bark |
| 5 | Thriller Bark |
| 6 | Sabaody through the crew’s dispersal |
| 7 | Amazon Lily, Impel Down and the end of fighting at Marineford |
| 8 | Postwar recovery, training arrangements and the opening of the two-year gap |
| 9 | Further developments across the gap, including the succession, headquarters move and Rocky Port |
| 10 | Reunion, Fish-Man Island and Punk Hazard |
| 11 | Dressrosa |
| 12 | Zou, Whole Cake Island and the opening of the Levely |
| 13 | Wano, the end of the Warlord system and immediate aftermath |
| 14 | Egghead and parallel events, including later accounts of the Levely |
| 15 | Elbaph through chapter 1201 and the undated cover installment |
| 16 | Phase 2 cross-era research, including disclosures from the whole collection |

**For a story during the gap**, save 8 keeps the last established command structure while Sengoku’s departure is in progress. Save 9 includes outcomes observed by the return or reconstructed later. The exact dates and relative order of several changes remain open. Use the earlier cutoff and cite the story’s own evidence for intervening changes where needed. The names Egghead and New Marineford identify sites early. Their labels establish neither construction progress nor a character’s access.

## Follow an event or check a claim

The 324 entries before the Markdown chapter index each have one event node. The source’s reference labels double as IDs, except that `e249` uses `rocky_port`. An incoming `concerns` edge points back to an event. Query its subject to find related entities and the manga chapters under `recorded_in`. The cited lines contain the account. A `time_window` gives the source’s dating for flashbacks and other selected events. A chapter reporting an event can come much later than the event itself.

From the repository root, compare the same rank before and after succession or inspect a specific incident.

```sh
kg=Utilities/KnowledgeGraph/kg.py
graph=OnePiece/Graph/manga/graph.jsonl
python3 -B "$kg" query "$graph" --project OnePiece --run manga --layer canon --at 8 --entity Akainu --predicate rank
python3 -B "$kg" query "$graph" --project OnePiece --run manga --layer canon --at 9 --entity sakazuki --predicate rank --history
python3 -B "$kg" query "$graph" --project OnePiece --run manga --layer canon --at 9 --entity rocky_port
```

The graph indexes selected relationships, actions, roles and rules. Follow the citations for qualifications, omitted participants and individual exceptions. A missing edge leaves a question open. The Markdown chapter index repeats the underlying accounts, so it supplies identifiers rather than a second set of events.

## Research across eras

Save 16 appends research without editing saves 0–15. It is an author lookup across the same chapter window. A project pinned to an older save keeps the same evidence digest. For a story set within an earlier milestone, query the research separately, read the cited lines, then carry across only what is established at the scene. Do not advance the project's canon pin merely to retrieve a name.

| Query | What a match establishes |
| --- | --- |
| roster_record | A documented connection with the group. Includes former roles, undercover posts, allies and historical claimants. Read the evidence for dates and scope. |
| fruit_record | A holder associated with a fruit in the manga or cited author supplement. Successive holders and equipment appear separately. This does not grant the ability at every date. |
| scene_group and scene_locator | Look up a scene by ID or list the scenes grouped under a milestone. The source row gives the chapter span, witnesses, change and possible pause. |
| Predicates starting with source_ | Index into the cited atlas, court, political, weapon, vessel or other dossier. The row is more specific than its lookup label. |

From the repository root, try the following queries. For Gomu Gomu no Mi the later designation is also an alias. The captain Ace and Roger's sword (ace_rogers_sword) have separate IDs.

~~~sh
kg=Utilities/KnowledgeGraph/kg.py
graph=OnePiece/Graph/manga/graph.jsonl
python3 -B "$kg" query "$graph" --project OnePiece --run manga --at 16 --entity "SWORD" --predicate roster_record
python3 -B "$kg" query "$graph" --project OnePiece --run manga --at 16 --entity "Mera Mera no Mi" --predicate fruit_record
python3 -B "$kg" query "$graph" --project OnePiece --run manga --at 16 --entity scenes_4
python3 -B "$kg" query "$graph" --project OnePiece --run manga --at 16 --entity W7-08
~~~

See [coverage and limits](../../Canon/sources/phase_2_coverage.md) for the sample used to check roster expansion.

## Maintain the collection

Review new canon in Markdown, then append the next numbered input to [changes](changes/). Preserve IDs when updating roles. Close superseded claims with an `end` citing the change. Rebuild and review any affected story pins if prior evidence changes. The [specification](../../../Utilities/KnowledgeGraph/SPEC.md) defines both formats.

```sh
python3 -B Utilities/KnowledgeGraph/kg.py update OnePiece/Graph/manga/graph.jsonl OnePiece/Graph/manga/changes/*.jsonl
python3 -B Utilities/KnowledgeGraph/kg.py check OnePiece/Graph/manga/graph.jsonl
```
