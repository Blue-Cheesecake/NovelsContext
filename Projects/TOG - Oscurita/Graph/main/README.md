# TOG - Oscurita · Story graph

[Project index](../../INDEX.md) · [Save Point 00](../../Saves/tog_oscrt_save_point_00.md) · [Reviewed input](changes/0000.jsonl) · [Compiled graph](graph.jsonl)

The `main` directory holds run **`OSCRT-67C98A15`** for **`TOG - Oscurita`**. Coverage begins and ends at Save Point **00**. The [profile](../../tog_oscrt_ucc_appearance_and_profile.md) supplies the character facts. The save records the player’s premise, timing and next turn. Each row cites the passage that supports it.

## Read the opening

Run from the repository root at one revision. For a GitHub lookup, append `--repo Blue-Cheesecake/NovelsContext --ref <commit>` to each query, using the same commit for the graph and sources.

```sh
kg=Utilities/KnowledgeGraph/kg.py
graph='Projects/TOG - Oscurita/Graph/main/graph.jsonl'
project='TOG - Oscurita'
run='OSCRT-67C98A15'
python3 -B "$kg" query "$graph" --project "$project" --run "$run" --at 0 --layer narrator --entity scene
python3 -B "$kg" query "$graph" --project "$project" --run "$run" --at 0 --layer story --entity oscurita
python3 -B "$kg" query "$graph" --project "$project" --run "$run" --at 0 --layer story --entity crossing
python3 -B "$kg" query "$graph" --project "$project" --run "$run" --at 0 --layer effective --entity oscurita
python3 -B "$kg" query "$graph" --project "$project" --run "$run" --at 0 --layer narrator --entity oscurita
python3 -B "$kg" query "$graph" --project "$project" --run "$run" --at 0 --pov oscurita
python3 -B "$kg" query "$graph" --project "$project" --run "$run" --at 0 --layer canon
```

- `scene` gives the Interactive handoff to the narrator. `crossing` records the independent arrival and its approximate timing. `threshold` locates Oscurita just inside the Tower.
- `oscurita` is one character in both forms. Follow `current_form` to `boy` for the active height and voice. The `monster` node describes his other form. Its presence in the graph records no transformation.
- The narrator view keeps possible kinship and recognition conditional. No character has a recorded POV claim at 00. An empty result leaves knowledge open. No NPC has been placed or given testimony.

## Urek’s timeline

Use the [opening sheet](../../../../TowerOfGod/Canon/side_story/opening.md) at 00. The [prequel graphs](../../../../TowerOfGod/Graph/urek/README.md) begin at U01. Saving Oscurita’s arrival does not settle whether Urek has already spoken to Headon. The canon view is empty and the effective view contains only local story facts.

When play first establishes a compatible completed checkpoint, put the corresponding `inherits` reference in **that save’s** header. This example applies only once U01 is complete.

```json
{"as":"um","path":"TowerOfGod/Graph/urek/graph.jsonl","project":"TowerOfGod","run":"urek","at":1}
```

Use qualified IDs such as `um:urek` and `um:headon` once available. Query [urek_pov](../../../../TowerOfGod/Graph/urek_pov/README.md) separately at the same completed prequel checkpoint. At 00, Urek and Headon have no local character nodes. A lookup for an unavailable ID can fail. Record knowledge about Oscurita only when the story supplies evidence. Keep the story save number independent of the prequel counter.

## Verify and extend

```sh
kg=Utilities/KnowledgeGraph/kg.py
dir='Projects/TOG - Oscurita/Graph/main'
python3 -B "$kg" check "$dir/graph.jsonl"
python3 -B "$kg" update "$dir/graph.jsonl" "$dir"/changes/*.jsonl --dry-run
```

Replay should report `new_rows: 0`. For Save Point 01, write `Saves/tog_oscrt_save_point_01.md` as an increment, then prepare `changes/0001.jsonl`. End any superseded handoff or state edges before recording their replacements. Preserve the crossing as history. Follow the [save workflow](../../../../Utilities/KnowledgeGraph/PROMPTS.md#after-each-save) and [graph specification](../../../../Utilities/KnowledgeGraph/SPEC.md). Check both snapshots and update the index and coverage together.
