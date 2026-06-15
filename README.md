# PYQ Style Engine

A Codex skill for turning WeChat Moments screenshots into a living content system for solo service creators.

It is built for coaches, consultants, beauty studios, tutors, photographers, tarot readers, local service providers, and other creator-led service businesses that rely on private-domain trust.

## Why This Exists

Many solo service creators do not need more generic AI copy. They need help preserving their own voice while posting consistently:

- learn from past Moments screenshots
- extract tone, content pillars, CTAs, and visual patterns
- update a reusable material library
- generate drafts that feel like the creator, not like a marketing bot
- protect customer privacy when using feedback screenshots
- improve over time from creator feedback

## What The Skill Does

- Creates a local material library for screenshots, transcripts, style profiles, content formulas, calendars, and drafts.
- Helps ingest new PYQ screenshots and turn them into structured learning.
- Maintains a creator-specific voice profile.
- Generates three draft variants: short casual, warm trust-building, and clear conversion.
- Includes privacy checks for customer feedback and chat screenshots.
- Provides a small script to initialize new creator libraries.

## Install

Copy the skill folder into your Codex skills directory:

```powershell
Copy-Item -Recurse .\skills\pyq-style-engine $env:USERPROFILE\.codex\skills\
```

Restart Codex or start a new thread if your environment does not hot-load skills.

## Quick Start

Create a new material library:

```powershell
python .\skills\pyq-style-engine\scripts\init_library.py --path .\my_creator_moments_library --creator "Creator Name"
```

Then ask Codex:

```text
Use pyq-style-engine. I uploaded 20 WeChat Moments screenshots for a solo service creator.
Please update the sample index, refresh her style profile, and generate 3 post drafts for today.
Today's goal: get 2 bookings.
Available materials: one card spread photo and one anonymized feedback screenshot.
```

## Library Structure

```text
creator_moments_library/
  00_inbox_screenshots/
  01_selected_examples/
  02_transcripts/
  03_style_profile/
  04_content_calendar/
  05_generated_posts/
  06_skill_spec/
```

## Example Output Shape

Each generated post includes:

- Purpose
- Draft
- Image suggestion
- CTA strength
- Privacy check
- Why it matches the creator's known style

## Privacy

Customer feedback is sensitive. This skill is designed to learn reusable patterns from screenshots without publishing private details. It should not auto-post, upload raw screenshots, or reuse identifiable client messages.

## Roadmap

- Add OCR-assisted screenshot ingestion.
- Add a preference-learning script for "liked / too AI / too salesy / final edit".
- Add a small web UI for creators to upload screenshots and generate drafts themselves.
- Generalize templates for other solo service categories.

## Status

Early but usable. The core skill validates with Codex's skill validator and includes a working material-library initializer.
