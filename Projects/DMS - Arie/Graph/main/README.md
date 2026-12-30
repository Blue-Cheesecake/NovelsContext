# DMS - Arie story graph

Project `DMS - Arie`, run `main`. [graph.jsonl](graph.jsonl) covers **Saves 1–31**. Resume from the [SP31 handoff](../../Saves/dms_arie_save_point_31.md#sp31-stop) and [§2.612](../../Saves/dms_arie_save_point_31.md#e612), then apply any later increments, play and player corrections.

**Interactive Mode · Day 75 · After 17:25.** Garp’s warship is sailing from Egghead to New Marineford. Arie and Helmeppo are fishing on the aft deck. Garp has asked whether Arie expected to command a few hundred Marines as strong as Koby and Helmeppo. Arie has the next turn. Both Marines received their gifts. Garp recommended Arie for Headquarters Vice Admiral. Approval is pending.

## Resume or query

From the repository root with Python 3.10 or later, start with the narrator’s stopping point. Then check the relevant character’s knowledge and the current story state.

```sh
kg=Utilities/KnowledgeGraph/kg.py
dir='Projects/DMS - Arie/Graph/main'
graph="$dir/graph.jsonl"
story() {
  python3 -B "$kg" query "$graph" --project 'DMS - Arie' --run main "$@"
}

story --at 31 --layer narrator --entity scene
story --at 31 --pov op:helmeppo --predicate possible_assignment
story --at 29 --entity parcels --predicate status
story --at 30 --entity parcels --predicate status
story --at 31 --entity parcels --predicate status
story --at 31 --entity arie --predicate marine_status
```

For a GitHub query, add the repository and a ref to the same command. Use a branch or commit containing all three graphs. After merge, `main` will work. The utility resolves one commit for all three and returns links to the evidence. Run `check` locally to verify the Markdown itself.

```sh
story --repo Blue-Cheesecake/NovelsContext --ref main --at 31 --layer narrator --predicate handoff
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
| 20–31 | 14 | 8 | News of the sixteen bells and the opening of the gap. The run establishes succession at 24 and the headquarters move at 27 without importing all later events. |

A cutoff selects an author reference. It cannot establish who witnessed an event. Names, aliases and chapter summaries can reveal information outside a character’s experience. An effective query replaces the specific claims named by the story. A chapter summary still describes the published chapter. Use the default story view for played events, `--pov` for individual knowledge and `--layer narrator` for private scene management. Read the stance and basis of each POV record before using it.

## Source coverage

| Source | Sections | Checkpoints |
| --- | --- | --- |
| [SP01–10](../../Saves/dms_arie_save_points_01_to_10.md) | §2.1–§2.211 | [01](../../Saves/dms_arie_save_points_01_to_10.md#sp01) · [02](../../Saves/dms_arie_save_points_01_to_10.md#sp02) · [03](../../Saves/dms_arie_save_points_01_to_10.md#sp03) · [04](../../Saves/dms_arie_save_points_01_to_10.md#sp04) · [05](../../Saves/dms_arie_save_points_01_to_10.md#sp05) · [06](../../Saves/dms_arie_save_points_01_to_10.md#sp06) · [07](../../Saves/dms_arie_save_points_01_to_10.md#sp07) · [08](../../Saves/dms_arie_save_points_01_to_10.md#sp08) · [09](../../Saves/dms_arie_save_points_01_to_10.md#sp09) · [10](../../Saves/dms_arie_save_points_01_to_10.md#sp10) |
| [SP11–20](../../Saves/dms_arie_save_points_11_to_20.md) | §2.212–§2.429 | [11](../../Saves/dms_arie_save_points_11_to_20.md#sp11) · [12](../../Saves/dms_arie_save_points_11_to_20.md#sp12) · [13](../../Saves/dms_arie_save_points_11_to_20.md#sp13) · [14](../../Saves/dms_arie_save_points_11_to_20.md#sp14) · [15](../../Saves/dms_arie_save_points_11_to_20.md#sp15) · [16](../../Saves/dms_arie_save_points_11_to_20.md#sp16) · [17](../../Saves/dms_arie_save_points_11_to_20.md#sp17) · [18](../../Saves/dms_arie_save_points_11_to_20.md#sp18) · [19](../../Saves/dms_arie_save_points_11_to_20.md#sp19) · [20](../../Saves/dms_arie_save_points_11_to_20.md#sp20) |
| [SP21–30](../../Saves/dms_arie_save_points_21_to_30.md) | §2.430–§2.587 | [21](../../Saves/dms_arie_save_points_21_to_30.md#sp21) · [22](../../Saves/dms_arie_save_points_21_to_30.md#sp22) · [23](../../Saves/dms_arie_save_points_21_to_30.md#sp23) · [24](../../Saves/dms_arie_save_points_21_to_30.md#sp24) · [25](../../Saves/dms_arie_save_points_21_to_30.md#sp25) · [26](../../Saves/dms_arie_save_points_21_to_30.md#sp26) · [27](../../Saves/dms_arie_save_points_21_to_30.md#sp27) · [28](../../Saves/dms_arie_save_points_21_to_30.md#sp28) · [29](../../Saves/dms_arie_save_points_21_to_30.md#sp29) · [30](../../Saves/dms_arie_save_points_21_to_30.md#sp30) |
| [SP31](../../Saves/dms_arie_save_point_31.md) | §2.588–§2.612 | [31](../../Saves/dms_arie_save_point_31.md#sp31-stop) |

SP01 establishes the baseline. Reconstruct a stop by applying each checkpoint once through the selected save, including earlier volumes. An omission carries state forward. A missing checkpoint is a gap. Only the latest applicable handoff is current. Stop there for a historical query, even if later exchanges share the same file.

Use the save number with `--at` for every view. Follow the returned path and inclusive lines to the source, including qualifications on joined passages. For example, compare [SP29 §2.582](../../Saves/dms_arie_save_points_21_to_30.md#e582) with [SP30 §2.583](../../Saves/dms_arie_save_points_21_to_30.md#e583) using the parcel queries above. Arie accepted the errand and took custody at SP30. The [SP31 record](../../Saves/dms_arie_save_point_31.md) confirms delivery to Koby and Helmeppo. The [SP31 changes](changes/0031.jsonl) cover 25 exchanges through §2.612. Earlier handoff quotations retain their original wording, including historical link text. Use the table above for current navigation. The [originals](../../Archive/PreIncremental/README.md) are for source recovery only.

The [profile](../../dms_arie_ucc_appearance_and_profile_01.md) supplies identity and equipment details. The [crew reference](../../Saves/dms_arie_x_op_crew_01.md) fixes the departure roster and selected knowledge at 17. The blank project templates supply no facts.

- `e001` through `e612` index the first occurrence of each numbered story section. The `follows` links give reading order, including flashbacks and parallel scenes. A link’s citation spans the passage. For example, `story --entity e583 --predicate follows` links Arie’s acceptance to Zenitsu’s request in `e582`.
- `story --at 31 --layer narrator --entity e612` retrieves the section heading and the link from the active scene. A heading mention alone establishes neither attendance nor knowledge.
- `scene` tracks mode, setting, last section, next turn and exact stopping text. `travelers`, `ship`, `warship`, `proposal`, `study`, `assessment`, `prodence`, `parcels` `arie_lunch` and `go_match` are local identifiers. `parcels` tracks the two gifts. `arie_lunch` tracks the six rice balls in the separate bundle. Use `--entity go_match` for the pending game and `--pov op:helmeppo --predicate wager_ceiling` for Helmeppo’s private thought. Use `--predicate departure_member` for the 13 people and two animals at departure.
- Every save has a handoff. Fact and POV extraction is selective. Follow citations for dialogue, qualifications, earlier player rulings and events without a dedicated claim. An empty result leaves the question open.

## Add the next save

Use the [incremental prompt](../../Utilities/dms_arie_incremental_save_point_prompt.md) and complete the Markdown first. From SP31 onward write one standalone increment per requested save until the next separately requested consolidation. Follow the [save workflow](../../../../Utilities/KnowledgeGraph/PROMPTS.md#after-each-save) and [JSONL specification](../../../../Utilities/KnowledgeGraph/SPEC.md). For Save 32, start after §2.612 and create `changes/0032.jsonl` with the new source path and save number. The next new exchange would be §2.613, with `e613` following `e612`. Reuse established IDs, end replaced states and record only newly supported claims. Keep the previous pins unless the story has crossed another approved boundary.

```sh
python3 -B "$kg" update "$graph" "$dir/changes/0032.jsonl" --dry-run
python3 -B "$kg" update "$graph" "$dir/changes/0032.jsonl"
python3 -B "$kg" check "$graph"
story --at 31 --layer narrator --entity scene
story --at 32 --layer narrator --entity scene
python3 -B "$kg" update "$graph" "$dir/changes/0032.jsonl" --dry-run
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
