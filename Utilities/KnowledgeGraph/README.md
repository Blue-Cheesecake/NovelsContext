# Novel knowledge graph

Use the graph to answer three different questions about the same scene. **What happened? Who learned it? Where is the passage?** The graph points back to the Markdown that supports each answer. A new conversation still needs the exact stopping point, any later play and the player’s corrections.

[Shared canon](#share-canon-across-stories) · [JSONL specification](SPEC.md) · [Reusable prompts](PROMPTS.md) · [Sample changes](example/02.jsonl) · [Compiled graph](example/graph.jsonl)

## Try two saves

Run from the repository root with Python 3.10 or newer. Everything uses the standard library. The [first save](example/01.md) places a lantern on the pier. In the [second](example/02.md), Kit moves it and sees that it is full. Mali still suspects it is empty.

```sh
kg=Utilities/KnowledgeGraph/kg.py
demo=Utilities/KnowledgeGraph/example
python3 "$kg" scan "$demo/01.md" --find lantern
python3 "$kg" update "$demo/graph.jsonl" "$demo/01.jsonl" "$demo/02.jsonl"
python3 "$kg" check "$demo/graph.jsonl"
python3 "$kg" query "$demo/graph.jsonl" --project Lantern --run demo --entity lantern --at 1
python3 "$kg" query "$demo/graph.jsonl" --project Lantern --run demo --pov มะลิ
```

The compiled example ships with this repository. Replaying it should report `new_rows: 0`. To build from scratch, give `update` a new output path. The tests rebuild the example and compare the bytes.

| Question | Options after `--project Lantern --run demo` | Expected answer |
| --- | --- | --- |
| Where was the lantern at Save 1? | `--entity lantern --predicate at --at 1` | Pier |
| Where is it now? | `--entity lantern --predicate at` | Boathouse |
| How did the location change? | `--predicate at --history` | Pier ends at Save 2, boathouse begins at Save 2 |
| What is in the tank? | `--predicate fuel` | Full |
| What does Mali think? | `--pov mali --predicate fuel` | Suspects empty, based on the dry can |
| What has Kit seen? | `--pov kit --predicate fuel` | Knows full, after checking the reservoir |
| What does the outline call for? | `--layer canon` | Kit is scheduled to light it |
| Who has the next reply? | `--layer narrator` | Mali owes a reply to Kit |

## Share canon across stories

Build a shared graph once for each edition or research scope. A story save names the graphs it uses and the last approved checkpoint in each. Later saves inherit those selections automatically. The story stores its own events and knowledge plus references to shared IDs. The shared sources remain read-only when updating the story.

### Try the crossover

[Sea](example/crossover/sea/source.md) and [Sky](example/crossover/sky/source.md) each have a character called Keeper. In [Crossing](example/crossover/story/source.md), Nila leaves her pier and meets Ivo at his observatory. The [story input](example/crossover/story/01.jsonl) has one header and three claims. The `check` and `update` summaries count local nodes and active edges separately from `inherited_nodes` and `canon_cutoffs`. The story contains **zero copied nodes or canon edges**.

```sh
kg=Utilities/KnowledgeGraph/kg.py
demo=Utilities/KnowledgeGraph/example/crossover
story="$demo/story/graph.jsonl"
python3 "$kg" check "$story"
python3 "$kg" query "$story" --project Crossing --run demo --layer canon
python3 "$kg" query "$story" --project Crossing --run demo --canon sea --entity Keeper
python3 "$kg" query "$story" --project Crossing --run demo --layer effective --predicate at
python3 "$kg" query "$story" --project Crossing --run demo --pov sky:keeper
```

| Selection | What the narrator gets |
| --- | --- |
| `--layer canon` | The two original locations with separate IDs, `sea:post` and `sky:post`. Sea chapter 2 is outside the approved range. |
| `--canon sea --entity Keeper` | Only Nila at Salt Pier. Unscoped `Keeper` is ambiguous. |
| `--layer effective --predicate at` | Nila and Ivo at Glass Observatory. The story supersedes Nila's original location. Each row keeps its source layer. |
| `--pov sky:keeper` | Ivo suspects where Nila came from because he saw her ticket. |
| No view flag | Only the two played story facts. |

To use the GitHub copy, append `--repo Blue-Cheesecake/NovelsContext --ref codex/novel-knowledge-graph` to a query before merge. Use `--ref main` after merge.

### Set up DMS - Arie or another crossover

1. Read the project index, applicable player instructions and approved sources. Define the edition and scope for each collection. For instance, a project may use one world's full chronology and only another world's geography. Build a narrower shared graph when only part of an edition applies. A reference includes **all** canon claims through its cutoff.
2. Use the [shared canon prompt](PROMPTS.md#build-a-shared-canon) with each collection's `Canon/` Markdown. Store reviewed changes under `<collection>/Graph/<edition>/changes/` and generate `graph.jsonl` beside that folder. For these standalone inputs, `project` identifies the collection, `run` identifies the edition, and every edge has `layer` set to `canon`. Map numbered checkpoints to the edition's timeline and document that mapping. Do not infer a chapter number from a story save number.
3. Add `inherits` to the first applicable story change file. Use real graph paths, identities and approved cutoffs. The following **illustrative** header assumes two already-built manga graphs, a run named `main` and the specified source range. Replace the example numbers and citation with reviewed values. This PR does not create these project graphs.

```jsonl
{"type":"save","v":1,"project":"DMS - Arie","run":"main","save":28,"path":"Projects/DMS - Arie/Saves/dms_arie_save_point_28.md","lines":[1,3],"inherits":[{"as":"ds","path":"DemonSlayer/Graph/manga/graph.jsonl","project":"DemonSlayer","run":"manga","at":12},{"as":"op","path":"OnePiece/Graph/manga/graph.jsonl","project":"OnePiece","run":"manga","at":8}]}
```

4. Reference shared characters directly, for instance `ds:muichiro` and `op:garp` if those IDs exist. Keep Arie and run-specific events local. A story edge can use shared IDs as subject, object or POV holder. Avoid a second node for a character already in a parent.
5. Build the story with `update` as usual. Use `--layer canon` to consult both sources, `--canon op` for One Piece alone, `--layer effective` for the baseline with played changes, and `--pov op:garp` for Garp's own records. A baseline event is still a possibility until play confirms it.
6. For the next save, omit `inherits` to carry everything forward. To advance only One Piece, include just its full reference with a higher `at`. Keep the existing alias, path and identity. Run `check` and compare both saves. The [specification](SPEC.md#shared-canon-inheritance) explains cutoff changes, corrections and overrides.

For an existing story with duplicated canon, start with a fresh build from reviewed changes. Match IDs deliberately, replace duplicate references, keep unique story and POV rows, then compare before and after snapshots. Keep older Git revisions for review. A new import by itself never deduplicates historical rows.

## Generate a graph from existing Markdown

1. Open `Projects/<exact name>/INDEX.md`, any local rules and the [shared instructions](../../Shared/base_narration_instructions.md). Identify the run and the latest applicable save. Follow the [project layout](../../Projects/AGENTS.md). The primary graph uses `Graph/main/`. Keep independent runs in separate folders. Use the persistent run ID recorded in the project, which may differ from the folder name.
2. **Choose coverage.** For complete history, start at baseline 0 or the first played save. For a fast start, seed one reviewed snapshot at the latest save. Earlier dates stay outside coverage. Track the scope and any gaps in a short project note.
3. **Locate evidence.** Scan the project profile, continuity, chosen canon passages and saves. `scan` prints one JSON object per nonblank Markdown line with its repository path, inclusive line range and text. Use literal `--find` and inclusive `--start` / `--end` to limit the output. Read surrounding paragraphs and table headers before interpreting a match.
4. **Review the meaning.** A person or an assistant using the [import prompt](PROMPTS.md#initial-import) writes one small change file per save. Map alternate names to stable IDs, separate testimony from fact and identify the person who learned each claim. Python reads the selected Markdown passages, can copy exact text with `extract`, calculates evidence hashes and validates graph structure. It cannot decide whether a joke, rumor or future plan is true.
5. **Build in numeric order.** Keep reviewed input in `Projects/<exact name>/Graph/main/changes/0001.jsonl` and the generated graph alongside `changes/` as `graph.jsonl`. Use zero-padded filenames for sorting and integers inside JSON. When the project indexes a separate baseline, include `0000.jsonl` first. The [WH – Aurora example](../../Projects/WH%20-%20Aurora/Graph/main/README.md) below replays all reviewed changes and queries the second handoff.

```sh
kg=Utilities/KnowledgeGraph/kg.py
project='WH - Aurora'
run=WH14-70F85184
base="Projects/$project"
dir="$base/Graph/main"
graph="$dir/graph.jsonl"
python3 "$kg" scan "$base/Saves/wh_aurora_save_point_02.md" --start 1 --end 19
python3 "$kg" update "$graph" "$dir"/changes/*.jsonl --dry-run
python3 "$kg" update "$graph" "$dir"/changes/*.jsonl
python3 "$kg" check "$graph"
python3 "$kg" query "$graph" --project "$project" --run "$run" --at 2 --layer narrator --entity scene
```

### Example of a first import at Save 2

The [WH – Aurora handoff](../../Projects/WH%20-%20Aurora/Saves/wh_aurora_save_point_02.md#sp02-resume) says who has the next turn and identifies E21–E47 as new. Here is a deliberately small **alternative** seed for that save. It covers just the mode and turn. The published graph reuses the earlier IDs and closes the previous handoff.

```jsonl
{"type":"save","v":1,"project":"WH - Aurora","run":"WH14-70F85184","save":2,"path":"Projects/WH - Aurora/Saves/wh_aurora_save_point_02.md","lines":[9,15]}
{"type":"node","id":"scene","kind":"scene","name":"Active scene","lines":[16,19]}
{"type":"node","id":"aurora","kind":"character","name":"Aurora A. Fiora","lines":[113,113]}
{"type":"edge","id":"mode_02","subject":"scene","predicate":"mode","value":"Interactive","layer":"narrator","lines":[5,5]}
{"type":"edge","id":"turn_02","subject":"scene","predicate":"next_turn","object":"aurora","layer":"narrator","lines":[5,7]}
```

Use it in a separate trial graph if you want to check that mapping. Read the cited passage before reusing line numbers in another revision.

### Consolidated archives

Use the project index to identify active volumes in `Saves/`. Verify each entry’s boundaries. For example, [DMS – Arie 21–30](../../Projects/DMS%20-%20Arie/Saves/dms_arie_save_points_21_to_30.md) contains ten increments. Keep one change file per logical save even when several cite the same Markdown file. Exclude `Archive/PreIncremental/`, repeated appendices, historical pause instructions and duplicate copies from the active import.

If consolidation moves the evidence, map the old citations to the new ranges, preserving IDs and save numbers. Rebuild into a fresh file and compare the records with the previous graph. A pure relocation changes paths and lines while keeping excerpt hashes and story content stable. Review any changed wording separately before replacing the graph. Keep an older Git revision for audit.

## Query from GitHub

Once the branch containing the graph is available, run the local Python utility with a repository-relative graph path. Use `--ref codex/novel-knowledge-graph` to try this PR before merge, or a full commit SHA for repeatable queries. The command below targets `main` after merge.

```sh
python3 Utilities/KnowledgeGraph/kg.py query Utilities/KnowledgeGraph/example/graph.jsonl \
  --repo Blue-Cheesecake/NovelsContext --ref main \
  --project Lantern --run demo --at 2 --entity lantern --pov kit
```

The reader resolves the [commit](https://docs.github.com/en/rest/commits/commits#get-a-commit), downloads the story and each distinct shared graph once via the [Contents API](https://docs.github.com/en/rest/repos/contents#get-repository-content) at that SHA and filters it in memory. Results include the revision and links to the source lines at the same SHA. Reuse that revision for follow-up queries. Public repositories work without credentials. For private repositories set `GITHUB_TOKEN` in the environment with read access to contents. Keep credentials out of project files.

- **With a GitHub connector only**, resolve the desired branch once, fetch the exact graph and its declared parents at that SHA and use the [lookup prompt](PROMPTS.md#look-up-a-scene). Follow each match to its Markdown range. Use a checkout or the CLI if a connector truncates the graph. Search snippets can miss the row that ended a fact.
- **For large graphs**, use a local checkout. The remote reader caps each file at 32 MiB. A query loads the entire story and its referenced canon files. For repeated lookups, reuse the `Graph` returned by `kg.checked(path, Sources())` in Python. A missing or inaccessible graph means use the source records and report the gap.
- **For narration**, check freshness against the latest relevant save and subsequent conversation. Remote `query` checks graph structure and marks the evidence `unverified` until you inspect the sources. Local `query` and `check` read the Markdown and verify the story citations and every inherited citation up to each selected cutoff. A matching digest confirms that the cited text is unchanged. It cannot confirm the interpretation or discover unindexed events.

## Update after each save point

Finish the normal Markdown save while play is paused. Record only the changes since the previous checkpoint, including changes away from the player. Use the [save prompt](PROMPTS.md#after-each-save) and the [record rules](SPEC.md). Here is a worked command sequence for a future Save 3, using the shell variables from the import example.

```sh
change="$dir/changes/0003.jsonl"
python3 "$kg" update "$graph" "$change" --dry-run
python3 "$kg" update "$graph" "$change"
python3 "$kg" check "$graph"
python3 "$kg" query "$graph" --project "$project" --run "$run" --at 2 --layer narrator
python3 "$kg" query "$graph" --project "$project" --run "$run" --at 3 --layer narrator
git diff -- "$graph"
```

Compare both snapshots and each affected character’s POV. Commit the approved Markdown, change file and graph together on a branch. Review the diff and open a PR. If the base advanced, replay against the new base and resolve disagreements in the source and change files. Avoid hand-merging generated rows. For a full rebuild, pass all the ordered change files to `update` with a new output path and compare it with the checked-in version.

A save created only in ChatGPT stays outside GitHub until its publication is authorized. Keep any private graph with its private sources. There is no background sync or automatic publishing.

## Checks

```sh
python3 -B -m unittest discover -s Utilities/KnowledgeGraph -v
```

The tests run offline, including mocked GitHub responses. The pull request check runs the tests and verifies Markdown citations for the examples, shared canon and project graphs in the conventional layout when the utility, workflow or graph files change. For branches in the same public repository the workflow also runs a live GitHub query against the PR commit. Run `check` locally after moving or editing any cited Markdown.
