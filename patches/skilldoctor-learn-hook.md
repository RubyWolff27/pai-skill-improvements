# SkillDoctor — LEARN Phase Hook

Add this block to your Algorithm's LEARN phase (7/7), **after** the reflection JSONL step.

## What to Add

Append this to your Algorithm file's LEARN section:

```markdown
- **SKILL FAILURE DETECTION (SkillDoctor — automatic):** If any `Skill` tool was invoked during this session AND any ISC criteria failed or required correction:
  1. Identify which skill was involved and what went wrong
  2. Propose a specific update to the skill file (show the diff or describe the change)
  3. Ask the user: "Skill `{name}` had an issue during this run. Want me to update it to handle this?"
  4. If approved, edit the skill's Edge Cases or Known Issues section
  5. Log the failure:
  ```bash
  echo '{"timestamp":"[ISO-8601]","skill":"[skill name]","skill_path":"[file path]","failure_mode":"[what went wrong]","fix_applied":"[what was changed]","session_prd":"[PRD slug]"}' >> ~/.claude/MEMORY/LEARNING/skill-failures.jsonl
  ```
  This is Ross Mike's recursive skill improvement: every failure makes the skill stronger. If no skills were used or all criteria passed cleanly, skip this step.

- **PROACTIVE SELF-IMPROVEMENT (SkillDoctor — on criteria failure or weekly):** After writing the reflection JSONL, if any ISC criteria failed or this is a weekly review session, invoke SkillDoctor for pattern analysis:
  ```bash
  bun ~/.claude/Tools/SkillDoctor.ts --health
  ```
  Review the diagnosis output. If auto-fixable items exist and the user approves, run with `--apply`. For approval-needed items, discuss with the user. This closes the loop: reflections become patterns, patterns become proposals, proposals become fixes.
```

## Setup

1. Create the JSONL file:
```bash
mkdir -p ~/.claude/MEMORY/LEARNING
touch ~/.claude/MEMORY/LEARNING/skill-failures.jsonl
```

2. Find your Algorithm's LEARN phase (typically the last phase, 7/7)
3. Paste the block above after any existing reflection/JSONL steps
4. Done — the hook fires automatically when skills fail during Algorithm runs

## How It Works

### Failure Detection (every session)
- **Trigger:** A Skill tool was called during the session AND criteria failed
- **Action:** Proposes a targeted update to the failing skill
- **Approval:** Always asks before editing (no autonomous skill modification)
- **Logging:** Appends to JSONL for pattern tracking over time
- **Skip condition:** If no skills were used, or all criteria passed cleanly, the hook is silent

### Proactive Self-Improvement (on failure or weekly)
- **Trigger:** Any ISC criteria failed, OR this is a weekly review session
- **Action:** Runs SkillDoctor health check across all skills
- **Pattern analysis:** Looks at skill-failures.jsonl for recurring issues
- **Closes the loop:** Reflections → patterns → proposals → fixes

## Mining Failures

Over time, `skill-failures.jsonl` builds a pattern database:

```bash
# Most-failing skills
cat ~/.claude/MEMORY/LEARNING/skill-failures.jsonl | jq -r '.skill' | sort | uniq -c | sort -rn

# Recent failures
tail -5 ~/.claude/MEMORY/LEARNING/skill-failures.jsonl | jq .

# Failures by session
cat ~/.claude/MEMORY/LEARNING/skill-failures.jsonl | jq -r '.session_prd' | sort | uniq -c | sort -rn
```
