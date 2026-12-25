# Eunjang High School · Year 1, Class 4

**WH – Aurora** · *Weak Hero*, original webtoon · English narrator reference · Version 1.0

> **Uninitialized.** Reading, editing, testing or attaching this guide creates no students, chooses no seed and advances no time. Use only player-established facts about Aurora and enrollment. All examples are hypothetical and outside the story.

**Use at the table** · [Settings](#settings) · [First use](#first-use) · [A school day](#school-day) · [Choose a development](#events) · [Protect continuity](#continuity) · [Save templates](#records) · [Resume or run](#runtime) · [Checks](#checks) · [Sources](#sources)

**Quick start for a future session**

- To prepare privately without beginning a scene, say “Initialize Class 1-4 once with AUTO and keep the story paused. Show only the student count and whether the checks passed.”
- To use a previous class, load its save first. The save supplies the people and their history. This file supplies the rules.
- To inspect or edit the configuration, leave the roster untouched. The optional Python code selects among weighted choices. The narrator builds the people and resolves the story.

## 01. Purpose and scope

Build a classroom that still has a reason to exist on a day when neither Aurora nor Gray walks through its door. Someone wants the window open. Somebody has to get home before a younger sibling. Two boys who walked to middle school together may have very different ideas about eating lunch together this year.

The default is an unremarkable first-year class at Eunjang in Yeongdeungpo, Seoul. Expect ordinary students, friends without much social standing, solitary students, show-offs and possibly a few boys testing how much they can get away with. A class can go a whole term without producing a recognized fighter or a single undisputed leader. Being called a “loser” records a speaker's judgment and the audience it reached. Give the student a life beyond that judgment.

This guide does three jobs.

1. **Initialize once.** When authorized, make a complete, internally consistent population and its circumstances at the chosen opening instant.
2. **Run the school year.** Advance everyday obligations, personal projects, conflicts and outside lives in time with the project calendar. Give each person reasons to act, wait or lose interest.
3. **Carry the world forward.** Store the actual people, events and unanswered choices in the playthrough's save. Keep this guide reusable. No future outcome is scheduled by a random choice.

**How to navigate.** Sections 02–06 govern setup. Sections 07–13 build people. Sections 14–19 connect them through places and routines. Sections 20–26 govern change. Sections 27–30 preserve and test the result. Use `C047` for a webtoon chapter, `P006` for a project canon identity and `14-S…` for a generated student. These codes stay out of narration.

<a id="settings"></a>

## 02. Configuration and generation settings

Copy the resolved settings into the first save. Values below are defaults for a **new** continuity. Fields marked `AUTO` resolve once. A reader opening this document is still in preparation.

```yaml
project: "WH - Aurora"
generator_version: "1.0"
generation:
  seed: AUTO
  initialization: ON_FIRST_USE
  preserve_generated_context: true
  allow_regeneration: false
  selection_method: AUTO
setting:
  school: Eunjang High School
  grade: 1
  classroom: 4
  country: South Korea
  city: Seoul
  timezone: Asia/Seoul
  year: 2022
  opening_date: "2022-03-02"
  student_count: AUTO
  classroom_composition: CANON_COMPATIBLE
characters:
  diversity: HIGH
  ordinary_student_frequency: HIGH
  academically_exceptional_frequency: LOW
  delinquent_frequency: MODERATE
  serious_bully_frequency: LOW
  exceptional_fighter_frequency: VERY_LOW
  influential_family_frequency: VERY_LOW
  hidden_background_frequency: LOW
story:
  realism: HIGH
  randomness: MODERATE
  everyday_life_frequency: HIGH
  interpersonal_conflict_frequency: MODERATE
  serious_conflict_frequency: LOW
  violence_frequency: LOW
  romance_frequency: NATURAL
  independent_npc_progression: true
  offscreen_progression: true
  open_thread_limit: 4
  optional_opportunities_per_week: 3
canon:
  preserve_original_timeline: true
  default_interference: MINIMAL
  allow_causal_divergence: true
  forced_canon_interactions: false
ucc:
  name: Aurora
  player_controlled: true
  enrollment: UNRESOLVED
  automatic_relationships: false
  automatic_decisions: false
  protagonist_privilege: false
```

### What to change

| Setting | Effect |
|---|---|
| `project`, `generator_version` | Identify the continuity and the table edition. A revised guide never rewrites an earlier result. |
| `seed`, `selection_method` | `AUTO` or a quoted seed string. Method `AUTO` uses the executable procedure in section 05 when available, otherwise `CURATED`. Explicit `SEEDED` requires that procedure. |
| `initialization` | `ON_FIRST_USE` permits an explicit start of fresh play involving 1-4 or a direct initialization request. `MANUAL` requires the latter. No guide, preview or save request counts. |
| `preserve_generated_context`, `allow_regeneration` | Keep the accepted history. An explicitly requested alternate run may use new settings and a new run ID. Even permissive settings never erase the active run. |
| `school`, `grade`, `classroom` | Identify this homeroom. Changing these requires reviewing canon occupants, ages, teachers and school context first. |
| `country`, `city`, `timezone` | Select cultural and travel assumptions and the local clock used for all events. |
| `year`, `opening_date` | School year and proposed first date. A later opening needs the intervening history check in section 06. The current save fixes the actual date. |
| `student_count`, `classroom_composition` | Total students including established occupants. Use an integer or the size table. `CANON_COMPATIBLE` uses section 06. A project-specific composition can replace the inference. |
| `diversity` | At HIGH, compare all students for repetitive motives, voices and routines. MODERATE checks close peers. LOW allows similar outlooks. All levels preserve individual identities. |
| `ordinary_student_frequency`, `delinquent_frequency` | Weight the everyday conduct options and the status-seeking options respectively in section 07. |
| `academically_exceptional_frequency`, `exceptional_fighter_frequency` | Adjust the separate class-wide opportunities for unusual academic or physical history in section 06. |
| `serious_bully_frequency`, `influential_family_frequency`, `hidden_background_frequency` | Adjust the other class-wide opportunities in section 06. Private worries remain normal at any setting. |
| `realism` | HIGH checks time, money, fatigue, access and witnesses explicitly. MODERATE permits coarser estimates. LOW compresses routine detail. Established facts and travel limits still hold. |
| `randomness` | LOW favors the best-supported option and uses draws for ties. MODERATE weights viable alternatives. HIGH gives fringe but credible alternatives more room. See section 05. |
| `everyday_life_frequency`, `interpersonal_conflict_frequency` | Reweight the corresponding optional event families in section 20. Existing obligations continue even if their category is turned down. |
| `serious_conflict_frequency`, `violence_frequency` | Adjust two separate escalation decisions in section 17. The second only applies when physical confrontation is already plausible. |
| `romance_frequency` | `NATURAL` permits age-appropriate interest when earned. OFF removes new romantic prompts. Higher settings increase opportunities for contact only. |
| `independent_npc_progression`, `offscreen_progression` | The first enables initiative without Aurora. The second resolves eligible actions outside the viewpoint. If disabled, defer optional invention in that category. Track scheduled facts and established deadlines regardless. |
| `open_thread_limit`, `optional_opportunities_per_week` | Maximum optional stories in active focus and maximum new prompts considered in a Monday–Sunday week. Zero disables new prompts. Never suppress consequences to meet a cap. |
| `preserve_original_timeline`, `default_interference` | Keep unaffected events on the project schedule. MINIMAL requires an actual route into a canon scene. A different baseline requires player direction. |
| `allow_causal_divergence`, `forced_canon_interactions` | Follow supported changes. No coincidental meeting quota. These are project constraints. Changing them requires explicit direction for an alternate continuity. |
| `name`, `player_controlled`, `enrollment` | Identify the UCC. Use `ENROLLED`, `ELSEWHERE` or `UNRESOLVED` only as supported by player or save. |
| `automatic_relationships`, `automatic_decisions`, `protagonist_privilege` | Leave false. The player controls voluntary responses. Any explicit delegation applies only to its stated scope. No setting supplies a missing UCC choice. |

**Frequency scale.** Each printed weight already reflects its default. Convert OFF, VERY_LOW, LOW, MODERATE, HIGH, VERY_HIGH to 0, 1, 2, 4, 8, 16. NATURAL has value 4. Multiply a controlled weight by the chosen value divided by its default value. Keep other alternatives unchanged. For a table with frequency controls, multiply **every** adjusted weight, including any unchanged alternatives, by 16 before selecting. Keep that integer scale fixed for reproducibility. For tables without a control use the printed integers directly. Quote named settings such as `"OFF"` in YAML so readers do not mistake them for booleans. Apply a single frequency control per option. A zero-weight option stays out. If no option survives, defer or keep routine. Never interpret these weights as survey findings.

*Noncanonical arithmetic example.* A LOW baseline of 4 against 96 becomes 8 against 96 at MODERATE. The probability is 8/104, not 8/100. The setting changes the odds of an eligible option. It cannot make an impossible option eligible.

## 03. Canon and project integration

Read the project's Base Narration Instructions and `AGENTS.md`, the active save plus every exchange since it, Aurora's established profile if available, and the relevant entries of [the estimated 2022 calendar](wh_estimated_world_timeline_2022.md). The local calendar is authoritative for the project's default dates. Keep its original text intact.

| Evidence label | How to use it |
|---|---|
| **Established** | Player declarations, corrections and events that have happened in this continuity. Record the source exchange or save. |
| **Webtoon** | Original comic events and character behavior at the current chapter. Consult the [research index](https://github.com/Blue-Cheesecake/NovelsContext/blob/main/WeakHero/INDEX.md). Note when a detail comes from a secondary reconstruction. |
| **Calendar estimate** | Working placement for the comic's events. Preserve actual order, simultaneity and stated elapsed time if a chosen date conflicts. |
| **Inference** | Korean context or an interpretation of a gap. State its basis and what would disprove it. |
| **Generated** | An invented local fact accepted into this run. Preserve it within the run. It supplies no evidence about the published work. |
| **Belief** | What one person thinks, with source, time and confidence. A false belief can motivate real action. |

Do not import screen adaptation biographies, school years, room numbers or incidents. The [project roster](https://github.com/Blue-Cheesecake/NovelsContext/blob/main/WeakHero/Canon/characters/roster.md) leaves room for invention in 1-4. That gap does not certify that every unplaced minor character belongs here.

| Homeroom | Keep these placements and distinctions |
|---|---|
| 1-1 | Teddy Jin, Phillip Kim, Chad Jang, Harold Kang. Rowan Im belongs here after his transfer. C047 introduces his return to Eugene's life. |
| 1-3 | Yang Hyeon-seok and the nickname Frankenstein. Their identification as one person is uncertain. |
| 1-5 | Gray Yeon, Eugene Gale, Colton Choi, Evan Yoo, Manshik Yi, Gong Min-su and the student who records Teddy's defeat. |
| 1-6 | Bruce Lee and Leon Kim. Check C062 before assigning any schoolwide exam rank. |
| 1-8 | Ben Park, Alex Go and their bespectacled friend. A visitor playing a game here need not be enrolled here. |
| 1-9 | Kim Baek-su, a different Lee Song-min and the trio with occupational nicknames. |
| 1-10 | Gerard Jin and the class officers who approach him about the festival. |

The three students called 이송민 in 1-5, 1-6 and 1-9 have distinct identities. Unknown classroom, school association, friendship and actual enrollment are separate claims. A student can pass 1-4's door without being in the register. Check which students are present or away on this date.

## 04. Generation principles

1. **Work outward from constraints.** Establish home, time, access and earlier experience before selecting a habit or level of competence. A free school club and a paid lesson impose different demands.
2. **Give each student an ordinary stake.** What would make the next hour go well? What is worth giving up a Saturday for? Whose opinion matters in one setting but hardly at all in another?
3. **Allow unequal visibility.** A familiar face may have one line this month. A student who rarely speaks in class may organize a weekend activity. Give both a private routine.
4. **Give resemblance a cause.** Several boys can arrive from the same school or copy the same joke. Distinguish who started it, who joined for acceptance and who wants it to stop.
5. **Keep social standing local.** A class laughs at one student's impressions, asks another for notes and calls a third when the projector fails. None automatically leads the class.
6. **Keep chance subordinate to cause.** Settle certain outcomes directly. Weigh alternatives only where more than one is credible. Save the result before building consequences.
7. **Leave the future open.** Prepare pressures, resources and opportunities. No designated victim, love interest, betrayer, rescuer or final opponent.
8. **Use the smallest necessary invention.** If a teacher hands out a notice, the notice may be the entire event. A missing pencil may remain missing.

## 05. Randomization and seed mechanics

### One decision, one stable key

Use a separate draw for each unresolved choice. Build a key from the run's stable facts, for example `init/14-S###/interest/primary` or `week/YYYY-Www/slot/2/family`. For a thread use its ID, the triggering event ID and decision name. Never use a reply number, an app restart or the order in which people are introduced.

1. If already decided, return the recorded answer. If the facts have genuinely changed, open a new decision linked to the old one.
2. Enumerate options in printed order. For an unlisted pool, sort by stable ID or write down the order first. Exclude impossible and player-controlled outcomes. Record exclusions that matter.
3. Apply frequency adjustments. For contextual decisions only, give each remaining option a support value of 1 (possible), 2 (ordinary fit) or 4 (strong prior evidence). At MODERATE multiply by this value. At LOW keep only the highest support, at HIGH keep the adjusted base weights. Do not update the initial demographic tables for narrative excitement.
4. Pick once. A sole viable result needs no draw. If a dependency later proves invalid, invalidate only the affected choice, log the reason and use a distinct repair key. A dull result is valid.
5. Record the selected value, option order or versioned table ID, and any exceptional weighting. Persist the final prose facts independently of the draw.

### Optional executable reference

Use standard Python 3 when available. This block defines helpers only. Running it alone generates nothing. Pass integer weights, including a weight of one for each member of an unweighted list. For an inclusive integer interval use the ordered list of possible values. For selection without replacement, remove each selection and add the next draw index to the key.

```python
import json
import random
import secrets
import unicodedata

LEVEL = {"OFF": 0, "VERY_LOW": 1, "LOW": 2, "MODERATE": 4,
         "NATURAL": 4, "HIGH": 8, "VERY_HIGH": 16}

def scaled(weight, current=None, default=None):
    """Use for every row of a table that has a frequency control."""
    if current is None and default is None:
        return 16 * weight
    if current not in LEVEL or not LEVEL.get(default):
        raise ValueError("Use a known level and a nonzero baseline")
    return (16 * weight * LEVEL[current]) // LEVEL[default]

def resolve_seed(requested):
    if requested == "AUTO":
        return secrets.token_hex(12)
    if not isinstance(requested, str) or not requested.strip():
        raise ValueError("Use AUTO or a nonempty string")
    return unicodedata.normalize("NFC", requested)

def choose(seed, key, options):
    """Return the option ID and the one-based ticket. Never modifies a save."""
    if not seed or seed == "AUTO" or not key:
        raise ValueError("Resolve the seed once and supply a stable key")
    rows = list(options)
    if len({name for name, _ in rows}) != len(rows):
        raise ValueError("Option IDs must be unique")
    if any(type(w) is not int or w < 0 for _, w in rows):
        raise ValueError("Weights must be nonnegative integers")
    total = sum(w for _, w in rows)
    if total == 0:
        return None, None
    parts = [unicodedata.normalize("NFC", x) for x in ("WH14-v1", seed, key)]
    label = json.dumps(parts, ensure_ascii=False, separators=(",", ":"))
    rng = random.Random()
    rng.seed(label, version=2)
    ticket = rng.randrange(total) + 1
    bound = 0
    for name, weight in rows:
        bound += weight
        if ticket <= bound:
            return name, ticket
```

**Key conventions.** Use `init/class/SIZE` for the count, `init/class/EX-A` through the other named EX tables for considerations, `init/{person_id}/{table}` for one-time personal tables and `init/{person_id}/{field}/{index}` for repeated choices. Start the index at 1. Use `week/{ISO_week}/slot/{index}/EVENT` for each scheduled opportunity and `event/{event_id}/{decision}/{index}` for its follow-ups. Keep one spelling, preserve case and store the exact strings. Never include the resolved answer in its own key.

**Noncanonical calculation.** For an option printed as 4 at LOW with an unchanged alternative of 96, a MODERATE setting gives `scaled(4, "MODERATE", "LOW")` = 128 and `scaled(96)` = 1536. Tickets 1–128 select the first option, and 129–1664 select the second. Apply contextual factors before drawing if the choice also depends on personal circumstances.

Resolve AUTO once at authorized setup. Save the returned text, method, Python implementation/version, guide version and settings. Use the same implementation, resolved seed, key, ordered weights and eligibility to reproduce a ticket. An unrelated extra draw cannot shift another key. The helper reproduces **choices among identical options**. It cannot reproduce unwritten names, prose or an unrecorded judgment.

**Without execution.** In CURATED mode choose the best-supported ordinary result, varying equally plausible choices across the roster. Record `CURATED`, the rationale and the chosen facts. If AUTO has no generated seed, use the run ID as a reference label only. Never invent die rolls, numeric tickets or a promise of deterministic replay. If the player requires exact seeded execution and it is unavailable, keep that part pending. Never replace a saved roster with a new draw.

<a id="first-use"></a>

## 06. Classroom population generation

### Before the first draw

Check for an accepted run, partial initialization, an older roster in a save, or play involving 1-4. Restore what exists. If an expected record is missing, recover from the project or ask for that record. Never quietly start over. A later start uses the player's actual date, known history, prior elections and relationships. Reconstruct only essential missing background consistent with play, without simulating Aurora's past.

**Population assumptions.** South Korea's 2022 national high-school mean was 22.6 pupils per class [S1]. Center AUTO on 23. The range and weights below are creative choices. Default generated classmates to boys, consistent with the depicted cohorts [S3]. This is an inference about the setting, not an authenticated admission rule. It supplies no fact about Aurora. Follow explicit project evidence if it differs.

| Table SIZE · draw once | 20 | 21 | 22 | 23 | 24 | 25 | 26 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Weight | 4 | 10 | 20 | 32 | 20 | 10 | 4 |

Let N be the chosen total, K the number of already established enrolled students (including Aurora only when confirmed), and R one provisional opening if Aurora's placement is unresolved, otherwise zero. Create **N − K − R** new students. The provisional opening is a planning allowance. Nobody is announced, assigned a desk or marked absent for it. If enrollment is later confirmed, consume it once. If placement elsewhere is confirmed, fill it with an NPC only where consistent with already established head counts. If the class was already complete, handle later entry as a real change in enrollment. Never delete or rename a student to make room. If K + R exceeds N, first raise N to K + R and record the reason. When K already fills a complete established roster, use R = 0 and leave any later entry to an actual enrollment change.

### Build order

1. Freeze the date, confirmed occupants, unresolved openings, faculty already shown and any room facts. Assign permanent IDs independent of seat or rank.
2. Allocate a few plausible feeder schools, travel corridors and family schedules. Create every student with sections 07–13, including quiet students. Record ordinary wants and one practical skill each.
3. Consider the class-wide exceptions below. Use contextual evidence to select among eligible students. An unsupported exception expires unused.
4. Create teachers and room routines, then seating, prior links and possible meeting routes. Keep present attendance, friendship, and future elected office open where unknown.
5. Give each student a typical weekday, a weekend alternative and a priority unrelated to Aurora. Give a few pairs a shared memory. Give two to four independent concerns a reason to exist before play. None requires a dramatic event.
6. Cross-check the count, identities, jobs, routes, claims and timetable. Save the complete initial state under a new run ID before the first scene. If interrupted, record the last completed step and IDs. Resume there.

### Rare circumstances · one opportunity per class per run

For each row draw once from `consider` and `ordinary`. A successful consideration permits at most one well-supported placement in this initial class. An empty candidate list ends the consideration. A later earned change follows the story.

| Table | Consider | Ordinary | Evidence required |
|---|---:|---:|---|
| EX-A · exceptional academic strength | 15 | 85 | Narrow field, practice and visible prior work. Keep the established examination results. |
| EX-B · persistent serious bullying pattern | 8 | 92 | Repeated conduct, a source of leverage, those aware of it and limits on its reach. |
| EX-F · exceptional fighting background | 1 | 99 | Sustained coaching or demonstrated history, cost, limitations and a credible reason for little school visibility. |
| EX-I · unusually influential family | 3 | 97 | A specific relationship and the narrow matters it can influence. No automatic protection. |
| EX-H · consequential undisclosed history | 8 | 92 | A past fact, a reason for privacy, an affected choice and a credible discovery route. |

Apply the matching frequency to the consideration weight only. Do not draw these five chances once per student. Avoid piling rare circumstances onto one person without a common cause. Do not manufacture a secret because a student has been quiet.

## 07. Character generation

Work in two passes. First give everyone a compact but complete record. Then read the roster side by side and deepen the ties that affect actual choices. Keep one record per person even if several pupils appear together.

### Identity and naming

- Assign `14-S001` onward in creation order. Use `14-T` for teachers and `14-X` for family, alumni, colleagues and outside contacts. Reserve project IDs for existing people. A transfer or a new seat never changes an ID.
- Give each new pupil a natural Korean name in Hangul, surname identified, a consistent family-first romanization, and one stable English display form. Use a localized name only when suitable. Record who uses each nickname and why. Same surnames are ordinary. Check complete identities against the canon roster and this class before accepting.
- A starting name pool can use family names 김, 이, 박, 최, 정, 강, 조, 윤, 장, 한, 임, 신, 오, 서, 권, 황, 안, 송, 전, 문 and given names 민재, 준서, 현우, 건우, 태현, 도윤, 지호, 승민, 재윤, 동현, 우진, 정우, 시우, 준영, 유찬, 성민, 진우, 동준, 상현, 규민, 영재, 하준, 지훈, 세진, 수빈, 재호, 민석, 선우. These are unpaired components. Expand the lists, screen combinations for namesakes and awkward readings, and preserve spelling once used. If using seeded choices, freeze any additions and their order before drawing.
- For the standard 2022 first-year cohort use 2006. Select an actual valid date from the year in calendar order. Compute completed age by subtracting birth years, then subtract one if the birthday has yet to occur. A standard student is 15 or 16 during the main story. Traditional age references may sound different. For interrupted schooling or an exceptional year, store the reason and actual date.
- Record previous school, broad residential area, usual route, travel range, reason for being at Eunjang and mode of entry. A new high-school intake and a midyear transfer create different first impressions.

### First social approach · CONDUCT

Draw once per generated student. Use the first two weights with `ordinary_student_frequency` and the last two with `delinquent_frequency`. The result describes an approach in an unfamiliar room, never a permanent role.

| Approach | Weight | First observable behavior | What remains open |
|---|---:|---|---|
| Mind own business | 54 | Finds a desk, checks a timetable, looks for a familiar face | May approach someone at lunch or prefer solitude |
| Make contact | 33 | Offers a charger, asks about a game or makes a small joke | Can exclude someone later or quietly help |
| Perform confidence | 9 | Talks about a supposed connection, tries a cutting joke, watches who laughs | May back down, apologize or try again with a different audience |
| Test a boundary | 4 | Takes a convenient seat, asks for an unfair favor, pushes a line in a group chat | May stop at resistance, seek allies or learn the cost of it |

An exceptionally harmful pattern needs its own evidence. A single rude favor does not establish it. A polite first day can coexist with misconduct in another setting.

### Build a reason to return

Choose one current priority by weight, then add an unrelated enjoyment and one thing the person would rather avoid. The follow-up fields in sections 08–13 give these choices a history.

| Table WANT | Belong somewhere | Have time alone | Improve a skill | Keep up academically | Earn or save | Gain standing | Help someone | Try a new identity |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Weight | 20 | 12 | 15 | 15 | 8 | 10 | 10 | 10 |

Finish the sentence “On an ordinary Friday, this person would change plans for ___ but would probably decline ___ because ___.” Keep the answer private until expressed through conduct or disclosure.

## 08. Personality and psychology

Give each student two dominant traits, one less obvious trait, one strength that sometimes costs them something, and one flaw that sometimes helps. Write behaviors so two students with the same adjective can be played differently.

| Dimension | Ordinary range of expression | Test it in context |
|---|---|---|
| Social initiative and awareness | Waits, mirrors, organizes, overlooks cues, notices discomfort | Who changes the subject when a joke lands badly? |
| Confidence, pride and self-esteem | Trusts a skill, compares constantly, needs recognition, tolerates correction | Does public correction feel different from a private tip? |
| Emotional maturity, patience and impulse | Pauses, lashes out, postpones, apologizes after cooling down | What happens after a bad morning at home? |
| Empathy, honesty and loyalty | Shares, withholds, protects a friend, tells an uncomfortable truth | Whose secret would this student keep at a cost? |
| Courage, aggression and risk | Avoids attention, takes measured risks, bluffs, acts under pressure | Would they object alone, in a group, or only in private? |
| Intelligence, adaptability and judgment | Notices patterns, remembers details, changes strategy, follows a routine | When does a familiar solution stop working? |
| Values and moral limits | Fairness, loyalty, independence, convenience, reputation, care | Which two pull in opposite directions? |
| Humor, voice and self-protection | Dry observation, mimicry, careful questions, deflection, silence | What changes when a teacher arrives? |

For each dimension write a concise ordinary tendency, using the same phrase across contexts only when the behavior is genuinely consistent. If a tendency is undecided, choose restrained / situational / expressive with weights 25 / 50 / 25, interpreting the scale separately for each domain. Choose **one meaningful exception** grounded in a relationship or experience. Do not roll every emotion in every scene.

### Response under pressure

Choose a primary response and, if warranted, a fallback. Suggested weights for an ambiguous low-stakes embarrassment are deflect with humor 20, minimize 18, withdraw 20, seek an ally 14, explain 18, challenge 10. Discard choices incompatible with this person. Reconsider the audience, immediate risk, fatigue and whether they can leave. A student may tolerate a friend teasing them while resenting the same line from a stranger.

Record one fear, one insecurity, a present desire, a longer ambition, a trigger, a coping habit, and something that restores ease. Keep motives private. Describe what a witness could actually perceive.

### Voice

Choose a speech rhythm, a usual way of asking for help, a subject that makes the speaker talk more, and a habit when concealing embarrassment. Track shifts between polite speech and familiarity in Korean. In the project's English dialogue, use contractions, titles, pauses, bluntness or indirect requests to carry that distance. Avoid dressing every line in honorifics.

*Noncanonical voice test.* Two boys both need the notes they missed. One asks, “Did he say which pages? I got as far as the date.” Another sends, “Can you take a picture of the board before they wipe it?” The first invites company in a small failure. The second asks for something specific and time-sensitive. Either could feel embarrassed.

## 09. Appearance and physical characteristics

At initialization give each student a date-stamped physical record. Use human variation and ordinary proportions. Measurements belong to the private record unless there is a credible way to know them.

| Field | Construction rule |
|---|---|
| Stature | Choose shorter / close to peers / taller with weights 20 / 60 / 20. Illustrative design intervals are 158–168, 169–177 and 178–187 cm. Draw an integer within the chosen interval or use a justified outlier. These are writing aids. |
| Build and weight | Choose a frame, activity pattern and present condition together. Assign a plausible weight in kg consistent with the individual description. Keep height and weight as separate facts. Do not infer strength, health, courage or gender from a number. |
| Face and hair | Pick two useful visual cues, such as a straight fringe and a crease between the brows when reading. Account for changed haircuts and glasses. |
| School clothing | Use the established uniform where known. Decide how carefully it is worn, what is borrowed or repaired, choice of outerwear, PE kit, shoes and bag. Seasonal change needs a date. |
| Outside school | Give an ordinary repeated outfit, a weather alternative and one useful item. Clothes can change how quickly an acquaintance recognizes the person. |
| Voice and movement | Set pitch, usual volume, speed, posture, walking habit and a gesture tied to an activity. Use one relevant cue at a time. |

Remember exchanged clothes, broken glasses, wet shoes, a new haircut and accommodations for injury. Different witnesses may remember different details of the same boy. A school crest can identify a school without identifying a homeroom.

## 10. Background and personal history

Prepare a short chain of past experience, present behavior and possible change. Choose two ordinary memories and one continuing influence. A memory may be pleasant, neutral, embarrassing or difficult.

| Period | Pick or compose a detail | Give it a present consequence |
|---|---|---|
| Childhood | An adult's shifts, a sibling's hobby, a regular shop visit, a repeated move | A practical skill, route, expectation or comfort |
| Elementary school | A good relay, a forgotten costume, a kind librarian, a vanished friendship | A preference about attention or asking for help |
| Middle school | Familiar lunch group, club role, school change, falling marks, a repaired dispute | Who might recognize the student and what they could know |
| Recent months | A practice routine, failed exam, family expense, friendship cooling, an apology never delivered | A reason to act differently this term |
| Arrival at Eunjang | Local allocation, commute, family preference, friends hoping to stay together, a fresh start | What was expected and what the student can already verify |

Record prior school performance, any actual disciplinary history, exposure to intimidation or violence, and former contacts. “None known” and “nothing consequential” are valid. For shared history write **one event ID**, dates, both participants and the two interpretations. A former classmate can remember a favor that the other person has forgotten.

A history must fit the student's age and time. Reject a daily competitive training schedule that overlaps a daily academy across town. Ordinary confidentiality is enough for most secrets. Keep past harm proportionate and free of spectacle. Do not insert a generated pupil into an established webtoon event to justify their importance.

## 11. Academic and practical abilities

Use a simple profile from 0 to 4. Zero means needs substantial help in the specified task, 1 means inconsistent, 2 means typical independent work, 3 means a reliable strength, and 4 means uncommon demonstrated competence. Unknown is `?`, distinct from zero.

| Table STUDY · usual academic baseline | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Weight | 6 | 25 | 51 | 18 |

Apply the baseline to Korean, English, mathematics, science and social studies. Choose one relatively strong and one relatively difficult subject without replacement. Move each one step, within 0–3 unless EX-A supports a specific 4. Give PE and arts their own evidence. Adjust particular skills for actual history. An English reader can be nervous speaking. A student can solve problems quickly and lose credit through incomplete homework.

Record discipline, recall, reasoning, creative thought, communication, leadership, negotiation, observation and problem-solving. A shared default of 2 with named exceptions is sufficient. Give each pupil a practiced skill and a beginner interest. Use the following menu or expand it.

| Domain | Concrete evidence of ability | A credible limit |
|---|---|---|
| Technology and games | Restores a file, edits a clip, calls a team play | Uses shared equipment or struggles explaining the process |
| Music and arts | Keeps tempo, draws expressions, arranges a poster | Hesitates on stage or cannot afford supplies every week |
| Sport and movement | Reads a pass, paces a run, serves accurately | A good runner may freeze during a confrontation |
| Organization | Books a room, splits a bill, keeps a practice group on schedule | Can coordinate friends yet struggle to address a teacher |
| Household and neighborhood | Prepares a meal, navigates bus transfers, watches a younger relative | Competence can consume time other students have free |

**School results.** Build performance from preparation, task fit, attendance and conditions. Maintain separate records for mock exams, school tests, performance work and individual subjects. Preserve the project's C062 ordering of Gray Yeon, Bruce Lee, Leon Kim and Harold Kang unless an established change actually affects that assessment. No generated exceptional student gets a retroactive slot. A classroom quiz can have a different result.

**Improvement.** Record what the student practiced, how often, feedback, missed sessions and a later demonstration. Update a specific skill when performance supports it. One successful question can change confidence before it changes ability.

## 12. Physical and combat capabilities

Start with current habits, relevant training and the last actual performance. The default scale covers ordinary conflict, distinct from an in-world reputation or the Shuttle Patch ranking.

| Table PHYSICAL | Weight | What the placement permits |
|---|---:|---|
| Very weak | 9 | Limited relevant conditioning or confidence under physical pressure |
| Below average | 24 | Inexperienced, tires easily or struggles with coordination |
| Average | 47 | Ordinary movement and some PE experience, uncertain under stress |
| Above average | 16 | Has a particular athletic advantage or some relevant practice |
| Capable | 4 | Demonstrated training or experience with limitations |
| Strong | Conditional | Requires prior sustained evidence of unusual local ability |
| Exceptional | Conditional | Requires EX-F at setup and specific evidence beyond a reputation |

A PHYSICAL draw grants a starting description. If Capable has no support, supply a coherent history within existing commitments or move down to the supported level. Strong requires a compatible Capable history plus independent evidence of recognized performance. EX-F permits review for Exceptional. Neither assessment proves a result against a named fighter.

Maintain separate notes for strength, speed, stamina, agility, coordination, reflexes, endurance, pain response, training, experience, awareness, composure, willingness to engage and willingness to continue after injury. A common “ordinary, untested” description may cover several. Identify the exceptions.

**Resolve a confrontation in this order.**

1. Establish what each participant wants, what they notice, distances, witnesses, exits and present limitations. Include alternatives such as leaving, asking for help or saving face.
2. Identify what each actually attempts. A threat and a decision to carry it out are separate. Respect the player's declared attempt without adding a follow-up.
3. Resolve clear differences with contextual evidence. For a genuinely uncertain NPC response, weigh believable alternatives. Never turn a rating into a guaranteed victory or a simple sum of points.
4. Record who stopped, what bystanders could see, lost property, fatigue, functional limitations, help and the interrupted routine. Preserve these until recovery is supported. A chapter transition does not heal anyone.
5. Track reputation separately. A witness may see only the last seconds. A boast may carry farther than the accurate account.

## 13. Family and socioeconomic circumstances

Build a household, then fit the student's choices to it. Use broad profiles, not judgments about character.

| Table HOUSE · constraint on ordinary spending | Weight | What to establish |
|---|---:|---|
| Tight | 20 | Which costs are covered, what needs advance planning and one low-cost source of enjoyment |
| Managed | 48 | Regular allowance or reimbursement, occasional trade-offs and the next family priority |
| Comfortable | 27 | Reliable access to selected activities and an actual limit on time or permission |
| Affluent | 5 | Resources the student can personally access and conditions attached |

Choose caregivers and their work or study hours, siblings or other household members, type of home and shared space, relationship quality by pair, expectations, house rules, curfew, recurring chores and a weekend obligation. Vary household structure without assigning an automatic disadvantage. A parent can be affectionate and frequently unavailable. An affluent family needs EX-I or established evidence to exercise unusual institutional influence.

**Money procedure.** Set an explicit allowance or reimbursement arrangement in won. As illustrative weekly discretionary amounts, consider ₩5,000, ₩10,000, ₩20,000 or ₩35,000, or direct reimbursement. Record whether transit, academy, meals and phone costs come from a separate source. Update cash, card balance, owed favors and promised repayments separately. A student may be able to get home while unable to buy a snack.

**Period checks.** Seoul's high-school meal provision and 2022 eligible youth fare of ₩720 for a basic subway ride give useful context [S4]. A home meal, a school lunch, a takeaway snack and dinner after academy affect the budget differently. A family business shift and paid employment have different arrangements. For a specific job check age, supervision, period-appropriate conditions, pay date, travel home and compatibility with school. Do not build the household economy around money that has yet to be received.

## 14. Teachers and school administration

Create one homeroom teacher and enough subject teachers to cover the timetable. A subject teacher may also be the homeroom teacher or teach another class. Reuse established staff when supported. Include a counselor, health room or student affairs contact as the need becomes concrete.

For each teacher record an ID, name, approximate age, role, subjects, usual room, supervision windows, teaching style, speaking rhythm, one professional priority, one constraint, what they notice quickly, what they miss, who trusts them, and how they follow up. Give each an ordinary human interest. Avoid a staff room in which every adult is negligent or perfectly informed.

| Table ADULT · first move under ambiguity | Weight | A second move if the issue persists |
|---|---:|---|
| Quiet individual check | 30 | Arrange separate conversations and check back later |
| Restore the routine first | 25 | Return to the person after the lesson |
| Seek corroboration | 20 | Ask another teacher or witness what they actually observed |
| Make expectations explicit | 15 | Set a clear boundary and check compliance |
| Miss or misread a subtle cue | 10 | Reconsider when the pattern or another report reaches them |

Use the table for initial style. A clear emergency takes immediate priority. One mistaken interpretation does not settle the outcome of a later report.

**Administration.** Set attendance and phone routines, cleaning rotations, notice delivery and a provisional timetable. Record planned, announced and completed elections separately. Leave president and deputy vacant before selection. A temporary volunteer has only the task delegated to them. When due, let candidates choose whether to stand, account for eligibility, known contacts, practical trust and public support, and resolve a credible result. Never assume the UCC votes, accepts nomination or takes office. Record changes of duty and missed work.

## 15. Classroom layout and seating

Use established visual evidence where available. Otherwise log a modest **generated layout** with front board, teacher's area, doors, window side, corridor side, aisles, bag storage and any obstructions. Do not infer a shared wall with 1-5 from consecutive numbers.

1. For 20–26 pupils a five-column plan with enough rows is a workable assumption. Label rows from the board and columns from the window side. Leave unused desks explicitly empty. For a different room choose capacity before assignment.
2. Reserve only established seating instructions, access needs and committed places. A pending place for Aurora is a capacity allowance, never a declared action. If seating is free choice, let NPCs choose according to needs and arrival order without passing a pending UCC decision.
3. For a teacher-assigned random plan, iterate the remaining student IDs in order and pick from available desks in row-major order without replacement. For a structured plan use the teacher's reason. Record assignment separately from who is sitting there this minute.
4. Record immediate neighbors, routes to the door and which sightlines are obstructed. For an overheard exchange check distance, voice, attention, noise and timing. A back-row witness may see movement and miss words.
5. On a move preserve the prior plan with an effective time. Check whether borrowed belongings move too. Do not regenerate friendships because two desks move apart.

**Noncanonical visibility check.** A person by the door can see a missing desk occupant come in late. The student behind a raised book may only hear the door. The pupil at the window with headphones might miss both. None automatically knows the reason for the delay.

## 16. Social groups and relationships

Start with contacts that could predate the first day, then let new groups grow through actual meetings. Avoid drawing a relationship independently for every possible pair.

### Build the starting network

1. Choose three to six fictional feeder-school or neighborhood clusters where appropriate. Vary sizes and leave some single arrivals. Map plausible shared routes, prior hobbies and academy times. No automatic links to canon acquaintances.
2. Per pupil, consider how many **prior contacts to initiate** using 0 / 1 / 2 / 3 with weights 42 / 35 / 18 / 5. Select without replacement among compatible peers. Skip duplicates and record the shared occasion once. An incoming link can give a student more contacts than they initiated.
3. For each viable pair choose recognition only 40, casual acquaintance 32, old friends 18, awkward or cooled contact 8, unresolved friction 2. Write each direction separately. No compatible candidate means no connection.
4. Record overlap between transport, games, study, lunch, sports and hobbies. A possible meeting is only a route. A group forms when people actually coordinate, or a prior group has a supported shared history.
5. Check for more than one center of activity and at least some lives independent of the UCC. A lone student may prefer solitude. An outsider may have close friends at another school.

### Directed relationship record

For each meaningful direction track familiarity, friendship, trust, respect, affection, admiration, fear, resentment, jealousy, rivalry, dependence, suspicion, gratitude and obligations. Store only relevant values. Missing means unassessed. Use `0` explicitly absent, `1` slight, `2` influences behavior, `3` matters even at a cost. These are private writing aids. Do not total them into a single score.

**Update rule.** Identify what the observer believes occurred, what was at stake and whether the act fits an established pattern. A small interaction usually changes only a memory or expectation. A meaningful one can shift one or two relevant dimensions by one step. A larger change needs a decisive experience and a recorded reason. Repeated apologies without changed conduct need not restore trust.

*Noncanonical example.* A pupil shares notes three times. The borrower begins to rely on him and is grateful. The lender thinks they are becoming friends. When the borrower chooses another lunch table, only the lender feels let down. Neither knows the other's interpretation yet.

Maintain separate answers to “Who can get a laugh?”, “Who can ask for a favor?”, “Who is trusted with money?”, “Who gets left alone?” and “Who knows a teacher will listen?” Leave an answer empty if nobody has that influence.

## 17. Hierarchy, bullying and delinquency

Separate the act, the pattern and the label. An unwanted joke can hurt on the first occasion. A series of apparently small requests may become coercive when refusal has a cost. Record concrete conduct, power differences, repetition, responses and effects. Never assign a permanent “victim type.”

| Circumstance | What to check | Plausible alternatives |
|---|---|---|
| A joke at somebody's expense | Who normally jokes with whom? Was there an easy way to object? | A laugh dies, someone changes the subject, a private check follows, a limit is ignored |
| A student keeps doing other people's errands | Who can refuse? Is time, money or belonging at stake? | A friend joins the walk, someone refuses, a teacher notices lateness, the requests cease |
| A screenshot or exclusion circulates | Who has the original, who was added later, who has a reason to share? | Private correction, humiliation, silence, apology, an adult hearing a partial story |
| A boast about another classroom | What access actually exists? Who would know the claim was false? | Bluff withdrawn, joke redirected, uneasy silence, a request to explain |
| Prior intimidation resurfaces | What has changed in company, support, evidence or supervision? | Avoidance, intervention, help-seeking, a changed route, further misconduct |
| Actual danger or harm | Who can reach help now? Who can give a first-hand account? | Safety and care, separation, formal reporting, family contact and ongoing consequences |

### Decide what happens next

**First choose a purpose.** Possible motives include attention, a shortcut, group approval, anger, fear of exclusion, loyalty and control. Distinguish initiator, willing participant, reluctant follower, uncomfortable witness, private supporter and reporter. One person's role can change between encounters.

**Then weigh a response.** For a show-off meeting unexpected resistance in a minor incident, use withdraw 30, laugh it off 27, look to peers 18, explain or apologize 12, persist verbally 13. An audience that disapproves removes some reasons to persist. Adult visibility can change public behavior while leaving private resentment. Keep a bystander's courage separate from physical ability.

**Use the following gates only for genuine uncertainty.** They are writing defaults, never required steps before intervention. Apply each at most once per distinct trigger. Do not roll in every exchange until trouble happens.

| Gate | Eligibility | Default options and weights |
|---|---|---|
| SERIOUS | A credible ongoing grievance, existing leverage, repeated harm or a concrete high-stakes consequence is already in play | Remain contained or recede 94, materially worsen 6 |
| CONTACT | An actual confrontation, proximity, a willing actor and circumstances in which contact is plausible | Remain nonphysical or disengage 92, physical incident 8 |

The first gate uses `serious_conflict_frequency` and the second `violence_frequency` on the adverse option only. A serious exclusion can stay entirely nonphysical. A brief shove need not become a feud. When a specific act is already established, resolve it and its consequences. Never use the table to erase harm, delay care or override a deliberate decision.

**After an incident** record immediate needs, witnesses by phase, what the adults actually receive, separate accounts, evidence, practical safety arrangements and the next follow-up. Distinguish a statement, an investigation and a finding. Track the effect on lunch, attendance, travel, sleep, missing work, family trust and future contact. Use the project's [institutional guide](https://github.com/Blue-Cheesecake/NovelsContext/blob/main/WeakHero/Canon/institutions/index.md) for period detail. Avoid assuming either complete adult indifference or automatic punishment.

<a id="school-day"></a>

## 18. Everyday school life

Define a school routine once and record date-specific changes. This **illustrative generated clock** can be replaced by better evidence. Each interval is local Seoul time.

| Window | Routine | Who may cross paths |
|---|---|---|
| 07:50–08:30 | Arrival, changing shoes where appropriate, finishing work | Fellow commuters, duty staff, early arrivals |
| 08:30–08:40 | Homeroom, attendance and notices | Present students and the teacher |
| 08:40–12:30 | Four 50-minute periods with three 10-minute breaks | Deskmates, lab partners, friends passing through |
| 12:30–13:30 | Lunch, short errands, club notices | People in the same queue, table or corridor |
| 13:30–16:20 | Up to three 50-minute periods with two 10-minute breaks | PE groups, subject teachers, classmates changing rooms |
| 16:20–16:40 | Closing and rotating duties where due | Duty partners, staff, those waiting for friends |
| Later | Clubs, supervised study, academy, work, family or leisure | Only those whose time and routes overlap |

For opening day, ceremonies, exams, excursions or a short schedule, replace the relevant blocks. Never force seven periods into a shortened day. The register can distinguish attendance, tardiness, an approved absence, a missed period and leaving early. Offices require elections or another established appointment. Define the local phone rule and how different teachers actually enforce it.

### Construct an ordinary week

- Place recurring subject blocks, PE, club time, cleaning, a changing pair or small group task and one shared notice. Reuse this template until a reason changes it.
- At each played interval ask what work is out, who still owes something, who is physically present, what is due next and how much time remains. One observable detail can convey the answers.
- Rotate routine duties in groups sized to the room. Record switches, illness cover, a borrowed key or an unfinished job. A turn at cleanup can create a legitimate reason for two classmates to be alone.
- Early March may bring introductions and a temporary timetable. April–May and June–July may increase assessment pressure. Late summer and autumn can bring renewed duties and festival preparation. These are buffers for planning. The project calendar controls specific dates.
- Keep ordinary school days ordinary. When a student has already answered, return to the task or move to the next meaningful moment. Do not add a confrontation to justify a transition.

## 19. Life outside school

For every student record a household anchor, an outside interest, a contact or place beyond school, a protected free interval, two typical weekday patterns and a weekend variation. Give at least one activity a reason unrelated to status or grades.

### Weekly time budget

Draw a main after-school pattern and add one secondary activity only if it fits. Use the weights as narrative variety, independent of any measured tutoring rate.

| Table AFTER | Weight | Example commitments | What can interrupt them |
|---|---:|---|---|
| Private academy or tutoring | 27 | Two or three sessions, homework, transport | A make-up class, test, tuition decision or a late bus |
| Home, self-study or library | 22 | Dinner, chores, quiet time, exam work | A shared room, a visiting relative or a book due back |
| Sport, club, arts or practice | 16 | Equipment, rehearsal, court booking | A missing partner, changed venue or sore ankle |
| Friends, games or neighborhood | 16 | PC bang, game night, snacks, board games | Costs, curfew, changed teams or a parent calling |
| Family care or household work | 11 | A sibling, grocery run, pet, family shop | A shift change or an unexpected errand |
| Independent project or community | 6 | Drawing, recording, reading, religious group, volunteering | Lack of privacy, materials or a canceled meeting |
| Paid work where appropriate | 2 | Specific permitted duties and hours | School obligation, supervisor, transport or family expectations |

A pupil may study privately even if another activity is the main commitment. Establish the actual sessions. For hobbies expand into cooking, music, sports fandom, models, used books, photography, collecting, online communities or a simple walk. A weekend may bring grandparents, family meals, a movie, shopping, a birthday, a park, karaoke, an arcade, a café, a date or nothing scheduled. Keep romance age-appropriate and voluntary. A recurring family expectation can bring satisfaction as well as pressure.

### Can they make it?

Work backward from the next hard commitment. Include packing, waiting, walking at both ends, transfer time, fare, food, phone access and permission. For a fictional route choose a stable **door-to-door** range such as local walk 5–20 min, nearby transit 15–40 min or a longer connection 35–65 min. These are replaceable estimates. Do not add the same walking time twice. Choose broad neighborhoods or route landmarks. A fictional campus has no verified real-world street address.

*Noncanonical test.* A duty ends at 16:40. A lesson at 17:20 requires 20–35 minutes of travel and five minutes to get settled. The available slack is 0–15 minutes. A friend proposing a 25-minute detour needs a different plan. An invitation can lead to a short shared walk, a later message or no meeting at all.

### Communication

Distinguish class chat, smaller chats, direct messages, private accounts, games and in-person talk. Record membership and device access. A notification delivered during a lesson can remain unread until dismissal. A missed call can matter without an immediate reply. Use features available in 2022. An online acquaintance may know a nickname without recognizing its owner at school.

<a id="events"></a>

## 20. Plot and event generation

Begin with something someone was already trying to do. A new incident should change a choice, reveal a side of someone or place a reasonable demand on their time. It can also end as one pleasant, awkward or funny moment.

### When to consider something new

At the start of a local week list eligible windows from the actual schedule. Divide them in chronological order into at most the configured number of slots, normally early week, late week and weekend. For each slot use at most one new class-wide opportunity, including skipped intervals. Choose a single suitable window within each nonempty group and save that choice. Use the first full weekly plan or the remaining windows at an initial midweek start. A replay, another conversational turn or a more detailed rendering of the same interval never grants more slots.

Resolve due obligations and any pending choice first. If crowded, already at the active limit or without a viable participant, mark the slot unused. Do not save up missed opportunities. An event caused by the player, school schedule or a past promise needs no slot.

| Table EVENT · one class-wide opportunity | Weight | Scope |
|---|---:|---|
| Routine continues | 38 | No new thread. Continue work, share an ordinary moment or pass time. |
| Everyday school life | 21 | A small useful, awkward or funny development |
| Friendship and shared interests | 12 | A chance to make, maintain or change a connection |
| Personal development | 9 | A practice, decision, setback or modest achievement |
| Home and outside life | 9 | A change of plan caused by a second part of someone's life |
| Interpersonal friction | 8 | A conflicting expectation, boundary or claim |
| Age-appropriate romantic possibility | 3 | A private interest or ordinary opening to spend time together |

Apply `everyday_life_frequency` to everyday school life, `interpersonal_conflict_frequency` to friction and `romance_frequency` to romantic possibilities. Keep routine available. Remove romance if there is no credible basis. Repeated opportunities never imply mutual attraction. Serious harm and physical incidents do not appear as free-standing random prompts.

### Build one incident

1. **Actor.** Shortlist available NPCs with a matching goal. Weight a due personal concern 4, a relevant regular activity 2, an idle but interested student 1. Reduce repeated spotlight by preferring another equally eligible person. Never draw Aurora as an actor.
2. **Other party.** Choose an existing tie, a shared place with a specific reason to be there, or nobody. Solo problems are valid. Do not sample the canon cast as a pool of surprise visitors.
3. **Pressure.** Select one prompt from the relevant row below or compose an equivalent tied to the person's life. Use equal weights among reasonable prompts if undecided. Reject a near-repeat without a changed circumstance.
4. **Choice.** Give the actor a preferred approach, a fallback and a reason to give up. Identify a real opportunity for someone else to affect it. If the UCC must choose, stop at the opportunity.
5. **Effect.** Resolve only what is due. Record a concrete consequence or close the event with none. A minor incident needs a thread only if it leaves something outstanding.

### Prompt bank

| Family | Choose a starting circumstance | What could give it a second life |
|---|---|---|
| School | Someone saved a lunch seat. Two worksheets are stuck together. A duty swap was agreed verbally. A PE team has an odd number. A window latch sticks. A teacher returns the wrong notebook. | Someone remembers a kindness, a deadline shifts, a private page was visible or the task becomes routine. |
| Friendship | A familiar gaming partner turns up at a different lunch table. Someone packs too much food. A group needs a fourth player. A friend stops waiting at the gate. An invitation went to an old chat. | A standing arrangement forms, someone misreads the omission, or a quiet correction settles it. |
| Personal | A pupil tries out for a club, practices a presentation alone, submits a drawing, breaks a gaming streak, saves for headphones or tries to study without a tutor. | A new habit costs time, feedback stings, a skill earns a small responsibility or the enthusiasm fades. |
| Home | A caregiver changes shifts. A sibling needs a pickup. The family moves a desk into the shared room. An old friend returns a borrowed game. A shop closes early. A birthday plan exceeds the budget. | New commuting partners, less privacy, awkward money talk, a family tradition or a canceled outing. |
| Friction | A joke survives longer than intended. One name is missing from group work. Someone claims a friendship they barely have. A favor has become expected. A rival club wants the same room. | A correction costs face, a witness chooses a side, somebody sets a boundary or the grievance loses its audience. |
| Interest | A student rehearses a message and abandons it. Someone asks a friend about a hobby. Two students have started timing the same bus. A rumor makes a perfectly ordinary friendship awkward. | Reciprocation remains unknown. Leave room for embarrassment, a respectful refusal, a friendship or privacy. |

### Ways to surprise without raising the stakes

Change **one** condition when a familiar situation recurs. A different person overhears it. The student who usually pays is short this week. The confident speaker knows little about the subject. The intended audience is absent. Someone remembered a preference long after the favor was forgotten. A parent is unexpectedly available. Leave the other conditions intact so the change means something.

## 21. Long-term storyline development

Keep a small number of active concerns in focus. Distinguish a timetable obligation, a passing moment and an unfolding story. A story needs a continuing stake and an identifiable next opportunity.

| State | Entry condition | Next review |
|---|---|---|
| Latent | A desire or problem exists without an opportunity | When a named condition changes |
| Open | A person has acted or a deadline has become real | Next relevant contact or deadline |
| Waiting | Progress requires a reply, resource, permission or recovery | When it becomes possible, or at a stated expiry |
| Intensifying | The stakes changed through a particular act or loss | Before assuming another escalation |
| Easing | An obstacle has weakened or somebody has accepted a limit | Check whether the consequence still matters |
| Dormant | No one currently has both reason and means to continue | A named new stimulus only |
| Closed | Resolved, abandoned, expired or overtaken by events | Preserve what remains. Reopen only for a fresh cause. |

At a review, test the next actor's goal, knowledge, resources, obligations, and available alternatives. If several outcomes fit equally, use **REVIEW** weights 32 take a small step, 24 delay, 18 adapt, 16 settle or let go, 10 complicate. Exclude impossible options. A complication needs a concrete cause. If there is no new fact, do not roll repeatedly. At a second idle review, move to dormant or closed unless a genuine future date is known.

### Three noncanonical examples of development

**The last ten minutes.** A student repeatedly leaves club practice before cleanup because he collects a sibling. The others only see him leave. One wants the duty chart changed. A private conversation could give them enough to arrange an earlier job without disclosing his home circumstances. A missed conversation could leave a perfectly enforceable but unpopular rota. If the club changes rooms and the duty disappears, close the practical issue. Preserve any feelings already earned.

**A name missing from the credits.** Someone makes a useful sketch for a shared project but never asks to present. The person assembling the slides only knows the account name on a forwarded image. A correction is easy before submission and harder after it. A nearby classmate may know who drew it, the teacher may only know who uploaded it, and the artist may care more about being asked next time. No one has to be malicious.

**A borrowed reputation.** A boy claims a student in another room waves to him every morning. His audience starts asking for introductions. He could quietly change the subject, admit they ride the same bus or double down. If a peer checks, determine what was actually asked and heard. The named student may never learn about it. A loss of face can be the entire consequence.

These are construction examples. Never schedule them by default. Allow separate concerns to meet only through a shared person, place, object, deadline or information path.

## 22. Independent NPC progression

Use a small calendar of obligations plus a rotating review of ordinary lives. Students continue living between appearances.

| Cadence | Work to do |
|---|---|
| At a meaningful action | Resolve immediate consequences, identify direct witnesses, update property and obligations, stop at a UCC response. |
| At a change of period or location | Check arrivals, duties, who can hear, unsent messages and the next reachable location. |
| At the end of an elapsed day | Close attendance, record material expenses, missed commitments and limitations. Carry forward unanswered messages. |
| Once per elapsed week | Review due threads and one rotating subset of quiet pupils. Check activity, contact, one small gain or cost if earned. No change is valid. |
| At a month or term boundary | Review slow habits, finances, clubs, altered friendships, learning, weather and dated school changes. Keep stable details stable. |

For the rotating review, distribute stable student IDs across four groups by creation index modulo four. Visit one group each elapsed week in order. Urgent or due matters follow their own time regardless of group. A review never creates an extra EVENT draw.

**Offscreen rule.** Resolve only decisions the relevant NPC could make from their own knowledge. If the NPC needs Aurora to agree, attend, lend something or answer, represent the request at the earliest reachable moment and hold its dependent outcome. A refusal, deliberate silence and failure to show up are distinct. Never infer one from a pause in chat.

For an allowed jump in time, compare existing commitments, canon dependencies, incoming communications, optional slots, reviews and the end of the jump. Process whichever comes first. Settle simultaneous independent activity from what each person knew immediately beforehand. Apply causal order where one event supplies the next. Record completed IDs. Stop at an unresolved UCC choice unless the player's explicit skip instructions already settle it.

Report only the part visible through the active viewpoint. A new seat, a quieter group chat or an empty practice room can be the first sign that something changed. Other lives may remain entirely unseen.

## 23. Calendar and offscreen simulation

Run one main clock in Seoul time. Use the date, chapter boundary and exact pending moment together. An episode number alone cannot distinguish before and after a call. At the opening, the proposed date is Wednesday, March 2, 2022. The player still controls when play begins.

### Calendar procedure

1. Read the relevant rows in `wh_estimated_world_timeline_2022.md` for the whole interval, including simultaneous scenes and events outside the classroom. Check any established changes. This guide carries no replacement calendar.
2. Mark actual teaching days, weekends, holidays, temporary timetables and known absences. An interval without comic panels still has normal routines where appropriate. A gap alone cannot establish a school closure.
3. Insert only known commitments and plausible local routines. Respect reserved places and people. Track a character's departure, travel and arrival separately.
4. Advance in chronological order through the requested boundary. Capture the cursor at the last completed event. Never mark the whole day finished when the scene stopped at lunch.
5. On a flashback store the present cursor, active mode, pending UCC action and viewpoint. Use historical ages, knowledge and relationships. Restore the cursor afterward. No additional present-day slots, messages or developments accrue while recalling the past.

### Reference points for checking continuity

These are reminders of when to consult the underlying material. They grant no advance knowledge to a student and assign no outcome to Class 1-4.

| Estimated placement | Consult | Check before involving 1-4 |
|---|---|---|
| March 2–8 | C001–011 | Which class was actually present? When could a first account travel? |
| March 10–18 | C012–025 | A classroom audience, a recording recipient and someone repeating a story have different evidence. |
| April 4–5 | C047–048 | Distinguish Rowan's reappearance from confirmed attendance in 1-1. Never place him in the opening register. |
| April 14–18 | C062–068 | Distinguish a posted academic result from subsequent lunchtime observations. |
| April 28–May 6 | C080–100 | Keep adjacent-day dependencies, evening travel and actual availability separate from rumor. |
| May 26–27 | C114–127 | Respect simultaneous locations and the later timing of reported results. |
| July 2 | C146–151 | A Saturday trip and simultaneous activity in Seoul limit who is reachable in person. |
| July 27–August 21 | Gap before C187 | The project treats this as a possible summer interval. Do not invent a full term of compulsory classes. |
| September 9–12 | 2022 Chuseok period [S4] | Check holiday travel and family obligations before scheduling an ordinary school morning. |
| October 21 | C217–218 | Check festival roles, access and sightings. A class contribution need not replace anyone's work. |
| October 24–28 | C219–256 | Track prerequisites, communications and absences individually. Keep the project's Friday placement unless causally altered. |
| Through November 19 | C257–267 | Separate retrospect, present developments and estimated placement. No automatic endpoint for a generated personal story. |

If the exact calendar is unavailable during a future run, preserve the last verified boundary. Continue independent activity only where the missing placement cannot affect it. Recover the reference before asserting a disputed date.

<a id="continuity"></a>

## 24. Canon integration and divergence

**Default.** Original causes continue offscreen. The classroom can have a full day without making any difference to a neighboring plot. Do not place a student at an important incident merely because the narrator knows it will happen.

For any proposed crossover, test five conditions.

1. **Presence.** Can this person reach this place in time, or is there a working channel?
2. **Knowledge.** What do they actually know before deciding?
3. **Reason.** Why would they act now, despite the cost and alternatives?
4. **Ability.** What could they realistically change with the means available?
5. **Dependency.** Which actual prerequisite, choice or outcome changes because of the act?

If no dependency changes, record a local consequence, even if someone gains an impression of a canon student. If one changes, freeze the last shared moment and compare the affected paths.

| Effect | Treatment |
|---|---|
| A bystander learns something | Update their knowledge. Only an actual communication or action can carry the effect farther. |
| A participant is delayed | Calculate the arrival and any remaining slack. Preserve the event if the prerequisite still holds. |
| A required object or message fails to arrive | Check independently established alternatives. Do not invent a substitute messenger to recover the original scene. |
| An informed participant decides differently | Respect their personality at this point, available evidence and new stakes. Recheck downstream decisions in order. |
| A planned event becomes impossible | Mark it displaced, canceled or changed in the run's deviation record. Preserve the calendar as a reference and keep unrelated activity on time. |

*Noncanonical timing test.* A required item is due at 16:30. An errand changes delivery from 16:10 to 16:22. The deadline still holds. A delivery at 16:38 warrants checking whether the recipient waited, left or already had a usable alternative. It does not by itself establish which outcome occurred.

For each change distinguish **local**, **pending dependency**, **altered**, **displaced** and **unaffected**. Rejoin the default schedule wherever its causes still hold, retaining every consequence already established.

## 25. Aurora and player agency

Use Aurora's current player-supplied profile, appearance, enrollment and history. Silence in the profile is unknown. The generator cannot infer identity, abilities, arrival, residence, acquaintances, seat choice, feelings or decisions from a project name.

- NPCs can make offers, refuse favors, misread a visible action, stop caring, keep a secret, seek company or act independently. Most classmates have immediate concerns of their own. First impressions require evidence and may differ.
- When the player supplies an attempt, preserve the action, order, conditions and intended scope. Resolve the world's response. Never add Aurora's next move, voice, emotion, motive, disclosure, friendship, voluntary silence or use of ability.
- A request delivered to Aurora creates a response opportunity. A sent message is not proof Aurora read it. A private intention to invite Aurora creates no commitment.
- Never fill an unresolved choice through a cutaway, timetable jump, group decision, seating algorithm, election, expense or relationship update. Explicit, bounded delegation ends where the player specified.
- Before narrating, use the project's applicable writing guidance. Narration, action and visible consequences are in Thai. Spoken dialogue, thoughts and dialogue tags are in English. Preserve supplied English speech verbatim. Translate only Thai speech in mixed input. UCC thoughts remain private and require player supply or delegation.
- Default to Interactive when play starts without another mode. Preserve the active mode on continuation. Narrative uses sustained novel prose. Dual leads with narrative and changes to immediate interaction only at the meaningful handoff. A one-off cutaway returns to the prior mode. Never print generator mechanics in the scene.

**Noncanonical handoff test.** An NPC can offer the last seat on a bus. End at the offer if the next meaningful action belongs to Aurora. The generator cannot record who took it, how Aurora felt about it or whether the two rode home together.

## 26. Information and knowledge management

For each consequential fact, separate objective event, evidence, claim, recipients and present belief. Use one claim ID per version. A correction creates a linked version and must reach people separately.

| Channel | Maximum justified knowledge | Still uncertain |
|---|---|---|
| Direct sight or hearing | What was visible or audible during that interval | Earlier cause, private thoughts, events around the corner |
| Conversation | The words heard and the speaker's apparent confidence | Accuracy and omissions |
| Class or private chat | Content actually received and read, including visible timestamps | Who else read it, who took a screenshot or what was deleted |
| Cropped recording | Visible frames and audible segments | What came before, who edited it or who started the incident |
| Posted result or announcement | Items shown to this audience | Private circumstances or an explanation the notice omits |
| Shuttle Patch | Material available through verified access or an identified intermediary | Full network knowledge, exact motives, unseen injuries or later rankings |
| Narrator-only record | Context for resolving private actions | No automatic transfer to a character, including the UCC |

For each potential retelling require a sender, opportunity, reason, specific recipient and a time. A trivial fact often stops. If uncertain and a genuine sharing opportunity exists, use **TELL** keep private 50, tell one trusted person 30, tell a small relevant group 16, wider post 4. Remove unsupported channels. Weigh loyalty, embarrassment, benefit and risk. Do not run a transmission roll for every listener every day. Give omissions or distortions a reason, such as noise, compression, a joke or deliberate exaggeration.

*Noncanonical example.* A witness sees two uniforms beside a store. A friend receives a cropped picture captioned “They skipped.” A teacher hears only that one student missed a roll call. The three records support different beliefs. A later attendance correction reaches only the people who receive it. Losing the original picture does not erase someone's memory.

## 27. Continuity and persistence

The guide is reusable. The playthrough is particular. Never put an accepted roster, live seed, current attendance or secret into the master guide. On an authorized save, place the relevant records in the project's save point. Do not create a second file during generator preparation.

### What survives a new conversation

| Record | Preserve | Update only when |
|---|---|---|
| Run identity | Run ID, resolved seed or curated label, settings, method, guide version, source references | Starting an explicit alternate continuity or documenting a migration |
| Baseline population | Stable IDs, complete identities, original appearance, prior history, abilities, initial schedule and shared memories | A supported correction is recorded. Later changes go in dated history. |
| Current state | Attendance, present location, clothes, possessions, physical limitations, duties, money, promises and active goals | Something happens or an earlier error is corrected |
| Relationships and knowledge | Directed changes, exact important disclosures, witnesses, false beliefs, secrecy and sources | An interaction, receipt, correction or supported change of mind occurs |
| Threads and clock | Active and dormant causes, due dates, elapsed windows, used slots, last processed IDs, unresolved simultaneous action | An opportunity actually passes or an event is resolved |
| Canon changes | Original reference, divergence, cause, witnesses, current effect, dependent events and unaffected schedule | New evidence or a decision changes the dependency |
| Handoff | Player's last supplied action, exact unanswered words, physical arrangement, mode, viewpoint and next right to act | Play progresses beyond that point |

**Initial save.** Include the entire accepted roster, faculty, relevant external people and resolved setup. Store even the quiet pupils. If play begins before an export is requested, keep these facts in the ongoing run context and include them in the next authorized save. Never imply a permanent background database exists.

**Later saves.** For a portable single save include the baseline plus accumulated changes in a consolidated current record. A compact update may point to an accessible earlier snapshot only by exact identity and revision, followed by all intervening changes in order. If a new conversation may not have the earlier material, include the full current state. Preserve details in the private reference without reciting them as player knowledge.

**Recovery.** Apply the latest valid snapshot, ordered changes and subsequent exchanges. Check for a correction or an already answered question. If a person has an established identity but an unknown detail, fill just that gap when needed and label its basis. If the underlying roster or a meaningful choice is missing, do not regenerate it or improvise the answer. Recover the source or request only the missing passage. Keep unrelated, supported facts intact.

**Persistence check.** Reading the same paragraph twice, describing an elapsed interval from another viewpoint or loading the same save twice must leave the underlying events unchanged. Record any newly established observation separately. Use event IDs and processed intervals, including decisions to do nothing. Store a pending action before resolving its consequences. Record a completed action once.

<a id="records"></a>

## 28. Character and world state templates

The following are **blank schemas**, not an active save. Copy them into a run only on authorized initialization or save. Replace null with a fact, a qualified estimate, `unknown` or `not_applicable` as appropriate. A missing entry means unassessed. Use ISO dates and local times, or a bounded interval when exact time is unknown. Keep records keyed by stable ID. For readable prose use short phrases or full sentences as values.

### A. Run header and exact stopping point

```yaml
run:
  id: null
  guide_version: null
  stage: null
  completed_setup_steps: []
  settings_resolved: {}
  seed_or_curated_label: null
  selection_method_and_version: null
  source_calendar_and_revision: null
  save_parent_and_revision: null
  corrections: []
  committed_decisions: {}
  present_date_time_and_timezone: null
  chapter_and_moment: null
  processed_through: null
  completed_event_ids: []
  known_pending_obligations_and_review_times: []
  planned_weekly_windows_and_slot_ids: []
  used_or_declined_weekly_slots: []
  next_review_group: null
  parallel_events_in_progress: []
  flashback_return_cursor: null
handoff:
  paused: null
  mode_and_return_mode: null
  viewpoint: null
  exact_place_and_positions: null
  present_approaching_absent: []
  latest_player_action_and_conditions: null
  last_player_input_verbatim: null
  last_completed_beat: null
  exact_pending_words_or_attempt: null
  next_person_entitled_to_act: null
  remaining_player_delegation: null
  visible_constraints_and_time_left: null
  unresolved_choices: []
  material_changes_since_previous_save: []
```

### B. One generated person

Use this for students, adapting non-applicable fields for adults and outside contacts. For Aurora store a reference to the supplied profile and established observations only. Never complete an NPC template on the player's behalf.

```yaml
person:
  id: null
  basis_and_first_established: null
  role_school_room_or_subject: null
  hangul_family_given_romanization_display: {}
  nicknames_and_users: {}
  birth_date_age_as_of_gender: {}
  residence_commute_and_entry: {}
  previous_school_and_contacts: []
  height_weight_build_as_of: {}
  face_hair_voice_movement: {}
  uniform_casual_items_and_changes: {}
  personality_dimensions: {}
  strengths_costs_flaws_and_exceptions: []
  values_fears_insecurities_boundaries: []
  goals_desires_ambitions: []
  triggers_coping_and_recovery: []
  voice_by_audience_and_habits: {}
  childhood_and_school_history: []
  discipline_bullying_and_prior_exposure: []
  household_caregivers_work_siblings_housing: {}
  rules_expectations_chores_and_curfew: {}
  money_sources_costs_balance_and_debts: {}
  subjects_discipline_and_results: {}
  reasoning_social_and_practical_skills: {}
  physical_profile_training_and_limits: {}
  typical_weekdays_weekend_and_outside_life: {}
  preferred_contacts_places_and_chats: []
  independent_priority_and_tradeoff: null
  current_location_clothes_and_property: {}
  condition_fatigue_injuries_and_limitations: {}
  current_goal_mood_and_next_obligation: {}
  reputation_by_audience: {}
  link_ids_claim_ids_and_thread_ids: []
  dated_changes_and_causes: []
  private_details_and_disclosure_conditions: []
  open_questions_and_unfulfilled_promises: []
```

### C. Homeroom, contact and information

```yaml
classroom:
  date_time: null
  opening_target_and_current_enrolled_count: {}
  ucc_enrollment_basis_and_unresolved_capacity: {}
  roster_ids: []
  teacher_ids_and_duties: {}
  officers_status_and_selection_date: {}
  room_geometry_and_layout_basis: {}
  seat_assignments_and_effective_time: {}
  current_occupancy_and_attendance: {}
  timetable_exceptions_and_phone_rule: {}
  duties_and_swaps: []
  groups_membership_and_overlap: {}
  influence_by_context: {}
  recent_incidents_and_teacher_awareness: []
  rumor_ids: []
  upcoming_school_and_home_commitments: []
relationship:
  id: null
  from_id: null
  toward_id: null
  known_since_and_shared_event_ids: []
  familiarity_friendship_trust_respect: {}
  affection_admiration_fear_resentment: {}
  jealousy_rivalry_dependence_suspicion: {}
  gratitude_obligations_and_limits: {}
  last_change_reason_and_time: null
  reverse_record_id_if_known: null
claim:
  id_and_preceding_version: {}
  underlying_event_id: null
  objective_fact_and_uncertainty: null
  exact_claim_or_important_words: null
  origin_and_channel: null
  sent_delivered_read_or_overheard_times: {}
  audience_members_and_actual_recipients: []
  belief_confidence_and_inference_by_person: {}
  withheld_details_and_corrections: []
  ucc_observable_information_only: null
```

### D. Events, threads, canon and draws

```yaml
event:
  id: null
  start_end_place: {}
  cause_and_prerequisites: []
  actors_witnesses_and_blind_spots: {}
  action_and_immediate_effect: null
  affected_people_property_and_claims: []
  status_and_commit_time: null
  pending_response_or_deadline: null
thread:
  id_and_state: {}
  origin_and_trigger: null
  participants_motives_and_relationships: {}
  knowledge_by_participant: {}
  latest_event_and_immediate_reactions: {}
  next_opportunity_and_expiry: {}
  plausible_options_and_interventions: []
  conditions_for_escalation_or_relief: []
  resolution_or_disappearance_conditions: []
  short_and_long_term_consequences_so_far: []
  effects_on_others_and_linked_threads: []
  dormant_reactivation_condition: null
deviation:
  id_date_chapter_and_baseline_entry: {}
  last_shared_moment: null
  changed_fact_cause_and_actor: null
  witnesses_sources_and_later_recipients: []
  original_prerequisite_and_remaining_slack: null
  actual_effect_on_timing_participants_outcome: {}
  downstream_dependencies_and_next_checks: []
  unaffected_events_and_rejoining_conditions: []
  permanent_consequences: []
decision:
  stable_key_and_table_version: {}
  eligible_ordered_options_and_adjustments: []
  result_and_basis: null
  ticket_if_executed: null
  repair_of_and_reason_if_any: null
```

For compact saves, store a single shared default for ordinary abilities, timetable and table version. Write every exception explicitly. Keep an event once and reference it from relevant people. Preserve exact quoted words where a promise, denial or disclosure turns on wording.

<a id="runtime"></a>

## 29. Initialization and runtime instructions

### Requests the player can use

The following are examples of future instructions. They have no effect when read as part of this guide.

| Player request | Narrator action |
|---|---|
| “Review the generator.” | Explain or check it. No seed, roster or elapsed time. |
| “Initialize Class 1-4 with AUTO. Keep the story paused.” | Check for an existing run, apply sections 05–16 and validate. Stop before narration. Give a brief setup receipt without disclosing private hooks. |
| “Initialize a new, separate run with seed ‘spring-window’. Keep it paused.” | Use the quoted text as the new seed. Give the run its own identity. Preserve any other continuity. |
| “Show the public class list.” | If initialized, show only information available through that register or the requested viewpoint. Otherwise explain that it is pending. |
| “Show the full author roster.” | If initialized, provide the private roster out of story. The disclosure changes no character's knowledge. |
| “Begin play in Class 1-4.” | Use the supplied starting conditions. If authorized under ON_FIRST_USE, initialize once. Preserve unresolved player facts, then narrate from the agreed opening. |
| “Continue.” | Resume established play with the current mode, latest stopping point and pending action. While paused for preparation, require a clear request to return to play. |
| “Save the current state.” | Pause at the exact boundary, include section 28 records and all play since the previous checkpoint. No extra review interval passes. |

### First-use procedure

```text
If the request is inspection, testing or editing, keep the world unchanged.
If the request is a save, serialize the established state at its present boundary.
If a run exists, restore its committed facts before considering initialization.
If a prior run is expected but missing, recover it before replacing any facts.
If a fresh initialization is authorized, resolve settings and fix the roster count.
Build the population, staff, room, relationships, routines and open circumstances.
Validate before committing the first snapshot. Keep the master file unchanged.
If setup alone was requested, remain paused. Otherwise use the agreed opening.
```

### One turn of play

1. Read the player's actual input. Separate speech, thought, action, conditions, mode and out-of-story directions. Identify the earliest unresolved decision.
2. Restore who is present, approaching and reachable, the clock, property, injuries and the last thing each relevant person learned.
3. Check the corresponding calendar window and pending commitments. Run only the time that can safely elapse. Settle due events once, independent events in parallel and optional developments last.
4. Resolve the supplied action. Let the addressed person answer or evade before another person takes over. Choose details and thoughts that belong to the viewpoint.
5. Update the private state for actual changes. If a pending choice belongs to Aurora, end on the relevant action or words. Otherwise follow the active mode's scope.
6. Set the cursor precisely. A future save must distinguish a question asked from a question answered, an invitation sent from an invitation received and an intention from a completed act.

**Smallest useful working context.** On an ordinary turn load the header and handoff, current room or destination, people in reach, relevant relationship and claim records, due threads, the calendar interval and any affected divergence. Retrieve another record before using a detail from it. The complete class remains in the save. A quiet student is never recreated from the working subset.

<a id="checks"></a>

## 30. Consistency checks and failure prevention

Before accepting a setup, scene transition or save, test the relevant rows below. Repair only the unsupported part and retain established history. If a necessary choice belongs to the player, leave it open.

| Test | Passing result |
|---|---|
| Read-only inspection | No resolved AUTO, classroom, future incident or story time appears. |
| Class arithmetic | Enrolled people plus any provisional capacity reconcile with the opening target or a documented later change. Teachers and absent visitors never fill student slots. |
| Identity | No duplicate stable ID, accidental canon replacement, unexplained rename or two occupants assigned the same desk at the same instant. |
| Unresolved Aurora | No generated pronoun, age, background, enrollment, attendance, friendship, accepted duty or chosen seat is assigned to Aurora. Preserve supplied facts. |
| Rare outcomes | Five class-wide considerations at most once each. A class with no unusual individual passes. |
| Empty or small pool | No forced candidate, division by zero or endless reroll. Single viable outcomes need no invented ticket. |
| Opening week | No automatic election result, future transfer, public reputation or knowledge from a later chapter. |
| Time and costs | Each person can actually travel, pay, attend and return. A recurring appointment conflicts with overlapping plans until resolved. |
| Ordinary week | Zero new threads is valid. The whole classroom shares the weekly slot limit. A week revisited from another viewpoint adds no draws. |
| Rumor | A reported result does not confer the method, private motive, unseen injuries or exact words. A correction has a route. |
| Pending invitation | Stop before Aurora accepts, refuses, ignores or departs. The save retains the invitation and who is waiting. |
| Flashback | Returning leaves the main clock, pending choice and weekly slot count unchanged. |
| Causal change | A delay within available slack leaves the timetable intact. A lost prerequisite changes only dependent activity. |
| Durable save | Reload with AUTO restores the accepted seed and people. Reloading twice leaves the same balances, relationships, injuries and clock. |
| Distinct lives | Remove Aurora from the proposed development. At least one person still wants something and has a plausible next step. A direct response to Aurora's actual action is exempt. |
| Player-facing prose | No stat dump, future hook list, procedural commentary or unrequested author knowledge enters the scene. |

<a id="sources"></a>

### Sources and limits

This is a fictional generation guide. The source links below document the setting and the boundaries of what is known. All invented weights, ranges, sample clocks, opportunities, NPC behaviors and hypothetical incidents are design choices. They do not measure Korean students or predict an individual's behavior.

| Key | Reference | Use and limitation |
|---|---|---|
| S1 | [Korean government education indicators, students per class](https://www.index.go.kr/unity/potal/eNara/sub/showStblGams3.do?freq=Y&idx_cd=F0090&period=N&stts_cd=F009001) | High-school total, 2022 column. A national average provides scale only. Eunjang's actual class size is unspecified. |
| S2 | [Korean government spring-term briefing](https://www.korea.kr/briefing/policyBriefingView.do?newsId=156495792) · [Project calendar](wh_estimated_world_timeline_2022.md) | March 2 opening context. Exact webtoon dates throughout the project are estimates. |
| S3 | [Original comic on WEBTOON](https://www.webtoons.com/en/action/weakhero/list?title_no=1726) · [Korean secondary overview](https://www.namu.moe/w/약한영웅) · [Character directory](https://namu.moe/w/약한영웅/등장인물) · [Project evidence limits](https://github.com/Blue-Cheesecake/NovelsContext/blob/main/WeakHero/Canon/characters/evidence.md) | Original continuity, depicted cohorts and room assignments. Secondary compilations can disagree. No admissions policy inferred as fact. |
| S4 | [School year](https://github.com/Blue-Cheesecake/NovelsContext/blob/main/WeakHero/Canon/daily_life/index.md) · [Households, travel and phones](https://github.com/Blue-Cheesecake/NovelsContext/blob/main/WeakHero/Canon/daily_life/city.md) · [Dated source register](https://github.com/Blue-Cheesecake/NovelsContext/blob/main/WeakHero/Canon/daily_life/sources.md) | See KR1–9 for age and school day, KR13 for phones, KR18–20 for meals and tutoring, KR26 for fares and KR74 for Chuseok. Separate later policy from 2022 practice. |
| S5 | [School influence](https://github.com/Blue-Cheesecake/NovelsContext/blob/main/WeakHero/Canon/01_world_baseline.md) · [Character studies](https://github.com/Blue-Cheesecake/NovelsContext/blob/main/WeakHero/Canon/characters/dossiers.md) · [Language](https://github.com/Blue-Cheesecake/NovelsContext/blob/main/WeakHero/Canon/glossary.md) | Authority, friendship, voice, changing knowledge and the limits of Shuttle Patch. |
| S6 | [Locations](https://github.com/Blue-Cheesecake/NovelsContext/blob/main/WeakHero/Canon/locations/index.md) · [Journey estimates](https://github.com/Blue-Cheesecake/NovelsContext/blob/main/WeakHero/Canon/locations/journeys.md) · [Physical limits](https://github.com/Blue-Cheesecake/NovelsContext/blob/main/WeakHero/Canon/encounters/index.md) · [Causal changes](https://github.com/Blue-Cheesecake/NovelsContext/blob/main/WeakHero/Canon/branch_effects.md) | Check access, travel, individual capacity and downstream consequences at the relevant moment. |

**End of reusable guide.** Until a separate request authorizes initialization or fresh play, the class remains ungenerated and the story stays paused.
