# TOG - Oscurita · Story graph

[Project index](../../INDEX.md) · [Profile](../../tog_oscrt_ucc_appearance_and_profile.md) · [Compiled graph](graph.jsonl) · [Current stop](../../Saves/tog_oscrt_save_point_02.md#stop)

Project **`TOG - Oscurita`** uses persistent run **`OSCRT-67C98A15`** in `Graph/main/`. Coverage is **SP00–SP02**.

| Story checkpoint | Reviewed input | Events and handoff | Prequel cutoff |
| --- | --- | --- | --- |
| [SP00](../../Saves/tog_oscrt_save_point_00.md) | [0000.jsonl](changes/0000.jsonl) | `crossing` at `threshold` · narrator opens | None. Use the [opening sheet](../../../../TowerOfGod/Canon/side_story/opening.md). |
| [SP01](../../Saves/tog_oscrt_save_point_01.md) | [0001.jsonl](changes/0001.jsonl) | `e1`–`e15` · player’s turn in `lobby` | `um` through U03. UM05 is partway through U04. |
| [SP02](../../Saves/tog_oscrt_save_point_02.md) | [0002.jsonl](changes/0002.jsonl) | `e16`–`e37` · player’s turn at the door of `urek_room` | `um` through U04. UM07 is partway through U05. |

**Interactive · Paused.** Day 0, evening on the 2F cruise ship. Oscurita is in his first form at the open door. Neo has answered who left. Urek has asked [whether Oscurita knows how to use Shinsu](../../Saves/tog_oscrt_save_point_02.md#last-response). Resume with the player’s response. Leave Oscurita’s knowledge, movement and actions open.

## Query the current scene

Run from the repository root at one revision. For GitHub queries append `--repo Blue-Cheesecake/NovelsContext --ref <commit>` to each command. Use that commit for all graphs and sources.

```sh
kg=Utilities/KnowledgeGraph/kg.py
graph='Projects/TOG - Oscurita/Graph/main/graph.jsonl'
query_oscurita() {
  python3 -B "$kg" query "$graph" --project 'TOG - Oscurita' --run OSCRT-67C98A15 "$@"
}
query_oscurita --at 2 --layer narrator --entity scene
query_oscurita --at 2 --layer story --entity oscurita
query_oscurita --at 2 --layer effective --entity oscurita
query_oscurita --at 2 --layer narrator --entity e37
for observer in oscurita um:urek kiri daro heidi um:danjon um:rohan um:rue um:evelyn um:neo; do
  query_oscurita --at 2 --pov "$observer"
done
query_oscurita --at 2 --layer story --entity um:urek
query_oscurita --at 2 --layer effective --entity um:neo
query_oscurita --at 2 --layer canon --entity um:u04 --predicate summary
query_oscurita --at 2 --layer canon --entity um:u03 --predicate summary
query_oscurita --at 2 --layer effective --entity um:u03 --predicate summary
python3 -B "$kg" query TowerOfGod/Graph/urek_pov/graph.jsonl --project TowerOfGod --run urek_pov --at 4 --pov urek
```

- **Chronology.** [§2.1](../../Saves/tog_oscrt_save_point_01.md#e1) is `e1`, which follows `crossing`. [§2.16](../../Saves/tog_oscrt_save_point_02.md#e16) follows [§2.15](../../Saves/tog_oscrt_save_point_01.md#e15). Each exchange through [§2.37](../../Saves/tog_oscrt_save_point_02.md#e37) has a story `follows` edge and narrator `section_title`. For a moment inside SP01 or SP02, query the preceding save (`--at 0` or `--at 1` respectively) and read forward only to that moment.
- **People.** `oscurita` is one character. Only `boy` has appeared. `monster` is a profile reference. Check `team_oscurita`, `team_urek` and `team_evelyn` for rosters. Use qualified IDs such as `um:urek` and `um:headon` from SP01 onward. The Spear Bearer instructor uses local ID `heidi` because U04 has no matching node. If a future pin exposes canon IDs for `sancho`, `berber` or `heidi`, document the identity links and query both histories.
- **Knowledge.** Read each holder’s evidence and stance. Consult [urek_pov](../../../../TowerOfGod/Graph/urek_pov/README.md) separately with bare IDs at the matching U checkpoint. Urek counted nine teams after Gisli announced ten. The group at the pier did not hear her private briefing. No POV claims or inherited aliases apply at SP00.
- **Evening witnesses.** [§2.37](../../Saves/tog_oscrt_save_point_02.md#e37) spans separate scenes. Kiri heard Daro report his twelve-centimeter improvement. Neo noticed Rue’s shirt and showed Urek a Baang before Oscurita arrived. Keep those observations separate from what Oscurita heard and saw at the door.

## Urek’s timeline

[Prequel graphs](../../../../TowerOfGod/Graph/urek/README.md) use a separate counter. SP01 first pins `TowerOfGod/Graph/urek/graph.jsonl` as `um` at **3**. The canon summary `um:u03_summary` records 24 selectors. The local story overrides it in the effective view because [Oscurita was the 25th successful imitator](../../Saves/tog_oscrt_save_point_01.md#e8). This override remains active at SP02.

SP02 advances `um` to **4** after [Danjon’s exercise](../../Saves/tog_oscrt_save_point_02.md#e18) and [Rohan’s coaching](../../Saves/tog_oscrt_save_point_02.md#e21). [U05](../../../../TowerOfGod/Canon/side_story/windows.md) remains partial. The room scene shows no visible effect above Urek’s palm. An outside observation and a conclusion about success or failure remain open.

## Verify and extend

```sh
kg=Utilities/KnowledgeGraph/kg.py
dir='Projects/TOG - Oscurita/Graph/main'
python3 -B "$kg" check "$dir/graph.jsonl"
python3 -B "$kg" update "$dir/graph.jsonl" "$dir"/changes/*.jsonl --dry-run
```

Replay should report `new_rows: 0`. Write **SP03** in `Saves/tog_oscrt_save_point_03.md` before preparing `changes/0003.jsonl`. The next new exchange is §2.38 (`e38` following `e37`). Carry forward the pin by omitting an unchanged reference. End superseded local claims, preserve earlier events and compare both snapshots. Follow the [save workflow](../../../../Utilities/KnowledgeGraph/PROMPTS.md#after-each-save) and [graph specification](../../../../Utilities/KnowledgeGraph/SPEC.md).
