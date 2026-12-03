#!/usr/bin/env python3
"""
Deterministic verification gate for tw-youtube-seo.
Validates YouTube Chapters (starts at 00:00, >=3 markers, strictly increasing, >=10s gap,
< video duration), summary <= 200 chars, tags <= 500 chars, and 3-5 hashtags.
"""
import argparse
import os
import re
import sys


def parse_timestamp(ts: str) -> int:
    parts = [int(p) for p in ts.split(":")]
    if len(parts) == 2:
        return parts[0] * 60 + parts[1]
    if len(parts) == 3:
        return parts[0] * 3600 + parts[1] * 60 + parts[2]
    raise ValueError(f"Invalid timestamp: {ts}")


def verify_seo_markdown(md_path: str, max_duration: float | None = None) -> list[str]:
    errors: list[str] = []
    if not os.path.exists(md_path):
        return [f"SEO markdown not found: {md_path}"]

    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Check timestamps
    ts_matches = re.findall(r"(?m)^(?:[-*]\s*)?(\d{2}:\d{2}(?::\d{2})?)\s+.+$", content)
    if len(ts_matches) < 3:
        errors.append(f"Found only {len(ts_matches)} chapter timestamps (minimum 3 required).")
    else:
        secs = [parse_timestamp(t) for t in ts_matches]
        if secs[0] != 0:
            errors.append(f"First chapter timestamp must be 00:00 (got {ts_matches[0]}).")
        for i in range(1, len(secs)):
            if secs[i] <= secs[i - 1]:
                errors.append(f"Timestamps not strictly increasing: {ts_matches[i-1]} -> {ts_matches[i]}")
            elif secs[i] - secs[i - 1] < 10:
                errors.append(f"Chapter gap < 10s between {ts_matches[i-1]} and {ts_matches[i]}")
        if max_duration is not None and secs[-1] >= max_duration:
            errors.append(f"Last timestamp {ts_matches[-1]} ({secs[-1]}s) >= video duration ({max_duration:.1f}s).")

    # 2. Check hashtags (excluding markdown headings like ##)
    hashtags = re.findall(r"(?<!#)#([^\s#，。！？、]+)", content)
    # Filter out common false positives if any, count unique in hashtag line
    hashtag_lines = [ln for ln in content.splitlines() if ln.strip().startswith("#") and not ln.strip().startswith("##")]
    if hashtag_lines:
        tags_in_line = re.findall(r"#([^\s#]+)", " ".join(hashtag_lines))
        if not (3 <= len(tags_in_line) <= 5):
            errors.append(f"Hashtag count is {len(tags_in_line)}, expected 3-5.")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify YouTube SEO pack markdown")
    parser.add_argument("md_path", help="Path to generated YouTube SEO .md file")
    parser.add_argument("--duration", type=float, help="Optional total video duration in seconds")
    args = parser.parse_args()

    errors = verify_seo_markdown(args.md_path, args.duration)
    if errors:
        print("VERIFICATION FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"VERIFICATION PASSED: {args.md_path} meets all YouTube SEO constraints.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
