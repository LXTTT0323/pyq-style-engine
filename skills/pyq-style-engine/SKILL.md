---
name: pyq-style-engine
description: Build and maintain WeChat Moments (朋友圈/PYQ) style engines for creator-led service businesses. Use when ingesting screenshots, extracting a creator's voice from past posts, updating a material library or style profile, generating ready-to-edit Moments drafts, making content calendars, or privacy-checking customer feedback posts.
---

# PYQ Style Engine

Use this skill to turn a creator's WeChat Moments screenshots into a living content system: a material library, voice profile, reusable post formulas, and publish-ready drafts that improve as new screenshots and feedback arrive.

Treat the core pattern as: "solo service provider + private-domain trust + repeat posting + light conversion."

## Core Principles

- Preserve the creator's real voice before optimizing for marketing.
- Generate drafts that feel like a person updating friends, not like a generic AI ad.
- Keep all customer feedback private by default. Learn structure from feedback screenshots; do not reuse identifying details.
- Never auto-publish. Produce drafts, checks, and recommendations for the user to approve.
- Maintain a reusable knowledge base so future outputs improve instead of starting from zero.

## Quick Workflow

1. Locate or create the material library.
   - If the user gives a folder, use it.
   - If not, create one with `scripts/init_library.py`.
   - If an existing library is mentioned in the conversation, reuse it instead of creating a new one.

2. Ingest new screenshots or notes.
   - Inspect each screenshot for visible copy, media type, date, interaction, and privacy risk.
   - Append structured entries to `02_transcripts/pyq_sample_index.md`.
   - If image text is too small or blocked, mark it as "needs manual note" instead of guessing.

3. Update the style system.
   - Refresh `03_style_profile/style_profile.md`.
   - Add or revise formulas in `03_style_profile/content_formulas.md`.
   - Capture user preference signals such as "liked", "too AI", "too hard-sell", or "not like her".

4. Generate drafts.
   - Ask only for missing details that materially affect output: today's goal, available service slots, service menu, available image type, and whether there is an offer.
   - If the user wants speed, make reasonable assumptions and label them.
   - Produce three variants: short casual version, warm trust-building version, clearer conversion version.

5. Run safety and fit checks.
   - Check voice fit, privacy risk, CTA intensity, and whether the draft sounds like a generic content account.
   - Recommend image/layout choices using the creator's past visual patterns.

6. Learn from selection.
   - When the user chooses or edits a draft, update the style profile or preference notes.
   - Treat rejected drafts as useful negative examples.

## Output Contract

For each generated post, include:

- `Purpose`: presence / trust / conversion / feedback / monthly reading / life fragment / offer.
- `Draft`: ready-to-copy Moments text.
- `Image suggestion`: what kind of image to use and whether to add text.
- `CTA strength`: low / medium / high.
- `Privacy check`: especially for feedback or client cases.
- `Why it matches`: one short note tied to the creator's known style.

Prefer concise Chinese output when working with Chinese PYQ materials.

## Library Files

Use the schema in `references/library-schema.md`.

Minimum useful files:

- `00_inbox_screenshots/`: raw screenshots.
- `02_transcripts/pyq_sample_index.md`: structured sample table.
- `03_style_profile/style_profile.md`: current voice and positioning.
- `03_style_profile/content_formulas.md`: reusable content patterns.
- `04_content_calendar/`: posting plans.
- `05_generated_posts/`: generated drafts.
- `06_skill_spec/`: notes for productizing into a website or app.

## Reference Guides

Read these only when needed:

- `references/library-schema.md`: folder structure and fields.
- `references/voice-extraction.md`: how to infer tone, content pillars, CTAs, and visual grammar.
- `references/draft-patterns.md`: reusable post patterns and generation rules.
- `references/privacy-rules.md`: feedback, screenshots, and client privacy handling.

## Script

Use `scripts/init_library.py` to create a new material library:

```powershell
python .\skills\pyq-style-engine\scripts\init_library.py --path outputs\some_creator_moments_library --creator "Creator Name"
```

The script only creates local files. It does not publish, upload, or contact external services.
