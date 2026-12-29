# Demon Slayer manga canon

Use [graph.jsonl](graph.jsonl) for the shared `DemonSlayer` project, run `manga`. Each checkpoint includes all earlier ones. Choose the last **completed** checkpoint. For a scene inside the next block, consult the [canon index](../../INDEX.md) and the exact chapter or scene notes.

| `at` | Manga chapters added | Through |
| ---: | --- | --- |
| 1 | C001–009 | Final Selection and the first assignment |
| 2 | C010–027 | Asakusa, the drum mansion and the crest house |
| 3 | C028–053 | Natagumo, the hearing, recovery and the Lower Rank meeting |
| 4 | C054–069 | Mugen Train and the Rengoku home |
| 5 | C070–099 | Entertainment District and the next Upper Rank summons |
| 6 | C100–120 | Swordsmith Village, Gyokko’s display **before** the next exchange |
| 7 | C121–127 | End of the village raid and dawn |
| 8 | C128–135 | Hashira Training through Gyomei’s account |
| 9 | C136–139 | The estate and entry into the Castle |
| 10 | C140–163 | The Kaigaku, Akaza and Doma encounters |
| 11 | C164–179 | The Kokushibo encounter and farewells |
| 12 | C180–200 | Sunrise through Giyu’s initial assessment |
| 13 | C201–203 | The last transfer and Tanjiro’s return |
| 14 | C204 | Three months later, before the modern epilogue |
| 15 | C205 | Modern Tokyo |

## Query

Run from the repository root. The first query retrieves the manga counterpart of the [SV09 pause](../../Canon/checkpoints/sv09.md). The second returns no result at 6. Repeat it at 7 to see the outcome. The third shows a change of state over time.

```sh
kg=Utilities/KnowledgeGraph/kg.py
graph=DemonSlayer/Graph/manga/graph.jsonl
python3 "$kg" query "$graph" --project DemonSlayer --run manga --layer canon --at 6 --entity molt
python3 "$kg" query "$graph" --project DemonSlayer --run manga --layer canon --at 6 --entity gyokko --predicate fate
python3 "$kg" query "$graph" --project DemonSlayer --run manga --layer canon --at 12 --entity nezuko --predicate form --history
```

For a remote query, append `--repo Blue-Cheesecake/NovelsContext --ref main` after merge, or use a commit containing the graph. To [inherit the graph](../../../Utilities/KnowledgeGraph/README.md#share-canon-across-stories), place this entry inside a story save’s `inherits` array and adjust `at` to the approved checkpoint.

```json
{"as":"ds","path":"DemonSlayer/Graph/manga/graph.jsonl","project":"DemonSlayer","run":"manga","at":6}
```

Use IDs such as `ds:muichiro`, `ds:genya` and `ds:swordsmith_village` in the story. Keep the story’s own outcomes and witness knowledge local. An override of `ds:muichiro_death` changes the effective fate query while the original chapter summaries remain searchable as canon.

## Reading and maintaining the graph

- Each of the 205 chapter IDs (`c001`–`c205`) has a `summary` from the scene column of the corresponding manga table under [Canon/story](../../Canon/story/). The `mentions` links index selected explicit names, including recollections and reports. They cannot establish who was physically present.
- The [reviewed changes](changes/) add selected people, relationships, affiliations, abilities, places and events from the rosters and reference pages. Names and roster aliases serve as editorial identifiers. Character knowledge needs separate evidence. Some source lines discuss later outcomes, so check the disclosure boundary before sharing a citation in a scene.
- The timeline follows the manga. The graph omits adaptation-only scenes, speculative branches and many minor profiles. Historical predicates such as `held_rank` and `became` record events. Use `form` for Nezuko’s state and `headed_by` for active Corps leadership.
- To verify or replay the import, run the commands below. For a historical correction, review the source lines and rebuild into a fresh file. Check dependent stories before replacing the graph because their references pin the approved prefix.

```sh
python3 "$kg" check "$graph"
python3 "$kg" update "$graph" DemonSlayer/Graph/manga/changes/*.jsonl
```
