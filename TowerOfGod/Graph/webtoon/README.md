# Tower of God · webtoon graph

[Finer scene cutoffs](../scenes/README.md) · [Full subject lookup](../reference/README.md)

[Collection](../../INDEX.md) · [All 38 numbered pauses](../../Canon/checkpoints/index.md) · [Graph utility](../../../Utilities/KnowledgeGraph/README.md) · [Compiled graph](graph.jsonl)

Use project `TowerOfGod`, run `webtoon`, layer `canon`. This graph is an author’s index of events. Each number includes the preceding pauses and the named action on its own sheet. A pause can be **inside** its reading range. Select the last pause already reached. Before the first encounter, omit the graph.

| `at` | Sheets | Time boundary |
| ---: | --- | --- |
| 1–9 | [S1-A](../../Canon/checkpoints/s1-a.md) to [S1-I](../../Canon/checkpoints/s1-i.md) | Entrance through the two accounts of the fall |
| 10–15 | [S2-A](../../Canon/checkpoints/s2-a.md) to [S2-F](../../Canon/checkpoints/s2-f.md) | 20F through the Workshop |
| 16–24 | [S2-G](../../Canon/checkpoints/s2-g.md) to [S2-O](../../Canon/checkpoints/s2-o.md) | Train journey through Last Station |
| 25–32 | [S3-A](../../Canon/checkpoints/s3-a.md) to [S3-H](../../Canon/checkpoints/s3-h.md) | Recruitment, Nest, hotel and gate |
| 33–38 | [S3-I](../../Canon/checkpoints/s3-i.md) to [S3-N](../../Canon/checkpoints/s3-n.md) | Family conflict, match and reports through E235 |

## Query from the repository root

```sh
kg=Utilities/KnowledgeGraph/kg.py
graph=TowerOfGod/Graph/webtoon/graph.jsonl
python3 -B "$kg" query "$graph" --project TowerOfGod --run webtoon --layer canon --at 8 --entity s1-h --predicate knowledge_boundary
python3 -B "$kg" query "$graph" --project TowerOfGod --run webtoon --layer canon --at 8 --entity rachel --predicate pushed
python3 -B "$kg" query "$graph" --project TowerOfGod --run webtoon --layer canon --at 9 --entity rachel --predicate pushed
python3 -B "$kg" query "$graph" --project TowerOfGod --run webtoon --layer canon --at 10 --entity bam --predicate uses_name
```

The first query returns the witness limit for the bubble. The second returns no match. The third finds the push. The fourth identifies the name in use for the author. Wangnan cannot use the result as a personal introduction. An entity absent at an earlier cutoff can produce an unknown-entity error. Drop the entity filter and inspect the predicate if checking for its first appearance.

For a remote query append `--repo Blue-Cheesecake/NovelsContext --ref` and a revision containing the graph. For a project that [inherits canon](../../../Utilities/KnowledgeGraph/README.md#share-canon-across-stories), insert an entry like this into the save's `inherits` array. Adjust the cutoff to the last compatible pause.

```json
{"as":"tog","path":"TowerOfGod/Graph/webtoon/graph.jsonl","project":"TowerOfGod","run":"webtoon","at":8}
```

## Interpret results

- Every scene ID has `summary` and `knowledge_boundary` extracts plus `mentions` links. A mention may concern a missing person. It establishes neither attendance nor direct contact.
- Relations such as `lent`, `uses_name`, `seeks` and `informed` record an occurrence at a pause. They stay searchable as history. Check the last handover, change of aim or separation before assuming current possession, identity in use or allegiance.
- This run contains no player state or automatic character POV. Use [the separate outsider run](../outsider/README.md) for selected character disclosures at its own cutoffs. Check the [knowledge guide](../../Canon/relationships/knowledge.md) and the active project's evidence. The graph covers selected facts from pauses, so an empty search can mean a detail is unindexed.
- Review [the changes](changes/) in numeric order. To reproduce the graph after correcting the Markdown or the changes, choose a fresh output path. The tool verifies the source excerpts. Review their meaning separately.

```sh
python3 -B "$kg" check "$graph"
scratch=$(mktemp -d)
python3 -B "$kg" update "$scratch/rebuilt.jsonl" TowerOfGod/Graph/webtoon/changes/*.jsonl
cmp "$graph" "$scratch/rebuilt.jsonl"
```
