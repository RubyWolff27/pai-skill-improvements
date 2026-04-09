#!/usr/bin/env python3
"""
PAI Skill Index Builder
Scans all SKILL.md files and creates a searchable JSON index.

Usage:
    python3 build-skill-index.py                          # Uses default ~/.claude/skills
    python3 build-skill-index.py --skills-dir /path/to/skills
    python3 build-skill-index.py --output /path/to/index.json

Output: skill-index.json with name, path, category, description, and trigger phrases.
"""

import os
import json
import re
import argparse


def build_index(skills_dir: str) -> list[dict]:
    index = []

    for root, dirs, files in os.walk(skills_dir):
        if "SKILL.md" not in files:
            continue

        path = os.path.join(root, "SKILL.md")
        rel_path = os.path.relpath(path, skills_dir)

        try:
            with open(path, "r") as f:
                content = f.read()

            # Extract YAML frontmatter
            fm_match = re.search(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
            if not fm_match:
                continue

            fm = fm_match.group(1)
            name_match = re.search(r"^name:\s*(.+)$", fm, re.MULTILINE)
            desc_match = re.search(r"^description:\s*(.+)$", fm, re.MULTILINE)

            name = name_match.group(1).strip() if name_match else os.path.basename(root)
            description = desc_match.group(1).strip() if desc_match else ""

            # Extract trigger phrases from "USE WHEN" in description
            triggers = []
            trigger_match = re.search(r"USE WHEN\s+(.+?)(?:\.|$)", description)
            if trigger_match:
                raw = trigger_match.group(1)
                triggers = [t.strip().strip('"').strip("'") for t in raw.split(",")]

            # Category = top-level directory
            category = rel_path.split("/")[0] if "/" in rel_path else "root"

            index.append(
                {
                    "name": name,
                    "path": rel_path,
                    "category": category,
                    "description": description[:200],
                    "triggers": triggers[:10],
                }
            )
        except Exception as e:
            print(f"  Warning: Could not parse {rel_path}: {e}")

    index.sort(key=lambda x: (x["category"], x["name"]))
    return index


def main():
    parser = argparse.ArgumentParser(description="Build PAI skill index")
    parser.add_argument(
        "--skills-dir",
        default=os.path.expanduser("~/.claude/skills"),
        help="Path to skills directory (default: ~/.claude/skills)",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output path for index JSON (default: <skills-dir>/PAI/skill-index.json)",
    )
    args = parser.parse_args()

    if not os.path.isdir(args.skills_dir):
        print(f"Error: Skills directory not found: {args.skills_dir}")
        return

    output_path = args.output or os.path.join(args.skills_dir, "PAI", "skill-index.json")

    print(f"Scanning: {args.skills_dir}")
    index = build_index(args.skills_dir)

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w") as f:
        json.dump(index, f, indent=2)

    # Summary
    categories = {}
    for s in index:
        categories[s["category"]] = categories.get(s["category"], 0) + 1

    print(f"\nIndexed {len(index)} skills across {len(categories)} categories")
    for cat, count in sorted(categories.items()):
        print(f"  {cat}: {count}")
    print(f"\nOutput: {output_path}")


if __name__ == "__main__":
    main()
