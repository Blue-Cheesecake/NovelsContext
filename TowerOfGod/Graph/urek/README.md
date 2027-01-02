# Urek Mazino · canon and witness queries

[Phase 4](../../Canon/side_story/index.md) · [42 stops](../../Canon/side_story/windows.md) · [Episode finder](../../Canon/side_story/episodes.md) · [Graph tool](../../../Utilities/KnowledgeGraph/README.md)

Use project `TowerOfGod`. Both lookups below use the **same U01–U42 counter** for this earlier era. Take the last completed action, drop the U and use the integer for `--at`. Before U01 start with [the opening](../../Canon/side_story/opening.md) alone. None of these numbers correspond to an episode, floor, day, player save or the main webtoon graph.

| Run | What is indexed | Use |
| --- | --- | --- |
| [urek](graph.jsonl) · [changes](changes/) | Canon event summaries, witness limits, mentions and selected relationships | Can be inherited as shared canon. Mentions can concern an absent person. A historical action does not set permanent ownership or allegiance. |
| [urek_pov](../urek_pov/graph.jsonl) · [changes](../urek_pov/changes/) | 64 dated observations for 19 holders | Query directly with `--pov`. Private knowledge stays separate from an inherited world history. |

## Search names from the episode lists

The [community roster index](../../Canon/side_story/appearances.md) can locate people beyond the graph’s selected relationships. The two runs accept the following spellings where the person is indexed. A name match does not tell a witness what happened.

| Graph name | Other search terms |
| --- | --- |
| Gisli | Gisley, 기슬리 |
| Pax | Fox, 팍스 |
| Poudre | Fedre, 프드레 |
| Bell | Bel |
| Obrion | Aubrion, Aubryon |

For example, use `--entity Fox` on the canon run at U12 to check the casualty, or `--pov Gisley` on the witness run at U06 to check the dog incident. The Princess stays under `princess` throughout. Her later name belongs to a dated observation. See [Phase 4.1](../../Canon/side_story/fandom.md) for conflicts that remain outside the graphs.

## Check what someone could say

From the repository root, compare U08 (duel authorization) with U09 (conversation after the fight).

```sh
kg=Utilities/KnowledgeGraph/kg.py
world=TowerOfGod/Graph/urek/graph.jsonl
voices=TowerOfGod/Graph/urek_pov/graph.jsonl
python3 -B "$kg" query "$world" --project TowerOfGod --run urek --layer canon --at 8 --entity u08 --predicate knowledge_boundary
python3 -B "$kg" query "$voices" --project TowerOfGod --run urek_pov --at 8 --pov administrator --entity urek --predicate origin
python3 -B "$kg" query "$voices" --project TowerOfGod --run urek_pov --at 8 --pov danjon --entity urek --predicate origin
python3 -B "$kg" query "$voices" --project TowerOfGod --run urek_pov --at 9 --pov danjon --entity urek --predicate origin
```

The Administrator has an entry at U08. Danjon has no indexed origin statement there, then has Urek's disclosure at U09. For the moon conversation use `--pov urek --entity baek --predicate birthplace` at 34 and 35. For the Princess use `--pov princess --predicate name` at 38 and 39. The alias list deliberately omits the late name.

An empty result means unindexed at this cutoff. Asking for a person before their first record can yield an unknown-entity error. Use the latest testimony, its stance, the speaker’s source and evidence in the active project. The observations describe what was learned or believed at a particular point. They do not certify a present belief, an accurate accusation or that the user was there. A flashback is indexed when disclosed. The witness may have known earlier.

## Use as a project baseline

Supply only the canon reference in a story save's `inherits` array. For example, just after the duel conversation use the following entry.

```json
{"as":"um","path":"TowerOfGod/Graph/urek/graph.jsonl","project":"TowerOfGod","run":"urek","at":9}
```

Use qualified IDs such as `um:urek`. Write player changes in the story project. Advance the parent only through compatible actions. If a branch saves a casualty, record an explicit exception before the published death could enter the project. For stories starting in Bam’s time use the [main graph](../webtoon/README.md) and [bridge](../../Canon/side_story/bridge.md) to select the specific past fact that actually reached the speaker. Matching names across runs do not automatically merge entities.

For remote queries append `--repo Blue-Cheesecake/NovelsContext --ref` and a revision that contains both graphs. For a local rebuild use a fresh output path.

```sh
scratch=$(mktemp -d)
for run in urek urek_pov
do
  folder="TowerOfGod/Graph/$run"
  python3 -B Utilities/KnowledgeGraph/kg.py check "$folder/graph.jsonl"
  python3 -B Utilities/KnowledgeGraph/kg.py update "$scratch/$run.jsonl" "$folder"/changes/*.jsonl
  cmp "$folder/graph.jsonl" "$scratch/$run.jsonl"
done
```
