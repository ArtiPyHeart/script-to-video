# Stage 2: Asset Bible

- **Document Version**: `v1.2 (Gate 2 Complete — Core Characters Registered as Kling Elements)`
- **Visual Standard**: Modern realistic cinema photography, natural practical lighting, authentic contemporary Chinese urban and small-city textures (`3:4` half-body character turnarounds; `16:9` widescreen environments and props).
- **Status**: All **7 master reference assets** were generated via `magpie-image` (`codex/gpt-image-2`), verified via visual QC, saved to `assets/`, and all 3 recurring characters were registered as Kling Elements across Account #1 and Account #2 (Element creation costs `0` Kling credits).

---

## 1. Core Character Assets (Registered Kling Elements)

### 1.1 `CHAR_XIAOLIN` — Jackie Ma / Xiaolin (Protagonist)
- **Narrative Role**: Elite "985" university automation graduate; appears in >90% of film shots.
- **Immutable Identity Lock**:
  - 22–23-year-old Chinese male, ~175cm tall, slim build, oval face, clean features with subtle signs of fatigue (light under-eye shadows), **no glasses** (essential for subtle eye-expression close-ups), slightly messy natural short black hair, clean-shaven.
- **Wardrobe States**:
  - **`S1_INTERVIEW` (Senior Year & Interviews)**: Light slate-blue cotton Oxford long-sleeve shirt (one top button undone, sleeves occasionally rolled) over a plain white crewneck tee, charcoal casual trousers, worn white sneakers, black rectangular laptop backpack.
  - **`S2_DAILY` (At Home & Pretend-to-Work Office)**: Dark charcoal zip-up hoodie (or minimalist dark navy casual jacket) over a plain white crewneck tee, dark jeans, carrying the same black rectangular laptop backpack (preserved throughout as a visual motif of carrying expectations).
- **Forbidden Drift**: No K-pop idol styling, no heavy hair gel, no unprompted glasses, and no formal business suit.
- **Reference Files & Kling Element IDs**:
  - `ref_image_s1`: [char_xiaolin_s1_front.png](../assets/char_xiaolin_s1_front.png) (`1024x1536`, QC `passed` — no glasses, subtle tired gaze, slate-blue shirt + white tee + black backpack)
  - `ref_image_s2`: [char_xiaolin_s2_daily.png](../assets/char_xiaolin_s2_daily.png) (`1024x1536`, QC `passed` — consistent face/hair/backpack from S1, dark charcoal zip hoodie + dark jeans)
  - `kling_element_id`: Account #1 `328287420204216`; Account #2 `328419592255775` (both registered using `s1` + `s2`)

### 1.2 `CHAR_DAD` — Jackie's Father
- **Narrative Role**: Ordinary father in his early 50s from a third-tier/county city; appears in Act 4 dining-table scene handing over the civil service prep book.
- **Immutable Identity Lock**:
  - 52-year-old middle-aged Chinese man, short crew cut with slight silvering at the temples, earnest weathered features, natural crow's-feet lines, no glasses.
- **Wardrobe State**: Dark navy stand-collar casual zip jacket worn over a light grey cotton polo shirt.
- **Voice Profile**: Calm, low-pitched, restrained middle-aged male tone.
- **Reference File & Kling Element ID**:
  - `ref_image`: [char_dad.png](../assets/char_dad.png) (`1024x1536`, QC `passed` — crew cut with silver temples, dark navy jacket + light grey polo, authentic lived-in texture)
  - `kling_element_id`: Account #2 `328419594257020` (registered, `taskTraceId: 01a244a5-bc9f-76c7-a5b8-b2ee2bc17790`)

### 1.3 `CHAR_MOM` — Jackie's Mother
- **Narrative Role**: 50-year-old Chinese mother; appears in Act 1 notification photo, Act 3 morning departure, and Act 3 dining-table twist (plus family chat framing).
- **Immutable Identity Lock**:
  - 50-year-old middle-aged Chinese woman, chin-length slightly voluminous black bob hair, warm round face, caring eyes with subtle everyday worry between the brows.
- **Wardrobe State**: Beige-apricot (or soft heather) knit home cardigan over a plain cotton crewneck top.
- **Voice Profile**: Warm, expressive, slightly brisk middle-aged female voice (used in `SH12` native English dialogue).
- **Reference File & Kling Element ID**:
  - `ref_image`: [char_mom.png](../assets/char_mom.png) (`1024x1536`, QC `passed` — chin-length hair, beige knit cardigan, caring yet slightly anxious expression)
  - `kling_element_id`: Account #1 `328414787208267`; Account #2 `328419595225559` (both registered)

---

## 2. Single-Scene Supporting Characters (Keyframe-Controlled, No Element Slot Needed)

> These roles appear in single-scene shot packages and are anchored directly in Stage 4 start keyframes generated via `magpie-image`, conserving Element slots and avoiding cross-character bleed.

| Asset ID | Role | Appearance & Wardrobe Baseline | Scene |
| :--- | :--- | :--- | :--- |
| `CHAR_HR` / Booth Recruiter | Company Representative | Late-20s/early-30s poised representative in clean black/charcoal blazer over white top, polite yet guarded expression | Act 2 — Job Fair (`SH07`) |
| `CHAR_BOSS` | Factory Owner | 45–48-year-old middle-aged male factory owner, slightly stocky, dark grey workwear jacket over polo shirt, pragmatic anxious expression beside crated equipment | Act 2 — Factory Visit (`SH08`, `SH09`) |
| `CHAR_INTERVIEWER` | Tech Supervisor | ~35-year-old senior technical lead in dark/plaid button-up shirt, brisk manner *(consolidated into the two-company job-fair + factory arc in final v2/v3 storyboard)* | Act 2 (early outline) |
| `CHAR_RECEPTIONIST` | Pretend-to-Work Receptionist | 24–26-year-old young woman in tailored cream/light-grey blazer vest seated behind a minimalist white reception counter, polite professional expression | Act 3 (`SH13`, `SH14`) & Act 4 (`SH15-b`, `SH16`) |

---

## 3. Core Recurring Environments (`LOC_*`)

| Asset ID | Location Name | Spatial Layout & Lighting Standard | Scenes |
| :--- | :--- | :--- | :--- |
| `LOC_DINING_ROOM` | Apartment Family Dining Room | Lived-in 1990s–2000s third-tier Chinese residential dining room; warm ceiling light illuminating a modest dark-wood dining table, everyday dishes, white porcelain bowls/chopsticks, pale beige walls with wall calendar or corner fan | Act 1 (`SH02-a`), Act 3 (`SH11`, `SH12`) & Act 4 (`SH15-a`) |
| `LOC_FAKE_OFFICE` | Pretend-to-Work Shared Office & Reception | Minimalist cool-white / neutral-grey micro-coworking space: clean white reception counter, neat light-wood shared desks with laptops/monitors, scattered young people typing quietly, cool city daylight outside — outwardly polished yet subtly hollow | Act 3 (`SH13`, `SH14`) & Act 4 (`SH15-b`, `SH16`) |
| `LOC_BEDROOM_DESK` | Jackie's Nighttime Bedroom Desk | Modest bedroom corner; overhead light off, single warm desk lamp illuminating laptop screen and interview notes against dim apartment night background | Act 2 (`SH05-a`) |

---

## 4. Key Narrative Props (`PROP_*`)

| Asset ID | Prop Name | Visual Standard & Continuity Rule | Scenes |
| :--- | :--- | :--- | :--- |
| `PROP_BACKPACK` | Black Rectangular Laptop Backpack | Slightly worn matte-black nylon commuter backpack (unbranded), serving as the continuous visual anchor from campus arrival and job hunting to daily fake commutes and final exam prep | Act 1 (`SH01`), Act 2 (`SH08`), Act 3 (`SH11`) |
| `PROP_ROBOT_ARM` | Desktop / Compact 6-Axis Robotic Arm | Orange-and-black articulated industrial/lab 6-axis robotic arm used across the campus lab test (`SH04`), job-fair demo video (`SH06`, `SH07`), and unboxed factory crate (`SH08`, `SH09`) to unify all three industry beats visually | Act 1 (`SH04`) & Act 2 (`SH06`–`SH09`) |
| `PROP_XINGCE_BOOK` | Civil Service Exam Prep Book (*Administrative Aptitude Test*) | Thick classic white-blue-red civil service exam prep textbook (`assets/prop_xingce_book.png`) with crisp Chinese cover typography locked in advance by `magpie-image`, passed from Dad (`SH15-a`) to the final reception counter callback (`SH15-b`, `SH16`) | Act 4 (`SH15-a`, `SH15-b`, `SH16`) |

---

## 5. Stage 2 Master Asset Generation & Visual QC Record (`0` Kling Credits)

The following **7 master asset plates** were generated using **`magpie-image` (`codex/gpt-image-2`)** and saved under `assets/` before Stage 4 keyframe synthesis:

| # | File Path | Dimensions | Visual QC Result | Downstream Use |
| :---: | :--- | :---: | :--- | :--- |
| 1 | [char_xiaolin_s1_front.png](../assets/char_xiaolin_s1_front.png) | `1024x1536` | `passed` — authentic engineering graduate look, no glasses, zero stray text | Registered as `CHAR_XIAOLIN` primary look (Account #1 & #2) |
| 2 | [char_xiaolin_s2_daily.png](../assets/char_xiaolin_s2_daily.png) | `1024x1536` | `passed` — derived from S1 with consistent face & black backpack | Registered as `CHAR_XIAOLIN` daily look (Account #1 & #2) |
| 3 | [char_dad.png](../assets/char_dad.png) | `1024x1536` | `passed` — understated middle-aged father, accurate wardrobe & hair | Registered as `CHAR_DAD` (Account #2) |
| 4 | [char_mom.png](../assets/char_mom.png) | `1024x1536` | `passed` — warm, slightly worried middle-aged mother, accurate knitwear | Registered as `CHAR_MOM` (Account #1 & #2) |
| 5 | [loc_dining_room.png](../assets/loc_dining_room.png) | `1717x916` | `passed` — warm residential dining room plate with clean 15% bottom safe zone | Environment reference for `SH02-a`, `SH11`, `SH12`, `SH15-a` |
| 6 | [loc_fake_office.png](../assets/loc_fake_office.png) | `1774x887` | `passed` — cool minimalist reception & coworking plate, zero stray signage | Environment reference for `SH13`, `SH14`, `SH15-b`, `SH16` |
| 7 | [prop_xingce_book.png](../assets/prop_xingce_book.png) | `1672x941` | `passed` — crisp white-blue-red civil service exam prep cover with clean Chinese print | Prop reference for `SH15-a`, `SH15-b`, and `SH16` ending |
