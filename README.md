# NovelsContext

To resume a story, open the index that matches the ChatGPT project. To check the original work, start with the relevant research collection.

## Projects

Follow the [shared project layout](Projects/AGENTS.md) when adding a project, saving a new interval or moving an existing story to incremental saves.

| ChatGPT project | Path for project instructions |
| --- | --- |
| [DMS - Arie](Projects/DMS%20-%20Arie/INDEX.md) | `Projects/DMS - Arie/INDEX.md` |
| [OP - Arie](Projects/OP%20-%20Arie/INDEX.md) | `Projects/OP - Arie/INDEX.md` |
| [OP - Vatican](Projects/OP%20-%20Vatican/INDEX.md) | `Projects/OP - Vatican/INDEX.md` |
| [WH - Aurora](Projects/WH%20-%20Aurora/INDEX.md) | `Projects/WH - Aurora/INDEX.md` |

Each folder under `Projects/` uses the **exact ChatGPT project name**, including spaces, punctuation and capitalization. Each `INDEX.md` lists the research that applies to that project. Two projects can share sources and have different histories, even when their characters share a name.

To add a research collection, link its index in the project’s research table and say what it governs. Include the edition or time limit when it matters. For example, a project could use one collection for geography and another for a character’s abilities. Keep project-specific exceptions in `continuity.md`.

## Research

| Collection | Start here |
| --- | --- |
| [Demon Slayer](DemonSlayer/INDEX.md) | Scene checkpoints, chapter and episode guides, character knowledge, world rules and daily life |
| [One Piece](OnePiece/INDEX.md) | World chronology and laws, the early Marine setting, ranks and duties |
| [Tower of God](TowerOfGod/INDEX.md) | Main webtoon through Season 3, episode finder, scene checkpoints, Tower laws, factions, character knowledge and a separate TV guide |
| [Weak Hero](WeakHero/INDEX.md) | Webtoon chronology, characters, scene checkpoints, Korean school life and a separate screen guide |

Edit research under each collection’s `Canon/` directory. Record what happened during play in the active project. Canon checkpoints and blank forms are reference material.

## Shared material

- [Base narration instructions](Shared/base_narration_instructions.md) cover language, player control, modes and the graph queries to run before every story reply.
- Paste the full text of the [compact version](Shared/base_narration_instructions_compact.md) into a ChatGPT project’s custom instructions. Keep the project’s exact name so the narrator can find its index.
- [White hanfu dress](Shared/Images/outfit_white_hanfu_dress.jpg) is a shared visual reference. A project can link it from its profile.

## Story tools

The [novel knowledge graph](Utilities/KnowledgeGraph/README.md) indexes evidence from Markdown by project, run and save. A [crossover](Utilities/KnowledgeGraph/README.md#share-canon-across-stories) can query several shared canon graphs and keep its own divergences and character knowledge. The [JSONL specification](Utilities/KnowledgeGraph/SPEC.md) and Python example cover the first import and each later save.

## Canon exports

Keep each set of three Markdown files together for the links between volumes. These are snapshots of the research. Changes under `Canon/` do not update the exports automatically.

| Collection | Volume 1 | Volume 2 | Volume 3 |
| --- | --- | --- | --- |
| Demon Slayer | [World, laws and sources](Exports/DemonSlayer/DS_01_World_Laws_and_Sources.md) | [Timeline, adaptations and checkpoints](Exports/DemonSlayer/DS_02_Timeline_Adaptations_and_Checkpoints.md) | [Characters and relationships](Exports/DemonSlayer/DS_03_Characters_and_Relationships.md) |
| One Piece | [World laws and timeline](Exports/OnePiece/OP_01_World_Laws_and_Timeline.md) | [Marines and World Government](Exports/OnePiece/OP_02_Marines_and_World_Government.md) | [Marine ranks and duties](Exports/OnePiece/OP_03_Marine_Ranks_and_Duties.md) |
| Tower of God | [World, laws and sources](Exports/TowerOfGod/TOG_01_World_Laws_and_Sources.md) | [Timeline, story and checkpoints](Exports/TowerOfGod/TOG_02_Timeline_Story_and_Checkpoints.md) | [Characters and relationships](Exports/TowerOfGod/TOG_03_Characters_and_Relationships.md) |
