# DMS – Arie | Incremental save point prompt

Use this prompt to create **one** save point from SP31 onward. Run it only when the player requests a save. Keep the story paused throughout. Never advance time, resolve a pending choice or supply a response for Arie.

**A normal save includes a GitHub pull request.** Save the incremental Markdown first, extend the DMS - Arie story graph and open one PR containing both. Return links to the file and the PR. The destination [Blue-Cheesecake/NovelsContext](https://github.com/Blue-Cheesecake/NovelsContext) is **public**. Executing this prompt for a save authorizes publication of the requested story record and its graph files there. Keep unrelated chat, private account information, credentials and working files out of the commit and PR.

Reviewing or editing this prompt, looking up continuity and continuing play are read-only operations for GitHub. An explicit **Markdown only** request skips graph writes and publication. Never merge a PR or push directly to `main` under this prompt.

## How to run

After the grouped history is merged and new play has occurred, send this request in the story conversation.

```text
(Request — Create Save Point 31)
Execute Projects/DMS - Arie/Utilities/dms_arie_incremental_save_point_prompt.md from Blue-Cheesecake/NovelsContext on main. Use Save Point 30 inside Projects/DMS - Arie/Saves/dms_arie_save_points_21_to_30.md as the previous checkpoint.
```

For later saves, name the requested number and the preceding standalone file. If separately consolidated, name the volume and the checkpoint inside it. Examples in this prompt establish no story events and never override the current request.

## 1. Identify the interval

- **Project** — `DMS - Arie` (exact GitHub folder name). Arie Arisaka is the sole user-controlled character.
- **Target** — Use the requested number N, with a minimum of 31. The predecessor is N−1. When only the predecessor is supplied, derive N by adding one.
- **Output** — `dms_arie_save_point_{N}.md`, with at least two digits. Preserve all existing saves and archives.
- **History** — Follow the [project index](../INDEX.md#reading-order). Apply SP01–10, SP11–20 and SP21–30 in order, then every standalone increment through N−1. Each checkpoint depends on the preceding chain.

For SP31, locate [SP30](../Saves/dms_arie_save_points_21_to_30.md#sp30) within `dms_arie_save_points_21_to_30.md`. Its [handoff](../Saves/dms_arie_save_points_21_to_30.md#sp30-stop) and [§2.587](../Saves/dms_arie_save_points_21_to_30.md#e587) end at 07:10 on Egghead Day 75. Muichiro has asked about packing and offered help. Arie has the next turn in Interactive Mode. He has the two gifts, with delivery pending. The larger parcel for Arie is separate. Do not repeat the exchange or decide his response. The next new exchange would be §2.588.

For every later save, continue the verified numbering from its predecessor. Review the entire interval through the latest actual contribution before the save request, including play across sessions, parallel scenes, corrections and explicit directions. Identify the boundary by the exchange itself, even if it is quoted again later. A save request, discussion about saving or draft prompt adds no story time.

### Check the predecessor before writing

Start on `main` in the repository above. Check the target number against existing files, branches and PRs. If this is a retry, follow the retry instructions in §7 before drafting another save. If the exact predecessor exists only in one verified open save PR in this repository, use its branch as the base for a dependent PR. Check that its changes belong to this run and match the supplied predecessor. Leave the earlier PR untouched. Resolve the selected base to one commit for all reads, including shared sources.

1. Read `Shared/base_narration_instructions.md`, `Projects/DMS - Arie/INDEX.md`, applicable local rules, the profile, the preceding save and its final exchange. Read `Graph/main/README.md` within the project and `README.md`, `PROMPTS.md` and `SPEC.md` under `Utilities/KnowledgeGraph/`.
2. Confirm project `DMS - Arie`, run `main` and the last indexed save at or before N−1. Query that checkpoint in separate views using the project’s graph instructions. Check `--layer narrator --entity scene`, `--layer story` and `--layer effective` for affected entities, and `--pov` for each relevant observer. Read the cited passages and apply any subsequent saves and play in order. Missing POV rows leave knowledge undetermined.
3. If the graph is behind or unavailable, use the project’s approved fallback sources and flag the gap. A verified Markdown save can still be delivered. Before appending a new block, verify an unbroken graph through N−1. Never invent an intervening save.

## 2. Enforce strict increments

**Read earlier material to understand the story. Write only what this interval adds, changes, resolves or corrects.** A new save depends on earlier files. Omission preserves the previous state. It never cancels a fact, relationship, injury, promise or unanswered question.

- Start from a blank document. Never paste a predecessor, inherited appendix, old transcript, recap of earlier arcs, unchanged character profile, full cast list, complete inventory, full list of outstanding matters or resumption manual. This applies equally to hidden or collapsed blocks.
- Refer to an earlier fact by checkpoint and section when useful. If the current change needs context, give only the short phrase required to identify it. An unchanged detail may appear in the handoff only when essential to the next turn.
- Preserve each new exchange once in full. Keep the original Thai and English, wording, punctuation, actions, dialogue tags, thoughts and formatting. Use fenced blocks long enough to contain the source safely. Keep player input and narration separate. Never translate or silently repair the source.
- Distinguish a new disclosure about the past from an event happening now. Record who heard it, how they learned it and any remaining uncertainty. Separate facts, claims, suspicions, private thoughts, reader knowledge and plans. A request, acceptance, physical transfer and completed delivery are separate developments. Record each only when established.
- For a correction, identify the affected checkpoint or exchange, the corrected fact and its scope. Distinguish a retroactive correction from a later change in circumstances. Preserve unaffected history. Keep player directions separate from in-world knowledge.
- Follow the active project rules for authority, player control, language and narration. Earlier save formats and archive instructions never authorize cumulative copying into this file.

## 3. Write the Markdown file

Use the following structure. Replace every placeholder. Write concise reference notes in English. Preserve source text in its original language. Omit unused change categories.

```markdown
# DMS – Arie | Save Point {N}

**Incremental save · Requires SP01 through SP{N−1}**
**Previous** — {predecessor filename or volume and checkpoint anchor}
**Coverage** — {first through last new exchange IDs and count, or correction only}
**Last covered exchange** — {ID}

## 1. Exact stopping point

{Active mode, viewpoint, time, place and immediate positions needed to resume.}
{Who acts next, what is pending and where the last exact line or action appears.}

## 2. New exchanges

### §2.{number} · {brief identifying title}

{Original player input and original narrator response, labeled separately.}

## 3. Continuity changes

{Changed fact or thread, consequence, affected people and source exchange ID.}
```

Repeat the §2 entry in order for each new exchange, including the final one. Link the handoff to that entry. Never quote the final exchange twice. Record a pending player input as supplied if no response exists. On the next save, reference that input and preserve only the new response before proceeding.

Use §3 as a short index of consequential changes. Include new actions or abilities, injuries, possessions and custody, relationships, individual knowledge and its source, changes elsewhere, canon divergences, new or altered promises, open questions, deadlines and resolutions as applicable. For a change to an old thread, cite its origin when known. Avoid retelling the exchange. Preserve meaningful intermediate changes even when the ending resembles the starting state.

If only a correction or lasting player direction occurred, record it in §3, retain the last story ID and point to the existing handoff unless it changed. If there is no new play, correction or lasting direction, report that nothing new needs saving and leave the number unused.

## 4. Check and save the Markdown

Before saving, verify that the predecessor matches the requested interval, each new contribution appears exactly once, numbering is continuous, and the handoff matches the final moment. Check every historical passage. Replace any copied history with a reference. Check that all material changes have evidence and that no proposed event has silently become fact.

If the boundary or any part of the new interval is unavailable, look for the missing source in the project and its archives. If it remains missing, identify the exact gap and ask for that material before issuing a complete save. Never reconstruct missing dialogue from memory. If the target already exists, check for an identical save or a numbering conflict before writing.

Save the verified Markdown and keep its downloadable link. Keep graph records, validation output and PR metadata outside the Markdown. For a Markdown-only request, return the link, predecessor, range, exchange count and active mode, then stop. Otherwise, continue directly to graph generation and publication.

## 5. Extend the story graph

Use the repository’s “After each save” procedure. Use a local checkout at the selected commit. If a checkout is unavailable, use the GitHub connector to assemble a working copy at that commit. Preserve repository paths for the Python utility and its modules, the story graph, the two inherited graphs and all cited Markdown. Use the connector for branch, commit and PR operations when needed. Paths below are relative to `Projects/DMS - Arie/`.

| File | Action for SP31 and later |
| --- | --- |
| `Saves/dms_arie_save_point_{N}.md` | Add the exact file from §4. |
| `Graph/main/changes/{NNNN}.jsonl` | Write one reviewed change file. Pad the save number to four digits, e.g. `0031.jsonl`. |
| `Graph/main/graph.jsonl` | Compile the new block with `kg.py`. Preserve all earlier blocks. |
| `Graph/main/README.md` | Refresh coverage, latest save link, handoff, cutoff ranges, event index and next-save example where affected. |

Begin the UTF-8 JSONL with one v1 `save` header for the exact project, run, integer N and full repository-relative Markdown path. Cite one-based inclusive physical Markdown lines on **every** row, including the header and closures. Check those passages after the last edit. Let the compiler supply hashes.

- Follow the preceding reviewed change file. Reference existing entities by their established IDs. Assign fresh IDs to new nodes and edges. For each new numbered exchange, add its event, a story `follows` link to the previous event and a narrator `section_title`. The first new event after §2.587 would be `e588` and would follow `e587`. A correction alone adds no exchange. A response completing an indexed input keeps that event ID.
- Index supported changes to played events, obligations, ownership, relationships, off-screen developments and divergences. Use `end` on superseded active local edges before replacements. Update each affected POV independently with holder, stance and basis. Keep private thoughts separate. A request, acceptance, transfer and delivery each need evidence.
- Update the narrator’s `scene` to match §1 of the new save, including time, setting, mode, viewpoint, last event, next actor and pending exchange. Close stale handoffs and carry unchanged claims forward. A correction with no changed claims may use a header alone.
- Preserve the active `ds` and `op` pins by omitting unchanged `inherits` entries. At SP30 the cutoffs were 14 and 8 respectively. Advance only at an approved boundary reached in play. Use qualified IDs and local story overrides. Leave both shared canon graphs and all older saves unchanged.

## 6. Validate before publishing

From the repository root, set `N` to the requested decimal save number. Use Python 3.10 or later. Capture the predecessor’s query results before updating.

```sh
set -eu
kg=Utilities/KnowledgeGraph/kg.py
dir='Projects/DMS - Arie/Graph/main'
graph="$dir/graph.jsonl"
change=$(printf '%s/changes/%04d.jsonl' "$dir" "$N")
query_story() {
  python3 -B "$kg" query "$graph" --project 'DMS - Arie' --run main "$@"
}
query_story --at "$((N-1))" --layer narrator --entity scene
python3 -B "$kg" update "$graph" "$change" --dry-run
python3 -B "$kg" update "$graph" "$change"
python3 -B "$kg" check "$graph"
query_story --at "$((N-1))" --layer narrator --entity scene
query_story --at "$N" --layer narrator --entity scene
python3 -B "$kg" update "$graph" "$change" --dry-run
```

Require verified evidence, latest save N, unchanged earlier history and **zero new rows on replay**. Compare the story, effective and affected POV views at N−1 and N with the sources. Check the handoff, closed states and any changed canon cutoff. Correct errors in the reviewed input and recompile from the clean predecessor. Never edit the generated graph by hand.

## 7. Open and verify one pull request

1. Recheck the base and target. If the base moved, reconcile against the new commit and repeat validation. Review the diff for only the files in §5. Confirm the Markdown matches the delivered file byte for byte.
2. Create a dedicated branch from the verified base commit, such as `save/dms-arie-sp31` for SP31. Commit the verified files together, push the branch and **open a GitHub PR** titled `DMS - Arie | Save Point {N} and story graph`. Target `main` unless the predecessor requires the dependent PR described in §1. Give the previous and new checkpoint, exchange range, validation results and any dependency in the PR body.
3. Verify the open PR’s URL, base, head commit and changed files on GitHub. Compare the committed files with the validated copies. Leave the PR open for review.

**Retries and conflicts** — For a retry of the same checkpoint, reuse the verified Markdown, branch and matching PR. If already merged and complete, return the existing links. If publication was interrupted, finish only the missing steps, even without additional play. Never overwrite conflicting content, force-push, silently renumber or open a duplicate PR. If nothing new needs saving and there is no interrupted save, make no changes.

**Delivery** — Return the Markdown link, predecessor, covered range, exchange count, active mode, graph coverage, validation result and verified PR link. If the PR depends on an earlier one, identify the merge order. If a step fails, preserve the verified save, report exactly what succeeded and what remains blocked, and keep unvalidated changes off GitHub. Stay paused.

## 8. How future sessions use these files

For continuity through SP{N}, use the [three active volumes](../INDEX.md#reading-order) followed by each standalone increment from SP31 through SP{N}. Apply each checkpoint once, then any subsequent play and explicit corrections. For focused retrieval, use the [graph guide](../Graph/main/README.md) and read the cited passages in their original intervals. Only the latest applicable handoff governs play.

Never combine the active chain with its pre-migration backups. Use the [recovery notes](../Archive/PreIncremental/README.md) only to investigate source discrepancies. If later increments have been consolidated, use the verified volume once in place of those individual files. Check for gaps or conflicting versions. Never treat a missing increment as an empty interval. Consolidation is a separate request and never runs during an ordinary save.
