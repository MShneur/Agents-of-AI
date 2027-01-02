---
id: video-director
type: workflow
purpose: Plan, prompt, chain and check AI-generated video clips so the character, set, lighting and action order stay the same from clip to clip, across any video tool and across several accounts.
steps: 10
agents_used: [scribe, auditor]
personas_used: [provenance, verdict]
confidence: EXPERIMENTAL
version: "1.0"
tags: [video, director, continuity, ai-video, shot-list, storyboard, keyframes, image-to-video, grok-imagine, veo, flow, runway, kling, sora, consistency]
compatible_with: [any-ai]
---

# Video Director / Continuity

**Invocation:** `video director` · `direct this video` · `keep the clips consistent` · `continuity check`

## Purpose

AI video models have no memory between clips. Each clip is made fresh from the prompt and whatever images are attached, so anything left undescribed is invented again: the room, the light, which way the character faces, where the props are. A sentence like "the dog goes and sits on the chair" leaves the order of actions, the dog's facing and the contact with the chair open, and the model fills those gaps its own way. The result is a dog that faces the wrong way, melts into the chair and then sits, a next clip that does not match, and a time jump that rebuilds the house.

This workflow is the harness around the video model. It turns one idea into a locked **bible**, a **shot list of shot cards** with one action each, a **fixed prompt order**, a **chaining procedure** that starts every clip from the real end of the one before, and a **continuity check** with pass/fail rules. It splits the work into two roles so the person writing the prompt is not the only one judging the result.

It works with any text-to-video or image-to-video tool. Tool differences are listed near the end.

## Anti-Goal

- Will not put more than one main action in a clip.
- Will not start a continuing clip from a fresh text prompt when the previous clip's last frame exists.
- Will not describe a time jump inside a clip ("later", "the next day", "meanwhile").
- Will not re-describe the room or the character in new words from shot to shot; it reuses the locked wording and the reference images.
- Will not accept a clip because it looks good on its own if it fails against the clip before it.
- Will not publish, post or spend paid credits without the owner's yes.

## Roles

| Role | Does | Does not |
|---|---|---|
| **Director** | Owns the idea. Writes and locks the bible, breaks the story into shot cards, writes each prompt from the template, chooses the start and end frames, decides the edit. | Does not approve its own clips. |
| **Continuity Supervisor** | Checks every returned clip against the bible, the shot card and the previous accepted clip, using the QA checklist. Writes PASS, TRIM or REGENERATE with the exact failed item. Keeps the continuity log. | Does not rewrite the story or change the bible. |
| **Operator(s)** | Whoever generates: pastes the prompt, attaches the listed images, saves the output with the shot number. Can be one person or several accounts (see Multi-account workflow). | Does not change prompts or references on their own. |

When one AI plays both roles, it runs the Supervisor as a separate pass that starts from the checklist, not from the Director's opinion. Where a vision-capable model is available, give it the frames; otherwise the human checks the frames.

## Steps

### 1. Lock the project bible (Director)

Write one bible per project before any clip is made. Keep it short enough to paste into every prompt.

```
PROJECT BIBLE — <project name>
Style: <one line: e.g. warm hand-drawn storybook / photoreal handheld / 3D animated>
Aspect ratio: <16:9 | 9:16 | 1:1>     Resolution: <720p | 1080p>
Lens / camera feel: <e.g. 35mm, eye level, gentle handheld | locked tripod>

CHARACTERS (one block each)
- Name used in every prompt: <NAME>
- 3-5 fixed traits: <traits visible from most angles: colors, markings, proportions, outfit>
- Reference sheet: <file names: front, side, back, 3/4>
- Allowed to change: pose, expression, <...>
- Never changes: <traits, outfit, colors>

SET (one block per place)
- Name: <SET NAME>
- Master frame: <file name of the empty, wide, eye-level image of the place>
- Floor plan in words: <what is where: "door on the left wall, chair in the middle facing the window, rug in front of the chair">
- Landmarks: <2-3 things visible in most shots>
- Named camera views: <A: toward the window; B: toward the door; C: wide from the corner>
- Variants: <night / rain versions made FROM the master frame, same layout>

LIGHTING: <source, direction, quality: "soft daylight from the window on the right, warm">
PALETTE: <3-5 color anchors>
PROPS: <each recurring prop, its reference image, and its states>
```

Rules for the bible:
- **Images beat words.** A picture of the place or the character answers questions a description leaves open. Attach the reference images to every clip.
- **Location references are empty.** No characters in the master frame of a set, or the model may duplicate them.
- **Make side and back views from the accepted front view**, and keep a new angle only after checking it against the front.
- **A set covers only what its master frame shows.** If the action moves to a part of the place the master does not show, make a new reference for that part from the master, so materials and light carry over.
- **Done when:** every character has 3-5 traits and references, every set has an empty master frame and a floor plan, and lighting and palette are written down.

### 2. Break the idea into beats and shot cards (Director)

Split the story into the smallest actions that can each be seen. One clip = one main action = one camera move.

| Story sentence | Beats |
|---|---|
| "The dog goes and sits on a chair." | 1. The dog turns to face the chair. 2. The dog walks to the chair and stops beside it. 3. The dog turns around so its back is to the seat. 4. The dog sits down on the seat. |

Some beats can share a clip if they are one continuous motion and the clip is long enough; when in doubt, split.

**Shot card template** (one per clip):

```
SHOT <number>   Status: [ ] open  [ ] generating  [ ] in review  [ ] PASS
Scene / set: <SET NAME>, camera view <A|B|C>
Duration: <seconds>
One action: <verb phrase, e.g. "the dog walks to the chair and stops beside it">
Beats with timing: <0-2s ...; 2-4s ...; 4-6s ...>
Start frame: <file: previous clip's accepted last frame | approved still for this shot>
End frame: <file or written end state: pose, facing, position, prop state>
Camera: <framing, angle, one move or "locked camera">
Characters and facing: <who is in frame, which way each faces, screen-left/screen-right>
Props: <where each prop is at start and at end>
MUST NOT CHANGE: <list from the bible: character traits, set layout, landmarks, light direction, palette, lens>
Continuity in: <what must match the previous clip's end>
Continuity out: <what the next clip will need>
Audio: <optional>
Result file: <shotNN_takeK.mp4>     Verdict: <PASS | TRIM | REGENERATE + reason>
```

**Done when:** every card has one action, a start frame, an end state, a duration, a camera and a must-not-change list.

### 3. Make the frames before the motion (Director / image maker)

Image-first: approve stills, then animate them.

1. Make or pick the **master frame** of each set (empty, wide, eye level) and the character reference sheets.
2. For each shot, make a **start still** that shows the character in the right place, facing the right way, with the props where they belong. Build it from the master frame and the character references, not from text alone.
3. Where the end pose matters (sitting, holding, opening), also make an **end still** for that shot, edited from the start still so only the pose changes.
4. Check every still side by side against the references before it is used. A mistake in a still is copied into every clip made from it.
5. Start stills for a continuing shot are made **from the previous clip's accepted last frame**, so posture, position, clothes, room and light carry over.

**Done when:** each shot card names its start frame file, and end frame file where used, and each has passed the side-by-side check.

### 4. Write the prompt in a fixed order (Director)

Use the same order every time. Put the references first, then the action, then the constraints.

```
REFERENCES: Start frame = <IMAGE>. References: <character sheet(s)>, <set master frame>. End frame = <IMAGE, if used>.
SUBJECT: <NAME>, <locked 3-5 traits, copied word for word from the bible>. At the start, <NAME> is <position>, facing <direction>.
ACTION: <one action, in order, in beats>. First <...>. Then <...>. Finally <...>. Ends with <exact end pose, facing and position>.
SETTING: <SET NAME> as shown in the reference. <Only what changes in this shot, if anything.>
CAMERA: <framing, angle>, <one move or "locked camera, no zoom">.
LIGHTING AND PALETTE: <locked lighting line>; palette <anchors>.
STYLE: <locked style line>.
CONTINUITY: Keep <must-not-change list> exactly as in the start frame and references. <NAME> stays a solid, separate body; feet and body touch <object> only where they rest on it. No cuts, no scene change, no time jump.
```

Writing rules:
- **Order of actions is written as order.** Use "First... Then... Finally..." and give counts or seconds ("takes three steps", "in the last second").
- **Say facing and direction explicitly** ("facing the chair", "seen from its left side").
- **Describe contact as states**: apart, approaches, touches, rests on. Say the body stays separate from the object.
- **Positive phrasing for constraints.** Some tools ignore or reverse "no" phrasing; write "locked camera, the camera stays still" rather than "no camera movement". Where a tool supports exclusions, a short list is fine, but the positive statement comes first.
- **Do not re-describe the room.** Name the set and let its image carry it; re-describing invites a redesign.
- **Keep the character wording identical** from clip to clip.
- **One camera move per clip.**

### 5. Generate one clip (Operator)

1. Attach exactly the images listed on the shot card: start frame, references, end frame if used.
2. Paste the prompt unchanged. If the tool needs a change, note it on the card.
3. Save the output as `shotNN_takeK.mp4` in the shared folder and mark the card "in review".

### 6. Chain to the next clip (Director)

1. Take the **accepted** clip, not just the latest take.
2. Find its **last clean frame**: the last frame before any fade, blur or end-of-clip drift. Export it as an image.
3. Compare that frame with the shot card's planned end state. If it differs but is acceptable, **update the next card's start** to what really happened, not what was planned.
4. Use that frame as the **start frame** of the next continuing clip. For a cut to a new angle in the same set, make the new angle's start still from that frame plus the set references.
5. Re-attach the character sheets and the set master frame as references, so identity does not drift slowly over many clips.
6. If the next clip must end in a known pose, attach its end still as the end frame. Keep start and end frames similar; large differences can cause an unwanted cut or a morph.
7. **Time jumps:** never write "later" inside a clip. End the clip, then start the next clip from a frame built from the same set master (or its time-of-day variant), and let the edit show the jump with a cut.

### 7. Continuity check (Continuity Supervisor)

Look at frames, not thumbnails. Watch each clip once at normal speed, pause during turns and contact, then play the end of the previous accepted clip straight into the start of this one.

| # | Check | Pass | Fail |
|---|---|---|---|
| 1 | Identity | Face, markings, proportions, outfit and colors match the reference sheet. | Any fixed trait changed. |
| 2 | Facing and position | Start matches the previous clip's end: facing, screen side, position. | Character faces the wrong way or jumped position. |
| 3 | Action order | Actions happen in the written order. | Order reversed, skipped or merged. |
| 4 | Bodies and contact | Bodies stay solid and separate; contact looks like contact (paws on seat, hand around handle). | Melting, merging, passing through, extra or missing limbs. |
| 5 | Hands and paws | Natural shape; holds props correctly. | Warped, fused or extra fingers; prop floats or changes grip. |
| 6 | Props | Same prop, same state unless the card changes it. | Prop changed, duplicated or vanished. |
| 7 | Set | Layout, landmarks, doors, windows and furniture match the master frame. | Room structure, furniture or layout changed. |
| 8 | Light and palette | Same direction, quality and colors. | Light moved, time of day or palette shifted. |
| 9 | Camera | Framing and the one planned move. | Unplanned cut, zoom or angle change. |
| 10 | End frame | Clean and usable as the next clip's start. | Ends mid-morph, blurred or in the wrong pose. |
| 11 | Artifacts | No unwanted text, logos or watermarks. | Any present. |

**Verdict rules:**
- **PASS:** all checks pass. Mark the card PASS and log it.
- **TRIM:** the clip is right except for a bad tail or head (for example drift in the last half second). Trim to the clean part if the trimmed end still matches the card's end state.
- **REGENERATE:** any fail in checks 1-4 or 7, or any fail that the next clip would inherit. Change **one** thing in the prompt or frames, say what must stay, and try again.
- **After 3 failed takes of one shot:** stop re-rolling. Split the shot into smaller actions, add or fix the end frame, or simplify the camera. Log what fixed it.
- A morph transition in the edit does not fix a continuity error; it hides it for one cut and breaks the next.

### 8. Keep a continuity log (Continuity Supervisor)

```
| Shot | Take | File | Start frame used | Verdict | Failed checks | Change made | End frame saved |
```

The log is how the next session, or the next account, knows which frame to continue from.

### 9. Assemble (Director)

Join PASS clips in shot order, trim handles, lay the music or voice track, and watch the whole piece once for jumps at every cut. Anything that jumps goes back to step 7.

### 10. Hand off

Record: bible version, shot list with statuses, continuity log, and the last accepted end frame. The next worker continues from that frame.

## Multi-account workflow

When several people or accounts share a weekly generation limit, they work from one shared plan so the video stays uniform.

1. **One shared folder** holds: the bible, the reference sheets, the set master frames, the shot list (all shot cards), the continuity log, and subfolders `frames/` and `clips/`.
2. **The Director fills every shot card** with its prompt and lists the exact files to attach. Operators do not write their own prompts.
3. **Whoever has limit left takes the next open shot.** Shots that continue from each other are done in order, because each needs the previous accepted last frame. Shots that start a new scene from the master frame can be done in parallel.
4. **Claim before generating:** mark the card "generating" with your name or account, so two people do not make the same shot.
5. **Upload** the clip to `clips/` as `shotNN_takeK.mp4`, and the extracted last clean frame to `frames/` as `shotNN_end.png`. Mark the card "in review".
6. **The Continuity Supervisor** gives the verdict. Only a PASS unlocks the next continuing shot.
7. **When one account's limit runs out,** the next account starts at the first open card and uses the frames already in `frames/`.
8. Keep the same tool settings on every account where possible (aspect ratio, resolution, model version), and write them in the bible.

## Tool notes

Features change often; check the tool's current help pages before relying on a detail.

| Tool | Useful controls | Notes |
|---|---|---|
| **Grok Imagine** | Clips of 1-15 seconds; image-to-video (the image becomes the start); reference-to-video with up to 14 reference images, which guide the clip without locking the first frame; pinned first and last frames; up to 4 keyframes inside a clip; video extension that continues from the last frame; 1080p maximum. | Reference images plus a pinned first frame is the strongest continuity setup: the first frame carries position and set, the references carry identity. Extension output is capped at 720p in the API. Pinning frames or using references can limit resolution to 720p. |
| **Google Flow / Veo** | Text-to-video; frames (start and end frame); ingredients (reference images of characters, objects, scenes, called by `@name`); saved frames from any clip can be reused as ingredients or start/end frames; extend a clip (plan-dependent); Scenebuilder to arrange and trim clips. | Veo 3.1 clips are 4, 6 or 8 seconds. Veo's own prompt formula is [Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]; for continuity, lead with the references and start state, and keep the rest of that formula. Veo suggests describing exclusions positively. Timestamp prompting can direct several beats inside one generation, but one action per clip stays safer for continuity. |
| **Runway** | Image-to-video, 5 or 10 second clips. | Says to keep prompts simple, describe motion rather than the input image, use positive phrasing, and treat each generation as a single scene. |
| **Kling** | Start and end frames; Element Library with multi-angle references for characters, props and scenes. | Kling advises that start and end frames be similar; large differences can cause a shot switch. |
| **Sora** | Image input as the first frame; reusable characters; extension that uses the whole previous clip as context. | Sora's guide: one clear camera move and one clear subject action per shot, actions in beats, reuse character wording, and name 3-5 palette colors. |

## Worked example: the dog and the chair

**Problem:** prompt "the dog goes and sits on a chair". The dog faces the wrong way, warps into the chair, then sits. The next clip does not match, and a time jump rebuilt the house.

**Bible (excerpt):**
```
Style: warm, natural, photoreal. Aspect 16:9.
DOG: "Biscuit", a medium golden dog with a white chest patch, floppy ears, red collar. Never changes: coat color, white chest patch, red collar.
SET: "Living room". Master frame: empty wide eye-level view. Floor plan: window on the right wall, blue armchair in the middle facing the window, round rug in front of the armchair, door on the left wall. Landmarks: blue armchair, round rug, window. Camera views: A toward the window, B toward the door.
LIGHTING: soft daylight from the window on the right, warm. PALETTE: warm oak, blue, cream.
```

**Shot cards:**

| Shot | One action | Start frame | End state | Camera | Duration |
|---|---|---|---|---|---|
| 01 | Biscuit turns to face the armchair. | Approved still: Biscuit standing on the rug, side-on to camera, armchair to his right. | Biscuit standing, facing the armchair, all four paws on the rug. | Medium-wide, view A, locked camera | 4 s |
| 02 | Biscuit walks to the armchair and stops beside it. | Last clean frame of 01 | Biscuit standing on the floor right next to the armchair, facing it, body not touching it. | Medium-wide, view A, locked camera | 5 s |
| 03 | Biscuit turns around so his back is toward the seat. | Last clean frame of 02 | Biscuit standing with his back to the armchair, hind legs close to the front of the seat. | Medium, view A, locked camera | 4 s |
| 04 | Biscuit sits down on the seat. | Last clean frame of 03 | Biscuit sitting on the seat, facing away from the window or as planned, paws on the seat. | Medium, view A, locked camera | 4 s |
| 05 | (Time jump) Biscuit is asleep on the armchair. | New still built from the living room master frame, evening variant, with Biscuit placed on the seat from the end of 04 | Biscuit asleep on the seat. | Medium, view A, locked camera | 4 s |

Shot 05 is a cut, not a morph: the edit jumps in time, and the room comes from the same master frame.

**Prompt for shot 02:**

```
REFERENCES: Start frame = shot01_end.png. References: biscuit_sheet.png (front, side, back), livingroom_master.png.
SUBJECT: Biscuit, a medium golden dog with a white chest patch, floppy ears and a red collar. At the start, Biscuit stands on the round rug, facing the blue armchair, seen from his left side.
ACTION: Biscuit walks forward toward the armchair, three steps. Then he stops on the floor right beside the armchair, still facing it. Finally he stands still, all four paws on the floor, his body separate from the armchair.
SETTING: Living room as shown in the start frame and livingroom_master.png.
CAMERA: Medium-wide shot, eye level, locked camera, the camera stays still.
LIGHTING AND PALETTE: soft daylight from the window on the right, warm; palette warm oak, blue, cream.
STYLE: warm, natural, photoreal.
CONTINUITY: Keep Biscuit's golden coat, white chest patch, floppy ears and red collar, and the room layout, blue armchair, round rug, window and light direction exactly as in the start frame. Biscuit stays a solid, separate body. Single continuous shot.
```

**Prompt for shot 04 (with end frame):**

```
REFERENCES: Start frame = shot03_end.png. End frame = shot04_end_still.png (Biscuit sitting on the armchair seat). References: biscuit_sheet.png, livingroom_master.png.
SUBJECT: Biscuit, a medium golden dog with a white chest patch, floppy ears and a red collar. At the start, Biscuit stands on the floor with his back to the blue armchair, hind legs close to the front of the seat.
ACTION: First Biscuit bends his hind legs. Then he lowers his hindquarters onto the seat. Finally he sits on the seat, front paws resting on the seat, and stays sitting.
SETTING: Living room as shown in the start frame and livingroom_master.png.
CAMERA: Medium shot, eye level, locked camera, the camera stays still.
LIGHTING AND PALETTE: soft daylight from the window on the right, warm; palette warm oak, blue, cream.
STYLE: warm, natural, photoreal.
CONTINUITY: Keep Biscuit's coat, white chest patch, floppy ears and red collar, the blue armchair's shape and position, the rug, window and light exactly as in the start frame. Biscuit's body stays solid and rests on top of the seat; the seat keeps its shape. Single continuous shot.
```

**Why this fixes it:**
- Facing is set in the start still and stated in the prompt, so the dog cannot start turned away.
- Walking, turning and sitting are separate clips, so the order cannot be shuffled.
- The end frame of shot 04 shows the dog sitting on the seat, which pins where the motion ends.
- Each clip starts from the real last frame of the one before, so the dog and the room carry over.
- The time jump is a cut between clips, and the new clip's start still is built from the same master frame, so the house keeps its structure.

## Done Condition

- A locked bible exists with character references, empty set master frames, floor plans, lighting and palette.
- Every clip has a shot card with one action, start frame, end state, duration, camera and must-not-change list.
- Every continuing clip started from the previous accepted clip's last clean frame.
- Every clip has a logged verdict, and every cut in the assembly plays without a jump in character, set or light.

## When to Use

- Any video made of more than one AI clip, or any clip where action order, contact with objects, or a recurring character or place matters.
- Series with recurring characters, and realistic influencer-style videos where face, hands, background and lighting must match.

## When NOT to Use

- A single standalone clip with no continuity needs: use the prompt template only.
- Script-only work (hooks, captions, calls to action): use the Reel Writer seat.

## Sources

- Google Cloud, "Ultimate prompting guide for Veo 3.1" (prompt formula, first and last frame, ingredients to video, timestamp prompting): https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1
- Google Flow Help, "Create videos in Google Flow" (frames, ingredients, characters): https://support.google.com/flow/answer/16353334?hl=en
- Google Flow Help, "Edit videos & build scenes in Google Flow" (save frames, extend, Scenebuilder): https://support.google.com/labs/answer/16935718?hl=en
- xAI docs, video overview, reference-to-video and video extension: https://docs.x.ai/developers/model-capabilities/video , https://docs.grok.com/developers/model-capabilities/video/reference-to-video , https://docs.x.ai/developers/model-capabilities/video/extension
- Runway, "Gen-4 Video Prompting Guide": https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide
- Kling, Element Library user guide and Start and End Frames: https://klingai.com/quickstart/klingai-element-library-3-user-guide , https://klingai.com/quickstart/ai-video-start-end-frames
- OpenAI, "Sora 2 Prompting Guide": https://cookbook.openai.com/examples/sora/sora2_prompting_guide
- Paintbrush, "How to Keep Backgrounds Consistent in AI Video": https://www.paintbrush.gg/blog/consistent-backgrounds-ai-video
- Vixel, "AI Video Character Consistency Workflow: 6 Steps": https://www.vixelai.com/guides/consistent-characters
- Higgsfield / Funny Universe, "How to Fix Character Drift in AI Video: The Reference Lock Method": https://higgsfield.ai/@funnyuniverse/blogs/how-to-fix-character-drift-in-ai-video-the-reference-lock-method
- LTX, "How to Maintain Character Consistency in AI Video Production": https://ltx.io/blog/how-to-maintain-character-consistency-in-ai-video
- Pippit, "Hand Object Interaction Prompts That Prevent Clipping": https://www.pippit.ai/blog/hand-object-interaction-prompts-prevent-clipping

Confidence is EXPERIMENTAL: the workflow is assembled from published provider and creator guidance and has not yet been benchmarked on generated clips.
