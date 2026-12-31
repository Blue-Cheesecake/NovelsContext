# Outside entry · point of view in the main webtoon

[Start a scene](../../Canon/outside/opening.md) · [Evidence rows](../../Canon/outside/disclosures.md) · [Main canon parent](../webtoon/README.md) · [Scene lookup](../scenes/README.md)

This optional **outsider** run indexes 66 dated observations, statements and interpretations for 22 point-of-view holders, across 39 disclosures in the original serial. Query it separately. The [graph](graph.jsonl) uses POV edges. The existing webtoon run remains the canon parent for project inheritance. The shared data contains no UCC, proposed encounters, anime events or prequel additions.

## What can Khun tell the group?

From the repository root, compare the same holder and subject before and after the declaration.

```sh
python3 -B Utilities/KnowledgeGraph/kg.py query TowerOfGod/Graph/outsider/graph.jsonl --project TowerOfGod --run outsider --at 8 --pov khun --entity bam --predicate disclosure
python3 -B Utilities/KnowledgeGraph/kg.py query TowerOfGod/Graph/outsider/graph.jsonl --project TowerOfGod --run outsider --at 9 --pov khun --entity bam --predicate disclosure
```

Only the second query should return the announcement. Neither returns Bam’s private warning about the contract. That warning belongs to Bam at 8. For another check, try `--pov rak --predicate identity` at 16 and 17. Khun’s earlier confirmation cannot be used for Rak’s dialogue. At 38 Anaak’s test encounter is available while Adori’s report is still outside the cutoff.

Use the last **completed** action in the table. These are disclosure numbers, distinct from the 38 broad sheets and the 111 scenes. Check each holder separately. A character ID may be unavailable before first mention. Missing results provide no evidence of ignorance. Values describe what was said, believed or observed at the time, including superseded impressions. Read forward to the selected stop to see any later evidence. A report of a death and knowledge of later survival can both be true as dated experiences.

For an alternate story, compare the actual witnesses, route of communication and survival of the triggering event. Copy only a supported conclusion into the project’s own POV records. If a UCC prevented the declaration, the shared query remains an account of the original story. Its hit cannot establish knowledge in the changed run.

## Disclosure numbers and first available testimony

| At | Episode window | Scene | Completed action | Holders added to the record at this step |
| ---: | --- | ---: | --- | --- |
| 1 | S1 E1 | 1 | Headon answers | `headon`, `bam` |
| 2 | S1 E2–3 | 2 | The visitors intervene | `yuri`, `evan`, `bam` |
| 3 | S1 E4 | 2 | The Ball breaks | `yuri`, `evan`, `bam` |
| 4 | S1 E9–10 | 5 | After the barrier | `lero_ro`, `bam` |
| 5 | S1 E14 | 7 | The briefing ends | `khun` |
| 6 | S1 E24–25 | 10 | The attack at the throne | `bam` |
| 7 | S1 E26–27 | 11 | Private request after the game | `khun` |
| 8 | S1 E28–30 | 12 | The contract exchange | `bam` |
| 9 | S1 E57–59 | 18 | The direct petition | `khun`, `rak`, `bam` |
| 10 | S1 E74 | 22 | At the edge of the bubble | `bam`, `rachel` |
| 11 | S1 E75–78 | 23 | The account given to survivors | `khun`, `rak` |
| 12 | S1 E75–78 | 24 | Rachel’s earlier viewpoint and the survivor below | `rachel`, `headon`, `hwaryun` |
| 13 | S2 E23–25 | 29 | Khun shares his doubts | `khun`, `shibisu` |
| 14 | S2 E26–28 | 30 | The terms of coercion | `wangnan`, `bam` |
| 15 | S2 E29–37 | 31 | After the Zygaena encounter | `urek` |
| 16 | S2 E52–55 | 34 | Private confirmation after the Hand | `khun` |
| 17 | S2 E66–68 | 37 | News reaches Rak | `rak` |
| 18 | S2 E77–80 | 39 | The reunion | `rak` |
| 19 | S2 E81–84 | 40 | The chamber | `bam` |
| 20 | S2 E110 | 44 | Hwaryun’s assessment | `hwaryun` |
| 21 | S2 E114 | 46 | Alumik speaks to Evan | `alumik`, `evan` |
| 22 | S2 E166–171 | 50 | First Rice Pot interval | `bam` |
| 23 | S2 E226–231 | 56 | The divided team’s losses | `miseng`, `wangnan` |
| 24 | S2 E240–241 | 57 | Garam speaks | `bam`, `garam` |
| 25 | S2 E242–259 | 58 | The struggle with Joe | `urek`, `bam` |
| 26 | S2 E260–263 | 59 | The retrieval arrangement | `bam`, `gustang` |
| 27 | S2 E288–297 | 62 | Training in the data world | `bam` |
| 28 | S2 E306–308 | 64 | Intervention at the collapse | `bam` |
| 29 | S2 E309–315 | 65 | The confrontation after Beta’s evidence | `bam` |
| 30 | S2 E336–337 | 69 | Separate outcomes at evacuation | `maschenny`, `rachel` |
| 31 | S3 E1–3 | 70 | Return on 52F | `bam` |
| 32 | S3 E10–16 | 73 | The technique in the Cage | `bam` |
| 33 | S3 E74–88 | 86 | White’s provocation | `bam` |
| 34 | S3 E129–133 | 92 | The marriage proposal becomes a contest | `lilial`, `bam` |
| 35 | S3 E170–178 | 101 | An empty book reaches Gustang | `gustang` |
| 36 | S3 E230–231 | 109 | A different will intervenes | `gustang`, `luslec` |
| 37 | S3 E232–233 | 110 | The final board | `gustang` |
| 38 | S3 E234–235 | 111 | The ship and the 52F encounter | `jinsung`, `anaak` |
| 39 | S3 E235 | 111 | The mothership strike | `adori` |

## Verification

The [reviewed changes](changes/) cite the Markdown ledger by line. To check the evidence and rebuild a copy without touching a live graph, use an empty temporary directory.

```sh
python3 -B Utilities/KnowledgeGraph/kg.py check TowerOfGod/Graph/outsider/graph.jsonl
workdir="$(mktemp -d)"
python3 -B Utilities/KnowledgeGraph/kg.py update "$workdir/graph.jsonl" TowerOfGod/Graph/outsider/changes/*.jsonl
cmp "$workdir/graph.jsonl" TowerOfGod/Graph/outsider/graph.jsonl
```

Review the new excerpt locations and rebuild when changing the ledger. The compact JSONL uses the repository’s sorted keys and passage digests. See the [graph specification](../../../Utilities/KnowledgeGraph/SPEC.md).
