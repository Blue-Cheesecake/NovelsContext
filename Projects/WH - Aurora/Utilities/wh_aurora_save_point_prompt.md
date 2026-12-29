# WH – Aurora | Create an incremental save point

Use this file in the story conversation. Supply the **new save number** in either form.

```text
@wh_aurora_save_point_prompt.md 04
```

```text
(Request — Create Save Point 04) Execute @wh_aurora_save_point_prompt.md
```

Use the number in the current request. No template edits or separate predecessor attachment are required when the chain is accessible.

**Pause play immediately.** Write one Markdown increment for run `WH14-70F85184`. Keep play paused. Do not advance a clock, finish a movement, resolve a question, trigger a background event or invent a response during a save.

## Locate the chain

Read the [project index](../INDEX.md) first. Select active increments directly from [Saves/](../Saves/). Match the run and **Incremental save** header when using project files or player-supplied copies. Exclude the [cumulative originals](../Archive/PreIncremental/README.md) from the active chain. Count identical copies once and resolve conflicting versions before proceeding.

1. Parse the requested number N as a positive decimal integer. Use at least two digits for every save number and preserve all digits from 100 onward. Ask for the number only if missing or ambiguous. Output `wh_aurora_save_point_NN.md`.
2. For 01, start with the first story exchange after the Class 1-4 baseline. Snapshot 00 is the classroom reference. There is no numbered story save 00. For any later save, find the direct predecessor N − 1 and **recover every increment from 01 through that predecessor**. Naming only one previous file in the request identifies the boundary and does not waive the earlier dependencies.
3. Search the conversation, project sources and saved files. Match run, branch, filename, event range and actual ending. Prefer the incremental edition for this run over an older cumulative export of the same number. An intact entry in `wh_aurora_save_points_XX_to_YY.md` can supply any covered number. Select only the required entries. A range label, index or summary alone cannot supply an entry.
4. Read the chain in ascending numeric order. Apply each event and state change once, even if an individual file and an active volume overlap. For recovery, verify and restore any missing increment before resuming. Never count inherited sections as additional events. Earlier stops are historical. Only the latest applicable handoff is active. Reuse verified material already loaded in this session.
5. Resolve gaps, conflicting copies, branch differences or an existing destination from available evidence. If still blocked, identify the exact missing interval or conflict and ask only for what is needed. Never invent a bridge, silently change N, regenerate the class, overwrite another save or treat a later save as a replacement for a missing increment.

| Request | Required history | New output |
| --- | --- | --- |
| 01 | Snapshot 00 and opening play | `wh_aurora_save_point_01.md` |
| 04 | 01–03 individually, in complete active volumes, or a combination | `wh_aurora_save_point_04.md` |
| 100 | 01–99, ending at 99 | `wh_aurora_save_point_100.md` |

## Read the interval

Query the [run graph](../Graph/main/README.md) at the last indexed checkpoint at or before the predecessor. Check history, active scene and relevant POVs against Markdown. For 01 the classroom baseline is graph block 0. If graph coverage falls short, recover the remaining history from Markdown.

Match the predecessor’s own §8 to the conversation. Review everything after it through the latest in-story beat, including responses still owed at the old stop, corrections, mode changes, delegations, time skips, cutaways and simultaneous scenes. If a pending input from an older save is answered now, reference it and record the new result once. Exclude administrative requests, planning, examples and rejected drafts.

Use current player instructions and corrections first, then established play, the ordered saves, project profiles and rules, and relevant canon. Corrections affect their stated subject without giving anyone new knowledge. Consult the current project instructions, `base_narration_instructions.md` and [WH – Aurora project index](../INDEX.md). Use the original Korean webtoon and the relevant chapter, character, place and encounter records. Keep screen continuity separate.

| Standing reference | How to use it |
| --- | --- |
| `wh_eunjang_class_1_4_initial_state.md` | Restore the integrated Snapshot 00 once, Git blob `5cfd55fcf52ebd0c2482ee09eecc8d2f5cacdb14`. It includes Aurora once, 23 classmates and 11 staff. Preserve private histories, prior contacts, setup choices and stable IDs. An older reserved-place copy cannot undo enrollment. |
| `wh_aurora_ucc_appearance_and_profile.md` | Use the applicable revision and record later corrections where they first apply. Keep private ability limits separate from witnessed feats. Possible impressions remain conditional. |
| `wh_eunjang_class_1_4_seed_generator.md` §§27–30 | Use the compact update procedure. Keep the accepted roster external. Reference it by run and revision, apply all intervening updates, and preserve decisions and elapsed windows. Never run setup again. |
| `wh_estimated_world_timeline_2022.md` | Use the Seoul calendar, marking estimates. Track consequences of actual departures while allowing unaffected events to proceed. Leave the calendar unchanged. |

## Write only the increment

Write primarily in English. Keep original dialogue and significant wording in their source languages. **Read all earlier saves, write only this interval.** The chain plus project references must support resumption without the original chat. Give the immediate scene in full. Do not embed an earlier save, an archive, previous event lists, an entire profile, the roster, setup tables or unchanged records. Keep the historical references in Appendix B.

Open with `# WH – Aurora | Save Point NN`, the words **Incremental save**, run ID, predecessor, required range, this interval’s event range, paused mode, viewpoint, Seoul time, location, last meaningful beat and whose turn is next. Link the ten sections, especially §§8–10. Use unique anchors prefixed with the save number so separate entries also work in an archive.

### 1. Story overview

Summarize what changed during this interval and its place in the current arc. For 01 only, establish the opening before C001 on March 2, 2022, and distinguish it from Aurora’s first appearance. For later saves, start at the last boundary. Leave earlier summaries in their own files.

### 2. Chronological story progression

Continue the last event number across files, beginning at E01. Give each new event a stable ID. For example, after E74 the first new event is E75. Preserve every new exchange in order, including gestures, humor, omissions, witnesses, reactions, outcomes and ordinary details that may matter later. Distinguish event time, reveal time and when each person learned something. Include independent scenes and any uncertainty in timing. A correction alone does not create an in-world event.

### 3. Aurora A. Fiora — established information

Record changes in attendance, seat, clothing, condition, belongings, money, conduct, abilities, history, disclosures, commitments and active or expired delegations. Leave A. unexpanded unless established. Separate statements, observed results, private profile changes and others’ interpretations. Include only player-supplied or explicitly delegated inner states and decisions.

### 4. NPC status and characterization

Update each affected person by name or stable ID, including NPCs away from Aurora. Preserve changes in voice, circumstances, plans, location, condition, equipment, thoughts and choices. Distinguish schedules from attendance, proposed duties from accepted duties, and offscreen possibilities from established action. Quiet classmates retain their existing records.

### 5. Character knowledge and impressions

For new or revised claims, retain R IDs and cite the relevant events. Record the person, source, timing, access, actual receipt, belief and remaining limits. Track mistakes, messages, rumors, private thoughts and later corrections separately. A possible witness does not establish a listener. Knowledge never spreads automatically.

### 6. Relationships and interpersonal dynamics

Record changes in each supported direction, including NPC-to-NPC developments. Tie trust, tension, debts, promises, names, jokes and expectations to concrete moments. Do not infer a reciprocal feeling.

### 7. Canon continuity and divergences

Record the current chapter boundary and only new or changed D records. Compare baseline timing, cause, witnesses, actual outcome and dependent events. Keep projected events distinct from confirmed play. Do not force a prevented outcome or grant foreknowledge.

### 8. Current scene and exact stopping point

Give the complete immediate situation, including time, positions, movement, condition, surroundings, held objects, sightlines, earshot, approaching people and pending choices. Identify the last completed action, unprocessed input, next actor and active mode.

Copy the latest complete in-story player input and corresponding narrator response **verbatim** into separate labeled fenced text blocks. Preserve languages, spelling, punctuation, formatting, line breaks and directions. If a newer input awaits a response, preserve it separately and mark the narrator’s turn. If the last complete pair is in an earlier save, link to that exact §8 and include only the new pending input here. If there is no complete pair, preserve what exists. Exclude the save command. Never manufacture missing text.

### 9. Unresolved matters and independent developments

Record only new, changed, deferred, resolved or reopened U records, plus immediate pressure at this stop. Keep stable IDs, owners, triggers, deadlines, decision status, elapsed windows, used opportunities and parallel work. Record explicit decisions to do nothing. Omission leaves an earlier matter unchanged. Close it only on evidence. Keep jokes, intentions, agreements and completed acts distinct.

### 10. Instructions for resuming the story

State the baseline and required save range, current mode, viewpoint, tone, expired or active delegations and exact first beat. Restore in order, apply later play and corrections, then resume only on request. Never replay an exchange or decide Aurora’s response. If a narrator reply is owed, resolve only the pending input first.

- The player controls Aurora’s words, thoughts, feelings, motives, actions, disclosures, commitments and use of abilities unless explicitly delegated. Preserve NPC initiative and knowledge limits.
- Narrate actions and observations in Thai. Use English for speech, tags and italicized thoughts. Preserve supplied English dialogue exactly. Translate only Thai portions of speech during play. Keep private thoughts private.
- Maintain the active mode. Interactive yields at the first meaningful choice. Narrative sustains novel prose. Dual begins in Narrative and moves into Interactive at the end when a choice arises. A one-off cutaway returns to the prior mode.

## Preserve the evidence

**Appendix A · Original play.** Preserve available new player and narrator messages verbatim in chronological order, linked to §2. Link the final pair and pending input to §8 instead of duplicating them. Label corrections and directions separately. Identify unavailable text and its coverage honestly. Never convert a summary into a purported transcript.

**Appendix B · Required history.** Give only the run, baseline revision reference, direct predecessor filename, required range, previous endpoint and this increment’s event range. For 01, identify the external baseline and profile versions. For later saves, refer to 01 and any intervening revision updates. Use a compact volume locator if needed. If recording a predecessor digest, hash the exact bytes of the active predecessor in the same edition. Earlier files remain external dependencies. If using a restore record, keep changed fields and the current handoff. Replace the prior handoff in full. A later change to an existing record updates only the affected fields. Keep all other established facts. End with a short reminder of the current pause and links to §§8–10.

## Repository updates

For an authorized repository update, place the finished Markdown in `Projects/WH - Aurora/Saves/`. Keep the existing event-heading style (`**E75 · Event title.**` for the next new event after E74). Update the project index with the new interval and active stop. When the graph update is authorized, follow the [run guide](../Graph/main/README.md) to add `Graph/main/changes/NNNN.jsonl`, update `Graph/main/graph.jsonl`, compare snapshots and replay. Retain run ID `WH14-70F85184`. Run [the verifier](verify_saves.py) before publishing. Include these files together in a requested PR. A normal save request alone leaves GitHub unchanged.

## Verify and deliver

Check coverage from 01 through N, continuous unique event IDs, the last exchange at both boundaries, changed records and open threads, date certainty, item custody, knowledge, relationships and whose response is due. Verify that no earlier interval or baseline was copied. As a check, with 01–03 loaded, 04 starts after E74 and cannot treat a missing 02 as already covered by 03. Confirm all local links work and that the header, §§8–10 and closing reminder agree. If there was no new play, report that fact instead of duplicating the predecessor unless a separate administrative checkpoint was explicitly requested.

Deliver only the newly requested `wh_aurora_save_point_NN.md` with the number resolved. Mention any material gaps briefly and keep play paused. Leave earlier saves and project references unchanged. Consolidation is a separate request and must preserve the individual intervals.
