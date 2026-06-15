#!/usr/bin/env python
"""Initialize a PYQ material library for a creator."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path


def write_if_missing(path: Path, content: str) -> None:
    if not path.exists():
        path.write_text(content, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a WeChat Moments material library.")
    parser.add_argument("--path", required=True, help="Output folder for the library.")
    parser.add_argument("--creator", default="Creator", help="Creator name or nickname.")
    args = parser.parse_args()

    root = Path(args.path).expanduser().resolve()
    creator = args.creator
    today = date.today().isoformat()

    folders = [
        "00_inbox_screenshots",
        "01_selected_examples",
        "02_transcripts",
        "03_style_profile",
        "04_content_calendar",
        "05_generated_posts",
        "06_skill_spec",
    ]
    for folder in folders:
        (root / folder).mkdir(parents=True, exist_ok=True)

    write_if_missing(
        root / "README.md",
        f"""# {creator} Moments Library

Created: {today}

This library stores screenshots, extracted post samples, style profiles, content formulas, calendars, and generated WeChat Moments drafts.

Do not publish raw screenshots or customer feedback without explicit review and anonymization.
""",
    )

    write_if_missing(
        root / "02_transcripts" / "pyq_sample_index.md",
        """# PYQ Sample Index

| id | source_file | date | visible_copy | media | content_type | service_signal | cta | engagement | voice_notes | visual_notes | privacy_risk | reuse_method | do_not_reuse |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
""",
    )

    write_if_missing(
        root / "02_transcripts" / "manual_notes.md",
        """# Manual Notes

Use this file for notes that are not visible in screenshots, such as which posts brought DMs, bookings, likes, or creator preference feedback.
""",
    )

    write_if_missing(
        root / "03_style_profile" / "style_profile.md",
        f"""# {creator} Style Profile

Updated: {today}

## Positioning

- Creator type:
- Main services:
- Audience:
- Trust signals:

## Voice

- Common words:
- Sentence shape:
- Emoji habits:
- Humor:
- Emotional temperature:

## Content Pillars

- Availability:
- Feedback:
- Service menu:
- Education:
- Life fragments:
- Offers:
- Stories:

## Visual Grammar

- Common media:
- Image count:
- Layout:
- Color/texture:

## Conversion Style

- Soft CTA:
- Direct CTA:
- Offer CTA:
- Boundaries:

## Privacy Rules

- 
""",
    )

    write_if_missing(
        root / "03_style_profile" / "content_formulas.md",
        """# Content Formulas

## Availability

Structure:

Example:

## Feedback Without Exposure

Structure:

Example:

## Monthly or Weekly Reading

Structure:

Example:

## Service Philosophy

Structure:

Example:

## Offer

Structure:

Example:
""",
    )

    write_if_missing(
        root / "03_style_profile" / "preference_log.md",
        """# Preference Log

| date | prompt/context | liked | rejected | final_edit | reusable_rule |
| --- | --- | --- | --- | --- | --- |
""",
    )

    write_if_missing(
        root / "04_content_calendar" / "calendar.md",
        """# Content Calendar

| date | goal | content_type | theme | material_needed | CTA | status |
| --- | --- | --- | --- | --- | --- | --- |
""",
    )

    write_if_missing(
        root / "05_generated_posts" / "drafts.md",
        """# Generated Drafts

## Draft Set

- Purpose:
- Assumptions:

### Short Casual

### Warm Trust-Building

### Clear Conversion

### Checks

- Voice fit:
- Privacy:
- CTA strength:
""",
    )

    write_if_missing(
        root / "06_skill_spec" / "product_notes.md",
        """# Product Notes

Use this file to record ideas for turning the skill into a website or SaaS workflow.
""",
    )

    print(f"Created material library at {root}")


if __name__ == "__main__":
    main()
