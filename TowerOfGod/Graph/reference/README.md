# Tower of God · subject index

Author lookup only. This index includes late disclosures and supplementary accounts. For a time-limited scene use [scene cutoffs](../scenes/README.md) or [the original pauses](../webtoon/README.md).

The **reference** run indexes 320 selected names and terms in 36 guides. The one save contains 1432 lookup links. Each `indexed_in` edge points from a term to a guide and cites a line where it appears. For a common name, inspect the surrounding paragraph for the intended person, title or historical version. The link asserts only that the string occurs in that guide. It makes no claim of attendance, membership, ownership or current status. Spelling variants and incidental mentions may be omitted.

Use the **narrator** layer. There is no chronological cutoff inside this index. Do not use it to populate a character's knowledge or import it into project canon.

```sh
kg=Utilities/KnowledgeGraph/kg.py
graph=TowerOfGod/Graph/reference/graph.jsonl
python3 -B "$kg" query "$graph" --project TowerOfGod --run reference --layer narrator --entity hockney
python3 -B "$kg" query "$graph" --project TowerOfGod --run reference --layer narrator --entity black_march
python3 -B "$kg" query "$graph" --project TowerOfGod --run reference --layer narrator --entity kukoko
python3 -B "$kg" check "$graph"
```

[Compiled lookup](graph.jsonl) · [Reviewed input](changes/0001.jsonl) · [Research map](../../Canon/phase_2.md) · [Graph utility](../../../Utilities/KnowledgeGraph/README.md)

Rebuild from the repository root into a new file with the utility's update command and the change file above. If a paragraph moves, check its meaning again and correct the source lines before rebuilding.
