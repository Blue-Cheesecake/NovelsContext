# WH – Aurora | Run WH14-70F85184

[Project index](../../INDEX.md) · [Incremental saves](../../Saves/) · [Reviewed changes](changes/) · [Compiled graph](graph.jsonl) · [Graph specification](../../../../Utilities/KnowledgeGraph/SPEC.md)

The primary graph lives in `Graph/main/`. Its run ID is `WH14-70F85184`. Cite active files under `Saves/` for played intervals and exclude `Archive/`. Use the graph to locate passages, then read the Markdown. Restore every increment through the target. Only the final applicable §8 gives the current exchange. Apply later play and player corrections before acting.

## Coverage

| Graph checkpoint | Evidence | Scope |
| --- | --- | --- |
| [0](changes/0000.jsonl) | [Snapshot 00](../../wh_eunjang_class_1_4_initial_state.md) | Pre-play enrollment, 24 students including Aurora, 11 teachers and selected opening facts. This is a graph baseline only. |
| [1](changes/0001.jsonl) | [01](../../Saves/wh_aurora_save_point_01.md#sp01-stopping-point) | E01–E20, landing at the roof door |
| [2](changes/0002.jsonl) | [02](../../Saves/wh_aurora_save_point_02.md#sp02-stopping-point) | E21–E47, Dong-hyeon’s question in 1-4 |
| [3](changes/0003.jsonl) | [03](../../Saves/wh_aurora_save_point_03.md#sp03-stopping-point) | E48–E74, Gray’s question in 1-5 |

Every played event has an event node and a short summary. Participants, knowledge, relationships, abilities and possessions are selective. Consult §§3–7 for detail, §9 for threads and §8 for verbatim handoffs. Earlier dialogue survives in the form recorded in each source. An absent edge means unindexed.

- `scene` holds the narrator’s handoff. `current_thread` points to a numbered matter such as `u23`. Use `--layer narrator --entity u10 --history` to see the earlier request become deferred.
- Event IDs follow the saves, e.g. `e52`. The narrator’s `follows` edges track record order, including cutaways. Each snapshot represents the **end** of its save. Within a save, query the previous snapshot and read forward only to the requested beat.
- `aurora`, `s014` (Dong-hyeon), `s010` (Jin-u), `gray`, `eugene` and `teddy` are separate identities. Use one POV at a time. A speaker’s report proves what was heard. The stance and basis show how far the listener can rely on it.
- The canon layer holds selected [original webtoon](../../../../WeakHero/INDEX.md) comparisons for the opening through the early C013 window. No shared Weak Hero parent graph is configured. Check the [project calendar](../../wh_estimated_world_timeline_2022.md) and relevant chapter text for full context. The screen adaptation is outside this run. For `cola`, compare the canon and story timing separately. The effective view can display both because `timing` permits multiple values.

## Queries

Run from the repository root with Python 3.10 or later. Substitute the desired checkpoint. Use the same Git revision for every source in one lookup.

```sh
project='WH - Aurora'
run=WH14-70F85184
base="Projects/$project"
dir="$base/Graph/main"
graph="$dir/graph.jsonl"
kg=Utilities/KnowledgeGraph/kg.py

python3 -B "$kg" query "$graph" --project "$project" --run "$run" --at 3 --layer narrator --entity scene
python3 -B "$kg" query "$graph" --project "$project" --run "$run" --at 3 --entity shirt
python3 -B "$kg" query "$graph" --project "$project" --run "$run" --at 3 --layer effective --entity cola
python3 -B "$kg" query "$graph" --project "$project" --run "$run" --at 3 --pov gray --entity aurora
python3 -B "$kg" query "$graph" --project "$project" --run "$run" --at 2 --pov s014 --entity aurora
```

At 03, Gray has returned the loaned shirt. Dong-hyeon’s request remains open without a teaching agreement. Gray has heard an opinion on fighting back. He has no account of the store fight or family training.

## Append a save

Finish the [Markdown increment](../../Utilities/wh_aurora_save_point_prompt.md) first. Read the preceding state and the new interval. Reuse IDs and add one reviewed file per save. Cite exact inclusive Markdown lines, close old states before adding replacements, and keep private beliefs separate. Preserve history even when a new handoff replaces an old one.

For Save 04, after creating `changes/0004.jsonl`, run the following with the variables above.

```sh
change="$dir/changes/0004.jsonl"
python3 -B "$kg" update "$graph" "$change" --dry-run
python3 -B "$kg" update "$graph" "$change"
python3 -B "$kg" check "$graph"
python3 -B "$kg" update "$graph" "$change"
python3 -B "$base/Utilities/verify_saves.py"
```

Replay must report zero new rows. The verifier rebuilds in a temporary directory, compares bytes and checks the Markdown chain, event coverage and references. Compare the new and prior handoffs and affected POVs before updating the index and coverage table. For a moved source, remap its citations and rebuild from the reviewed files as described in the [graph guide](../../../../Utilities/KnowledgeGraph/README.md#consolidated-archives).
