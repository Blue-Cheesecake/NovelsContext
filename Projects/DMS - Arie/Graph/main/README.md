# DMS - Arie story graph

Project `DMS - Arie`, run `main`. [graph.jsonl](graph.jsonl) covers **Saves 1–30**. Read [Save 29](../../Saves/dms_arie_save_point_29.md) followed by the [Save 30 increment](../../Saves/dms_arie_save_point_30.md) and any later play or player corrections.

**Interactive Mode · Egghead Day 75 · 07:10.** Muichiro has asked whether Arie has finished packing and offered to help carry his things to Garp’s ship. Arie has the next turn. He has taken the gifts for Koby and Helmeppo. Delivery is pending. The larger parcel beside him is for Arie himself.

## Resume or query

From the repository root with Python 3.10 or later, start with the narrator’s stopping point. Then check the relevant character’s knowledge and the current story state.

```sh
kg=Utilities/KnowledgeGraph/kg.py
dir='Projects/DMS - Arie/Graph/main'
graph="$dir/graph.jsonl"
story() {
  python3 -B "$kg" query "$graph" --project 'DMS - Arie' --run main "$@"
}

story --at 30 --layer narrator --entity scene
story --at 30 --pov ds:muichiro --predicate time_together
story --at 29 --entity parcels --predicate status
story --at 30 --entity parcels --predicate status
story --at 30 --entity arie_lunch
story --at 30 --entity arie --predicate marine_status
```

For a GitHub query, add the repository and a ref to the same command. Use a branch or commit containing all three graphs. After merge, `main` will work. The utility resolves one commit for all three and returns links to the evidence. Run `check` locally to verify the Markdown itself.

```sh
story --repo Blue-Cheesecake/NovelsContext --ref main --at 30 --layer narrator --predicate handoff
```

| Question | Command | Expected result |
| --- | --- | --- |
| What happens to Muichiro in the manga? | `story --at 14 --canon ds --entity muichiro --predicate fate` | Death after the battle with Kokushibo |
| What happened here? | `story --at 14 --layer effective --entity ds:muichiro --predicate fate` | Muichiro survived |
| Has Nezuko returned to human form? | `story --at 15 --layer effective --entity ds:nezuko --predicate form` | Unresolved at sunrise. Repeat at 16 for confirmation. |
| Where is Marine Headquarters in the shared baseline? | `story --at 27 --canon op --entity marines --predicate headquarters` | Marineford |
| Where is it in this run? | `story --at 27 --layer effective --entity op:marines --predicate headquarters` | New Marineford |
| Who remembered the second dinner? | `story --at 28 --pov op:garp --predicate dinner_recollection` | A private thought. Repeat with `--pov arie` for an empty result. |
| How did Arie’s weapon change? | `story --entity arie --predicate primary_weapon --history` | The black copy ends at 14. Tecchin’s ōdachi becomes primary at 16. |

## Canon cutoffs

The [reviewed changes](changes/) reference [Demon Slayer](../../../../DemonSlayer/Graph/manga/README.md) as `ds` and [One Piece](../../../../OnePiece/Graph/manga/README.md) as `op`. The save header pins the approved portion of each shared graph by digest. Each pin stays in force until a later save moves it forward. Shared characters keep IDs such as `ds:muichiro` and `op:garp`. This run stores its own events, relationships, divergences and knowledge.

| Story saves | `ds` | `op` | Why this boundary applies |
| --- | ---: | ---: | --- |
| 1 | 6 | 4 | SV09 entry at Gyokko’s display. Overseas baseline after Water Seven. |
| 2–13 | 7 | 4 | Village raid complete. Training is still in progress at 13. |
| 14 | 11 | 4 | Upper One encounter resolved. |
| 15 | 12 | 4 | Sunrise and Muzan’s defeat. The siblings’ immediate condition needs story evidence. |
| 16–17 | 14 | 4 | Corps dissolution, before the modern epilogue. The story has its own recovery interval. |
| 18–19 | 14 | 7 | Marineford ceasefire. |
| 20–30 | 14 | 8 | News of the sixteen bells and the opening of the gap. The run establishes succession at 24 and the headquarters move at 27 without importing all later events. |

A cutoff selects an author reference. It cannot establish who witnessed an event. Names, aliases and chapter summaries can reveal information outside a character’s experience. An effective query replaces the specific claims named by the story. A chapter summary still describes the published chapter. Use the default story view for played events, `--pov` for individual knowledge and `--layer narrator` for private scene management. Read the stance and basis of each POV record before using it.

## Source coverage

The import follows the original save boundaries in [1–6](../../Saves/dms_arie_save_points_01_to_06.md), [7–12](../../Saves/dms_arie_save_points_07_to_12.md), [13–20](../../Saves/dms_arie_save_points_13_to_20.md) and [21–27](../../Saves/dms_arie_save_points_21_to_27.md), followed by [28](../../Saves/dms_arie_save_point_28.md) and [29](../../Saves/dms_arie_save_point_29.md). [Save 30](../../Saves/dms_arie_save_point_30.md) starts the incremental record immediately after §2.582. Its [reviewed changes](changes/0030.jsonl) add five exchanges, §2.583–§2.587. The [profile](../../dms_arie_ucc_appearance_and_profile_01.md) supplies identity and equipment details. The [crew reference](../../Saves/dms_arie_x_op_crew_01.md) fixes the departure roster and selected knowledge at 17. The blank project templates supply no facts.

- `e001` through `e587` index the first occurrence of each numbered story section. The `follows` links give reading order, including flashbacks and parallel scenes. A link’s citation spans the passage. For example, `story --entity e583 --predicate follows` links Arie’s acceptance to Zenitsu’s request in `e582`.
- `story --layer narrator --entity e587` retrieves the section heading and the link from the active scene. A heading mention alone establishes neither attendance nor knowledge.
- `scene` tracks mode, setting, last section, next turn and exact stopping text. `travelers`, `ship`, `warship`, `proposal`, `study`, `assessment`, `prodence`, `parcels` and `arie_lunch` are local identifiers. `parcels` tracks the two gifts. `arie_lunch` tracks the six rice balls in the separate bundle. Use `--predicate departure_member` for the 13 people and two animals at departure.
- Every save has a handoff. Fact and POV extraction is selective. Follow citations for dialogue, qualifications, earlier player rulings and events without a dedicated claim. An empty result leaves the question open.

## Add the next save

Complete the Markdown first. Follow the [save workflow](../../../../Utilities/KnowledgeGraph/PROMPTS.md#after-each-save) and [JSONL specification](../../../../Utilities/KnowledgeGraph/SPEC.md). For Save 31, start after §2.587 and create `changes/0031.jsonl` with the new source path and save number. Reuse established IDs, end replaced states and record only newly supported claims. Keep the previous pins unless the story has crossed another approved boundary.

```sh
python3 -B "$kg" update "$graph" "$dir/changes/0031.jsonl" --dry-run
python3 -B "$kg" update "$graph" "$dir/changes/0031.jsonl"
python3 -B "$kg" check "$graph"
story --at 30 --layer narrator --entity scene
story --at 31 --layer narrator --entity scene
python3 -B "$kg" update "$graph" "$dir/changes/0031.jsonl" --dry-run
```

Build the shared graphs first if starting from the [change files](changes/) alone. To verify a clean rebuild without changing the tracked graphs, run from the repository root.

```sh
tmp=$(mktemp -d)
for collection in DemonSlayer OnePiece
do
  base="$collection/Graph/manga"
  python3 -B "$kg" update "$tmp/$collection.jsonl" "$base"/changes/*.jsonl
  cmp "$tmp/$collection.jsonl" "$base/graph.jsonl"
done
python3 -B "$kg" update "$tmp/arie.jsonl" "$dir"/changes/*.jsonl
cmp "$tmp/arie.jsonl" "$graph"
```
