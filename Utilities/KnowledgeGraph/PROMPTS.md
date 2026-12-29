# Reusable knowledge graph prompts

Set the values once, then use the relevant request. These prompts supplement the project's existing save procedure. [Specification](SPEC.md) · [Python commands](README.md)

```text
repository = Blue-Cheesecake/NovelsContext
ref = main
project = <exact folder name under Projects>
run = <persistent run ID>
graph = Projects/<project>/Graph/<run>/graph.jsonl
save = <integer checkpoint>
sources = <repository paths and applicable ranges>
```

## Initial import

> Pause play. Read the active project index, local rules, shared narration instructions and the JSONL v1 specification. Resolve the selected Git ref once. Inventory the supplied Markdown at that revision. Identify the active run, baseline, canon editions and cutoffs, latest applicable save and any missing or overlapping coverage.
>
> Choose one original source per logical checkpoint. For an archive, locate the original save boundaries. Exclude summaries that duplicate originals, copied older saves and blank templates. State whether this is a complete import or a seed at a later checkpoint. Report gaps without filling them.
>
> Read in order. Reuse existing IDs and distinguish namesakes. For each save prepare a separate UTF-8 JSONL change file. Cite exact inclusive Markdown lines on every row. Track active states, events, relationships, independent NPC developments, knowledge transfer, departures from canon, open obligations and the precise stopping point. Keep guesses and future plans out of established outcomes. Record only supported UCC actions and thoughts. Leave uncertain mappings outside the JSONL for review.
>
> Build with the Python utility, validate all citations, and compare sample answers with their passages. Report coverage, conflicting sources and unresolved interpretations. Keep play paused and preserve the original Markdown.

## After each save

> Finish the normal Markdown save first. Keep the story paused. Read the previous graph and new save, including player corrections and any play since the previous checkpoint. Check the project and run. Identify the genuinely new exchanges and any references to older material.
>
> Prepare one change file beginning with the new save header. Reuse node IDs. Add supported changes only. End superseded states before adding replacements. Track exactly who learned, suspected, forgot or misunderstood what, and by what means. Preserve uninformed characters' earlier perspectives. Include off-screen developments and outstanding promises. Close the previous handoff as needed and record the new time, mode, viewpoint, last action, next actor and unanswered exchange. Do not answer for the player.
>
> Run update with --dry-run, apply it, then run check. Compare the previous and current snapshots, including affected POVs. Replay the same change and confirm zero new rows. Review every cited passage and report unresolved conflicts. Keep the Markdown, reviewed changes and generated graph together. Publish or open a PR only within the authorized scope.

## Look up a scene

> Keep play paused. At the specified repository revision, read the active project's index and identify the latest applicable save. Load the complete graph for the exact project and run. If it is missing, stale, truncated or behind play, consult the authoritative Markdown and current conversation and state the coverage limit.
>
> Answer this question at the requested checkpoint and viewpoint — <question>. With Python use query. With the GitHub connector alone, read save blocks in order through that checkpoint, register nodes, add edges and remove each end target. Stop before the next block. Select only the requested layer and holder. Resolve aliases cautiously. A match on an old row may already have ended.
>
> Check the cited lines at the same commit. Identify the source path, lines and save for each answer. Keep witnessed knowledge, hearsay, suspicions, private thoughts and explicit ignorance distinct. For a character-limited answer, withhold other layers and any secret the character has not learned. For a resume request, also read the exact last exchange and everything played since. Preserve pending UCC choices.
