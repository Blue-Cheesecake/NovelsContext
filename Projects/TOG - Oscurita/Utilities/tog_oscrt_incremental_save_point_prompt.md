# TOG - Oscurita · Incremental save point prompt

Create **one incremental save** for Aecheonsa Neroma Oscurita, starting with SP01. Run this only when the player requests a save. Pause play throughout. Never advance the clock, resolve a choice or add words, thoughts, actions or transformations for Oscurita.

**Normal save.** Write and verify the Markdown first. Extend the story graph, update its guide and the project index, then open one pull request for review. Executing this prompt for a normal save authorizes publication of those files to the **public** [Blue-Cheesecake/NovelsContext](https://github.com/Blue-Cheesecake/NovelsContext) repository. Exclude unrelated conversation, personal information, credentials and working files. Never push directly to `main` or merge the PR.

**Markdown only.** When the player specifies this option, return the verified save file and stop before any graph or repository writes. Reading, reviewing or adapting this prompt never starts a save. A continuity lookup or a request to continue play also leaves GitHub unchanged.

## How to run

Use this request in the story conversation after the first new play.

```text
(Request — Create Save Point 01)
Execute Projects/TOG - Oscurita/Utilities/tog_oscrt_incremental_save_point_prompt.md from Blue-Cheesecake/NovelsContext on main. Use Projects/TOG - Oscurita/Saves/tog_oscrt_save_point_00.md as the predecessor.
```

For later saves, change both numbers. You can also name just the predecessor and request the next save. Append `Markdown only` for a private file. Examples in this prompt establish no story events.

## 1. Find the exact interval

| Item | Rule |
| --- | --- |
| Project and run | `Projects/TOG - Oscurita/` · `OSCRT-67C98A15`. The directory `Graph/main/` holds this run. |
| Number | Use the requested integer N ≥ 1. Its predecessor is N−1. If only the predecessor is supplied, add one. Display save numbers with at least two digits. |
| Sources | Load the [profile](../tog_oscrt_ucc_appearance_and_profile.md) and [SP00 baseline](../Saves/tog_oscrt_save_point_00.md) once. Apply every indexed increment through N−1 in order, then the complete new interval. |
| Destination | `Saves/tog_oscrt_save_point_{NN}.md` within this project. Preserve all earlier saves. |

**Opening boundary.** [SP00 stops](../Saves/tog_oscrt_save_point_00.md#exact-stop) on Day 0 immediately after Oscurita’s independent crossing. He is just inside the Tower in his first form. The narrator opens in Interactive mode when play begins. No one has spoken. Urek is offstage. The exact floor, arrival order, witnesses, Pocket and shared language are open. Begin with the actual opening contribution after this boundary. Do not resave the crossing or impose that starting state on later play.

**Every save.** Start on `main` unless the player specifies another ref. Check the index, target path, branches and PRs for this checkpoint before drafting. Handle a retry under §7. If the exact predecessor exists only in a single verified open save PR for this run, use its branch as the base for a dependent PR. Leave the earlier PR untouched. Resolve the selected base to **one commit** for the graph and all sources.

1. Read the [project index](../INDEX.md), [layout](../../AGENTS.md), [shared narration rules](../../../Shared/base_narration_instructions.md), any local rules, [graph guide](../Graph/main/README.md) and the predecessor’s final exchange. Follow the [graph commands](../../../Utilities/KnowledgeGraph/README.md), [lookup procedure](../../../Utilities/KnowledgeGraph/PROMPTS.md#look-up-a-scene) and [specification](../../../Utilities/KnowledgeGraph/SPEC.md).
2. Confirm the project, persistent run and coverage against the graph header. At the latest indexed checkpoint at or before N−1, query `--layer narrator --entity scene`, then `--layer story` and `--layer effective` for each affected entity, `--pov` for each relevant observer and `--layer canon` separately. Read the cited Markdown and follow the [Urek-era index](../../../TowerOfGod/Canon/side_story/index.md) to the relevant scenes and witness limits. Repeat for changes of scene, time, viewpoint or cast using only evidence available at that point. Missing POV rows leave knowledge open.
3. Locate the last covered contribution by its actual content, including any unanswered input. Review all subsequent story turns in this run across available sessions, parallel scenes, corrections and lasting directions up to the save request. Repeated quotations and save discussions add no play. If the graph lags or is unavailable, follow the approved fallback in the shared rules, apply verified Markdown in order and disclose the gap. Require an unbroken graph through N−1 before appending.
4. If a source is missing, look for the exact passage in this run’s active records and authorized conversation history. Ask for only the unresolved gap before issuing a complete save. Never reconstruct dialogue from a summary, a graph, canon or memory. Exclude `Archive/PreIncremental/` and other projects.

## 2. Preserve only new material

Start with a blank document. Record only what this interval adds, changes, corrects or resolves. Omission carries prior state forward. Refer to older material by save and section. Avoid recaps, previous transcripts, unchanged inventories, profile copies, complete cast lists and cumulative appendices, including collapsed blocks.

- Preserve every new contribution **once, verbatim**. Label player input and narrator response separately. Keep Thai and English, spelling, punctuation, line breaks, dialogue tags, thoughts and formatting. Use fences longer than any embedded runs of backticks. Keep player directions distinct from in-world speech and knowledge.
- Number the first actual exchange **§2.1**, even if it consists solely of the narrator’s opening. Continue globally from the last assigned exchange number. A player turn and its response form one exchange. Include only the parts supplied. If a save ends on unanswered player input, preserve it and mark the response pending. In the next save link back to that ID, record only the new response under the same ID and count it as a completion. Never fabricate the missing half.
- Separate a new report about the past from an event occurring now. Distinguish promises, acceptance, transfer of custody and fulfillment. Record consequential intermediate changes even if the final state looks familiar.
- For a correction or lasting direction, record the player’s exact wording once in §3 or link to its occurrence in §2. For a correction, cite the affected save or exchange, describe the scope and distinguish a retroactive correction from a later development. Preserve unaffected history. For a correction or lasting direction alone, retain the last exchange ID (or `crossing` before §2.1), record zero new exchanges and point to the prior stop unless it changed.
- With no new play, correction, lasting direction or interrupted publication, report that nothing needs saving. Leave the number unused.

## 3. Write the Markdown

Use concise English reference notes around the original source text. Replace the placeholders, link the predecessor and final contribution, repeat §2 entries in order and omit unused fields. Use a stable anchor such as `<a id="e1"></a>` for each new exchange.

```markdown
# TOG - Oscurita · Save Point {NN}

**Incremental · OSCRT-67C98A15 · Requires SP00 through SP{previous}**
**Previous** — {relative link to the predecessor and its exact stop}
**Coverage** — {exchange range, new count, any completion or correction}
**Last covered exchange** — {ID and link}

## 1. Exact stopping point

{Mode, viewpoint, time, floor or location, positions, current form and immediate constraints.}
{Who acts next, pending choice or question, and a link to the last exact line or action.}
{Last compatible completed Urek checkpoint, or none. Identify any partial scene.}

## 2. New exchanges

<a id="e{number}"></a>

### §2.{number} · {short title}

**Player input**
{Verbatim fenced source, if present}

**Narrator response**
{Verbatim fenced source, if present}

## 3. Continuity changes

{Changed fact, consequence, affected people, evidence and source exchange ID.}
```

Use §3 as a short index. Link back to §2 instead of quoting the closing exchange again. Where relevant, track the following.

- **Oscurita.** Track the active form, who saw each form and who can connect them. Record actual displays, costs, injuries and recovery. The comparison to Urek covers base strength, endurance and speed in either form. It grants no techniques, equipment, rank or transformation multiplier.
- **Witnesses.** Separate sight, hearing, comprehension, translation, testimony, suspicion and private thought. Distinguish knowing a name, Irregular status, origin and possible kinship. Oscurita’s origin in The Darkness is established for this story. His precise kinship with Phantaminum is open. Urek’s likely recognition remains conditional until played. Others need their own evidence. The player controls Oscurita’s private reactions and disclosures.
- **The climb.** Record changes to entry timing, passage, tests, objectives, rules, timers, teams, eliminations, permissions, Pockets, possessions, relationships, commitments and off-screen developments. Preserve uncertainty, unresolved consequences and canon divergences. A mention of an episode alone establishes no completed action.

## 4. Verify and save the file

Check the boundary against the predecessor, numbering and counts, verbatim source coverage, evidence for each change, and the precise turn owed at the stop. Preserve unanswered choices and the active mode, including any return from a one-off passage. Remove duplicated history and unsupported conclusions.

Save the verified Markdown and keep a downloadable copy. Keep validation output, graph records and PR metadata outside the story file. For **Markdown only**, return the file, predecessor, range, count and mode now. Otherwise proceed to the graph.

## 5. Extend the story graph

Follow [After each save](../../../Utilities/KnowledgeGraph/PROMPTS.md#after-each-save). Use a clean checkout of the selected commit or assemble the same paths through GitHub, including the utility modules, reviewed inputs, graphs and all cited Markdown needed for validation. Limit the PR to the following files under `Projects/TOG - Oscurita/`.

| Path | Change |
| --- | --- |
| `Saves/tog_oscrt_save_point_{NN}.md` | Add the exact verified file. |
| `Graph/main/changes/{NNNN}.jsonl` | Add one reviewed input, padded to four digits, starting with `0001.jsonl`. |
| `Graph/main/graph.jsonl` | Compile the new block with `kg.py`, preserving the entire earlier prefix. |
| `Graph/main/README.md` | Refresh coverage, handoff, event IDs, cutoff history, lookup examples and next save. |
| `INDEX.md` | Link the save and reviewed input, update the current stop, run coverage, canon scope and next number. Keep the baseline, prior links and reusable prompt. |

### Map the changes

Use [0000.jsonl](../Graph/main/changes/0000.jsonl) and the latest reviewed input as models. Begin UTF-8 JSONL with one v1 `save` header for project `TOG - Oscurita`, run `OSCRT-67C98A15`, integer N and the full repository-relative Markdown path. Supply one-based inclusive physical `lines` on **every row**, including the header and closures. Recheck citations after the last edit. Let the compiler supply hashes.

- Reuse `scene`, `oscurita`, `crossing`, `threshold`, `boy` and `monster`. The forms belong to one character. Reuse other existing IDs and declare new nodes before use. Give new nodes and edges distinct, unused IDs.
- Map §2.1 to event `e1` with a story `follows` edge to `crossing`. Each new numbered event follows the preceding event and gets a narrator `section_title`. This records transcript order across scene shifts. Date flashbacks separately. Reuse a pending event for its completion. Corrections alone create no event.
- Add supported `story` changes. Use `end` on each superseded local edge before its replacement, including a changed `current_form`. Preserve the historical crossing. For a retroactive correction, use reason `corrected`. A reviewed save with no graph changes may have just the header.
- Update each affected `pov` independently with a character `holder`, supported `stance` and specific `basis`. Close a belief only on evidence of a change for that holder.
- Reconcile the narrator’s `scene` with §1 of the save. Retire stale opening instructions, clock, location, viewpoint, witnesses, timing, mode, `last_action`, `next_turn`, `pending_reply`, `unresolved` and `canon_cutoff` where changed. Check for contradictions even on predicates that allow multiple values. Keep unchanged claims active.

### Track the prequel cutoff

Use [the prequel timeline](../../../TowerOfGod/Canon/side_story/windows.md) and [canon graph guide](../../../TowerOfGod/Graph/urek/README.md). The story save, exchange, episode, floor and U checkpoint have independent numbers. Compare the actual last completed action to the scene boundaries. Preserve played divergences and any partial progress in Markdown.

- **Before U01.** SP00 has no parent. Use the [opening guide](../../../TowerOfGod/Canon/side_story/opening.md). Omit `inherits` until a compatible checkpoint is complete. U01 requires Urek’s decision and Headon opening the way for him. Oscurita’s crossing alone settles neither.
- **First compatible checkpoint.** Add the following reference inside the header’s `inherits` array using the verified integer cutoff. This example applies only if U01 is the last completed compatible stop.

```json
{"as":"um","path":"TowerOfGod/Graph/urek/graph.jsonl","project":"TowerOfGod","run":"urek","at":1}
```

- **Later saves.** Omit unchanged references to carry them forward. Advance `um` only when further compatible actions have been established. Never lower or rebind a pin. If a correction conflicts with a prior pin, flag it for review and preserve the verified Markdown. Use local story overrides for divergences. Never close parent edges or modify shared graphs.
- **Identity and knowledge.** Use `um:urek` and `um:headon` once exposed. If a person appears before their canon ID is available, give them a stable local character ID. When identity is established and both IDs exist, document the link and check both IDs for earlier evidence. The tool does not combine their histories automatically. At a completed cutoff, query [urek_pov](../../../TowerOfGod/Graph/urek_pov/README.md) separately using `TowerOfGod/Graph/urek_pov/graph.jsonl` with `--project TowerOfGod --run urek_pov --at K --pov urek` (substitute the completed U number and relevant bare holder). Never inherit that witness graph. Keep Bam’s chronology separate. Canon testimony alone cannot establish an encounter with Oscurita.

## 6. Validate before publishing

Run from the repository root with Python 3.10 or later. Set `N` to the **unpadded decimal** target (for SP01, `N=1`). Capture the affected story, effective, canon and POV views before the update as well as the handoff below.

```sh
set -eu
: "${N:?Set N to the unpadded target save number}"
kg=Utilities/KnowledgeGraph/kg.py
dir='Projects/TOG - Oscurita/Graph/main'
graph="$dir/graph.jsonl"
change=$(printf '%s/changes/%04d.jsonl' "$dir" "$N")
query_oscurita() {
  python3 -B "$kg" query "$graph" --project 'TOG - Oscurita' --run OSCRT-67C98A15 "$@"
}
prior=$((N-1))
scratch=$(mktemp -d)
query_oscurita --at "$prior" --layer narrator --entity scene > "$scratch/before.json"
python3 -B "$kg" update "$graph" "$change" --dry-run
python3 -B "$kg" update "$graph" "$change"
python3 -B "$kg" check "$graph"
query_oscurita --at "$prior" --layer narrator --entity scene > "$scratch/after.json"
cmp "$scratch/before.json" "$scratch/after.json"
query_oscurita --at "$N" --layer narrator --entity scene
query_oscurita --at "$N" --layer story --entity oscurita
query_oscurita --at "$N" --layer effective --entity oscurita
query_oscurita --at "$N" --pov oscurita
query_oscurita --at "$N" --layer canon
python3 -B "$kg" update "$graph" "$change" --dry-run
python3 -B "$kg" update "$scratch/rebuilt.jsonl" "$dir"/changes/*.jsonl
cmp "$graph" "$scratch/rebuilt.jsonl"
```

Require verified evidence, latest save N, unchanged prior history, **zero new rows on replay** and a byte-identical rebuild. Compare all affected entities and witnesses at both stops with their sources. Verify changed pins, closed states, pending actions and Markdown links. Repair the reviewed input and recompile from the clean predecessor if needed. Never hand-edit compiled JSONL.

## 7. Publish once and return the result

1. Recheck the base, target number and existing PRs. If the base moved, reconcile and repeat validation. Inspect the diff for only the five files in §5. Confirm the delivered Markdown and staged file match byte for byte.
2. Use a dedicated branch such as `codex/tog-oscurita-sp01`. Commit the files together and open **one** PR titled `TOG - Oscurita | Save Point {NN} and story graph` against `main` or the verified predecessor branch from §1. Include the interval, graph coverage, checks and any dependency. Keep unrelated conversation out of the description.
3. Verify the PR URL, open state, base, head commit, changed paths and committed contents on GitHub. Leave it open for review.

**Retries.** Reuse the exact verified save, branch and matching PR. If merged and complete, return the existing links. If interrupted, finish only missing steps even without new play. Never overwrite a conflicting checkpoint, force-push, silently renumber or duplicate a PR. On failure, preserve the verified Markdown, identify the blocked step and keep unvalidated changes off GitHub.

**Delivery.** Return the Markdown and PR links, predecessor, exchange range and count, active mode, graph coverage, completed U checkpoint if any, validation result and any required merge order. Stay paused.

## 8. Resume in a future session

Follow the [index](../INDEX.md) from SP00 through the requested save, applying each checkpoint once. If a later authorized consolidation replaces individual files, use the indexed replacement only. Check for gaps. Query the graph at the requested stop, read the supporting passages, apply subsequent play and corrections, then honor the latest applicable handoff. Resume only when the player requests it. Consolidation is a separate task.
