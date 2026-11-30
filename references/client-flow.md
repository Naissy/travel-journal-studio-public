# Client-led choices, agent-led progress

## Default service

Default to “帮我安排”：recommend a provisional direction, explain one meaningful tradeoff, then advance authorized reversible work. Alternatives are “一起挑选” (compare consequential choices) and “我已有攻略” (extract, check, adapt). Infer the mode from the request; never make the mode selector an extra required question. Explicit planning-only requests still stop at a usable plan, not a website.

Do not end each stage with “要继续吗”. A status update should say what is decided, what remains uncertain, and the action you are taking next. Do not claim background continuation after ending the turn. If a required answer is pending, continue independent work and accurately state what depends on that answer.

## Intake: build a useful first response

Read provided context/bookings first. Maintain known facts, preferences, assumptions and unresolved decisions separately. Never ask an answered question again.

Collect missing information in one small batch, usually 1–3 questions:
- Dates including year, party/room requirements, departure city and existing bookings.
- Budget currency and basis (per room/night versus total/per person), and flexibility.
- Must-do interests and constraints affecting mobility, meals or reservations.

Count actual customer decisions, not numbered headings: do not hide many subquestions inside three groups. Prioritize the next-stage blockers; defer bed style and other refinements to the relevant hotel comparison instead of asking every possible detail upfront. State unknown constraints explicitly, never assume their absence.

Do not demand an exhaustive form. Offer “还没决定，帮我推荐” where applicable. If budget is unknown, offer broad comfort/budget directions as preferences, not fabricated live prices. Never infer a confirmed airport, arrival time, allergy, private-bath requirement or booking. Explain ambiguous terms such as “京都机场” and verify against the itinerary when available.

Classify each gap:
1. **User-only fact:** actual booking, personal constraints, consent to use a likeness. Ask when needed; do not guess.
2. **Researchable fact:** venue branch, address, published hours, room facilities, transport options. Research it rather than requesting that the user find it.
3. **Reversible preference:** pacing, nearby cafe choice, visual ornament. Recommend a default with a reason and proceed provisionally unless the user chose collaborative selection.

Required answers have no timeout-as-consent. Optional unanswered choices stay pending; a reasonable waiting window may end in a stated reversible default, never an inferred booking or personal-character approval.

## Daily start and hotel return

Ask once when shaping the daily itinerary: “每天希望几点开始行程、几点回到酒店？不确定的话，我按当地时间 09:00 出发、20:00 回到酒店安排。” Reuse known answers. This is a scheduling preference, separate from the optional personality quiz; include it in an appropriate small batch, not as an extra blocking gate.

When unanswered, use the explicitly authorized default 09:00 start / 20:00 hotel arrival, mark its source as default, and continue. If only one time is supplied, default only the missing one. “Return” means arriving at the hotel, not leaving the last attraction: budget dinner, travel and buffers within the window. Apply the destination's local timezone. Do not interpret 8:00 hotel return as morning.

Fixed flights, transfers, check-in and appointments override the routine window on affected days. Clearly label exceptions, do not move bookings to fit defaults. Arrival/departure days with unknown flight times remain conditional. If requested times conflict or imply an overnight schedule, clarify instead of silently wrapping dates. If a route cannot reasonably fit, reduce optional stops or flag the conflict rather than inventing travel durations. Store startLocal, hotelReturnLocal, timezone and per-field source (user/default), with per-day exceptions, in journey-state and planning/journal schedule preferences. Changes propagate to timelines, meal windows, travel legs and walking estimates as relevant.

## Recommend useful choices

Provide at most 2–3 coherent alternatives, with the recommended option first. Compare concrete consequences: hotel moves, time on trains, walking, budget uncertainty, interests gained/lost. Avoid unranked long lists or aesthetic questionnaires. Route consent is not a hotel booking.

For meals, nominate a researched main choice and nearby backup where useful. When a business cannot be verified, continue finding a viable alternative; “待选” is a temporary gap, not a completed food recommendation. Never fabricate availability to make the page look finished.

## Ask proactively about pixel characters

For a new full-journal or design task, **proactively ask once**, after the basic brief is established and before generating illustrations with people. Existing confirmed character preference carries over within this trip. Do not repeatedly ask when the user declined; planning-only tasks need not be interrupted for visual questions.

Suggested wording:
“想给这次旅行设计自己的像素小人吗？可以放在封面、人物卡和每日插画里。”
Options:
- “想，根据外貌定制”
- “想，帮我们设计原创形象”
- “这次先不加”

This is a real preference question, not a silent “optional” note. Use an available asynchronous question tool and keep researching/building non-character content while waiting. Do not ask for uploads with a text-only question tool. If the user chooses likeness-based characters, ask for names/nicknames and a few appearance cues in one concise message; offer ordinary image attachment as an alternative. Do not require a photo. Never reuse the old family, invent MBTI, or treat silence as consent to generate personal likenesses.

Track `characters.status = not-asked | pending | opted-out | requested | ready`. Unanswered means pending; continue a character-free sample, keep insertion slots, and report the pending choice. Once requested, create a consistent character sheet before scene variants. Changes to clothing should preserve identity.

## Personalities and travel styles

After the brief, offer the optional profile flow in [traveler-profiles.md](traveler-profiles.md). Reuse supplied personality/MBTI/interests; offer direct description, eight-question quiz, or skip. A requested pixel-character module includes a solo or team introduction and honest preference pentagon states. Character appearance never implies a real traveler identity. Continue independent work while answers are pending.

## Stage handoff

1. Brief → recommend regional/base strategy; research independent facts while required answers are pending.
2. Direction → hotel candidates, room/budget feasibility, daily clusters, meals/backups, buffers and bad-weather alternatives. Proceed without another “continue” when the broader task is authorized.
3. Draft → validate route facts, synchronize planning data and webpage data, prepare one complete sample.
4. Sample → use the already specified baseline style. Ask only for a genuinely unresolved major visual decision; otherwise extend to all days. Do not generate every poster before resolving a likely route-changing ambiguity.
5. Complete pages → test cards, map/place identity, mobile, assets and performance; deliver a usable preview and remaining decisions.
6. Publication → proceed if destination and authority are already clear. Otherwise prepare the artifact, then ask only the missing publication decision. Do not publish a private itinerary to an unrelated existing site.

## Completion and continuity

Keep `journey-state.json` beside the trip data. Record mode, authorized scope, stage, known facts, assumptions, decisions (pending/recommended/selected/booked), questions already asked, characters status, next actions, blocked dependencies and data revision. Record only the required personal information.

Track independently:
- `journalStatus`: draft / sample / built / verified.
- `travelReadiness`: unresolved items and their owners; not a single “booked” flag.

A usable draft can be delivered before reservations. It cannot be described as departure-ready. A beautiful website cannot substitute for research. Research uncertainty must not block unrelated layout work.

When a constraint changes, identify affected days/visits/legs/cards/artwork before editing. Preserve unrelated content and assets. Update state and both data outputs together. Do not ask the customer to repeat the entire brief.

## Destination pocket guide

On destination confirmation, automatically follow destination-pocket.md and destination-sources.json to research and cache relevant open/official sources and prepare local-currency conversion. This is part of full journal delivery, not another approval gate. Source catalog entries are discovery seeds, not verified destination guides.
