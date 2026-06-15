# Material Library Schema

Use this structure for a creator-specific PYQ material library.

```text
creator_moments_library/
  00_inbox_screenshots/
  01_selected_examples/
  02_transcripts/
    pyq_sample_index.md
    manual_notes.md
  03_style_profile/
    style_profile.md
    content_formulas.md
    preference_log.md
  04_content_calendar/
    calendar.md
  05_generated_posts/
    drafts.md
  06_skill_spec/
    product_notes.md
```

## Sample Index Fields

Track each screenshot or post with these fields:

- `id`: stable local sample id.
- `source_file`: screenshot filename or note source.
- `date`: visible post date or ingest date.
- `visible_copy`: exact visible post text when readable.
- `media`: image/video/screenshot/card spread/life photo/feedback.
- `content_type`: presence, trust, conversion, feedback, education, life, offer, story.
- `service_signal`: what service is being promoted, if any.
- `cta`: the call to action and its intensity.
- `engagement`: likes, comments, replies, bookings, if known.
- `voice_notes`: tone, sentence shape, recurring words.
- `visual_notes`: image count, subject, layout, color, text overlay.
- `privacy_risk`: none, low, medium, high.
- `reuse_method`: what can be reused as a pattern.
- `do_not_reuse`: text, screenshots, or details that must not be copied.

## Style Profile Sections

Keep `style_profile.md` current with:

- Positioning: who this creator is and why people trust them.
- Audience: who tends to respond or book.
- Voice: sentence length, emoji, words, humor, emotional temperature.
- Content pillars: recurring post categories.
- Visual grammar: image choices and layout habits.
- Conversion style: soft CTA, direct CTA, offer CTA, service menu.
- Boundaries: privacy, claims, forbidden phrases.
- Preference log summary: what the creator likes or rejects.

## Update Rule

When adding new samples, update at least one of:

- `pyq_sample_index.md`
- `style_profile.md`
- `content_formulas.md`
- `preference_log.md`

Do not let screenshots accumulate without turning them into reusable learning.
