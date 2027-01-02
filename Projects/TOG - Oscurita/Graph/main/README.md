# TOG - Oscurita · Story graph

[Project index](../../INDEX.md) · [Profile](../../tog_oscrt_ucc_appearance_and_profile.md) · [Compiled graph](graph.jsonl) · [Current stop](../../Saves/tog_oscrt_save_point_01.md#stop)

Project **`TOG - Oscurita`** uses persistent run **`OSCRT-67C98A15`** in `Graph/main/`. Coverage is **SP00–SP01**.

| Story checkpoint | Reviewed input | Events and handoff | Prequel cutoff |
| --- | --- | --- | --- |
| [SP00](../../Saves/tog_oscrt_save_point_00.md) | [0000.jsonl](changes/0000.jsonl) | `crossing` at `threshold` · narrator opens | None. Use the [opening sheet](../../../../TowerOfGod/Canon/side_story/opening.md). |
| [SP01](../../Saves/tog_oscrt_save_point_01.md) | [0001.jsonl](changes/0001.jsonl) | `e1`–`e15` · player’s turn in `lobby` | `um` through U03. UM05 is partway through U04. |

**Interactive · Paused.** On Day 0 aboard the 2F cruise ship, Urek has approached Oscurita after both were assigned to Danjon’s Fisherman class. Resume at [the final response](../../Saves/tog_oscrt_save_point_01.md#last-response). The player decides whether and how to answer Urek. Kiri’s interrupted question is still open. Training has yet to begin.

## Query the current scene

Run from the repository root at one revision. For GitHub queries append `--repo Blue-Cheesecake/NovelsContext --ref <commit>` to each command. Use that commit for all graphs and sources.

```sh
kg=Utilities/KnowledgeGraph/kg.py
graph='Projects/TOG - Oscurita/Graph/main/graph.jsonl'
query_oscurita() {
  python3 -B "$kg" query "$graph" --project 'TOG - Oscurita' --run OSCRT-67C98A15 "$@"
}
query_oscurita --at 1 --layer narrator --entity scene
query_oscurita --at 1 --layer story --entity oscurita
query_oscurita --at 1 --layer effective --entity oscurita
query_oscurita --at 1 --layer narrator --entity e15
for observer in oscurita um:urek kiri daro um:rohan um:neo; do
  query_oscurita --at 1 --pov "$observer"
done
query_oscurita --at 1 --layer canon --entity um:u03 --predicate summary
query_oscurita --at 1 --layer effective --entity um:u03 --predicate summary
python3 -B "$kg" query TowerOfGod/Graph/urek_pov/graph.jsonl --project TowerOfGod --run urek_pov --at 3 --pov urek
```

- **Chronology.** [§2.1](../../Saves/tog_oscrt_save_point_01.md#e1) is `e1`, which follows `crossing`. Each exchange through [§2.15](../../Saves/tog_oscrt_save_point_01.md#e15) has a story `follows` edge and narrator `section_title`. For a moment inside SP01, query `--at 0` and read forward only to that moment.
- **People.** `oscurita` is one character. Only `boy` has appeared. `monster` is a profile reference. Check `team_oscurita`, `team_urek` and `team_evelyn` for rosters. Use qualified IDs such as `um:urek` and `um:headon` at SP01. If a future pin exposes canon IDs for `sancho` or `berber`, document the identity links and query both histories.
- **Knowledge.** Read each holder’s evidence and stance. Consult [urek_pov](../../../../TowerOfGod/Graph/urek_pov/README.md) separately with bare IDs at the matching U checkpoint. Urek counted nine teams after Gisli announced ten. The group at the pier did not hear her private briefing. No POV claims or inherited aliases apply at SP00.

## Urek’s timeline

[Prequel graphs](../../../../TowerOfGod/Graph/urek/README.md) use a separate counter. SP01 first pins `TowerOfGod/Graph/urek/graph.jsonl` as `um` at **3**. The canon summary `um:u03_summary` records 24 selectors. The local story overrides it in the effective view because [Oscurita was the 25th successful imitator](../../Saves/tog_oscrt_save_point_01.md#e8). Keep the pin at U03 until another compatible checkpoint is complete. The class assignments alone do not complete U04.

## Verify and extend

```sh
kg=Utilities/KnowledgeGraph/kg.py
dir='Projects/TOG - Oscurita/Graph/main'
python3 -B "$kg" check "$dir/graph.jsonl"
python3 -B "$kg" update "$dir/graph.jsonl" "$dir"/changes/*.jsonl --dry-run
```

Replay should report `new_rows: 0`. Write **SP02** in `Saves/tog_oscrt_save_point_02.md` before preparing `changes/0002.jsonl`. The next new exchange is §2.16 (`e16` following `e15`). Carry forward the pin by omitting an unchanged reference. End superseded local claims, preserve earlier events and compare both snapshots. Follow the [save workflow](../../../../Utilities/KnowledgeGraph/PROMPTS.md#after-each-save) and [graph specification](../../../../Utilities/KnowledgeGraph/SPEC.md).
