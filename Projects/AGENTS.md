# Story project layout

Use these defaults for new projects and migrations. Start at `Projects/<exact ChatGPT project name>/INDEX.md`. Follow the paths and run ID recorded there for an existing project. Keep each story’s history separate, even when two projects share a character or canon.

## Where files belong

Paths below are relative to the project directory. Add optional directories when they have content.

| Path | Purpose |
| --- | --- |
| `INDEX.md` | Identify the active run and baseline. Link the profile, rules, research, ordered saves, current stopping point and graph guide. List exceptions to this layout here. |
| `AGENTS.md`, `continuity.md` | Keep project-specific instructions and continuity decisions here when needed. Link the [shared narration rules](../Shared/base_narration_instructions.md). |
| Project root and `Images/` | Store profiles, opening state, project calendars and their visual references. Link shared research from its collection. |
| `Saves/` | Put active increments and complete incremental volumes directly here. Use `<prefix>_save_point_NN.md` or `<prefix>_save_points_NN_to_MM.md`. |
| `Archive/PreIncremental/` | Preserve the previous cumulative edition and a short recovery README. Retain original subdirectories when needed to preserve provenance or avoid collisions. |
| `Graph/main/README.md` | Record the primary graph’s run ID, coverage, source mapping, query examples and update steps. |
| `Graph/main/changes/NNNN.jsonl` | Store one reviewed input per logical save. Reserve `0000.jsonl` for a separately indexed opening baseline, when present. |
| `Graph/main/graph.jsonl` | Compile the reviewed inputs in numeric order with the [graph utility](../Utilities/KnowledgeGraph/README.md). |
| `Utilities/` | Keep project-specific prompts and checks here. Put reusable tooling under the repository’s `Utilities/`. |

The directory `main` identifies the primary graph. Pass the persistent ID from the graph header to `--run`. For example, [WH – Aurora](WH%20-%20Aurora/INDEX.md) uses `WH14-70F85184` in `Graph/main/`. Give an independent run its own graph directory and identify its save sources in the index. Keep shared canon graphs under their collections.

## Read and extend a chain

1. Load the baseline once. Apply every numbered increment through the target in order. A volume can supply a number when it contains the complete entry. Use the index to select one source per number and stop at a gap. Exclude `Archive/` from ordinary restoration and graph imports.
2. Carry forward facts, relationships, knowledge limits and unresolved actions until changed. Only the target’s closing exchange determines the current turn. Account for subsequent play and player corrections.
3. Record only the new interval and its precise handoff. Update the index. When updating a graph, cite the active Markdown, append the reviewed change file, compile and check the result. Confirm replay adds zero rows and check both the previous and new scenes.

## Move an existing project

Record the source revision and coverage before moving files. Preserve original bytes under `Archive/PreIncremental/` and identify the replacement chain in its README. Update links, prompts, scripts and predecessor digests. When paths or lines change, remap the evidence and rebuild from reviewed inputs. Compare event order, final exchanges and character knowledge before and after the move. Keep stable run, entity and event IDs.

Examples include [DMS – Arie’s volumes](DMS%20-%20Arie/Saves/) and [WH – Aurora’s individual saves](WH%20-%20Aurora/Saves/).
