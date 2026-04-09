---
name: SkillForge
description: Build bulletproof skills through successful runs, not from scratch. Interactive 4-phase methodology — walk through the workflow with the AI, succeed, codify, then test. Inspired by Ross Mike's skills-first philosophy. USE WHEN "skill forge", "build a skill", "create a new skill", "teach the AI", "new workflow", "codify this".
---

# SkillForge — Build Skills From Successful Runs

**Never write a skill from scratch.** The best skills are born from a successful workflow run where the AI has context of what good looks like — the corrections, the edge cases, the "ah, that's how it should work" moments.

This skill walks you through the 4-phase methodology to create skills that work first time, every time.

## When to Use

- You have a workflow you want to automate or standardise
- You're about to write a SKILL.md by hand (stop — use this instead)
- You want to teach the AI a new capability
- A workflow keeps failing and needs to be formalised

## The Philosophy (Ross Mike)

> "The worst thing you can do is identify a workflow and jump to creating a skill right away. Walk with the agent step by step. Let it fail. Correct it. Once you have a successful run, THEN tell it to create the skill."

Downloaded skills don't work because your agent needs the context of YOUR successful run. A skill without that context is like hiring an employee and handing them a manual without training.

## The 4 Phases

### Phase 1: WALK THROUGH

**What happens:** Do the workflow manually with the AI, step by step. Don't try to automate yet.

**the AI's role:**
1. Ask the user: "What's the workflow you want to build a skill for? Walk me through it."
2. For each step the user describes, attempt it live
3. When the AI gets it wrong (and it will), the user corrects. **These corrections are gold.**
4. Note every:
   - Assumption that was wrong
   - Edge case discovered
   - Tool/API that was needed
   - Decision point where the user's judgment was required
   - Error that occurred and how it was resolved

**Output:** A mental model of the complete workflow, built from experience not imagination.

**Rules:**
- Do NOT skip ahead to writing the skill
- Do NOT say "I understand" without actually attempting the step
- Each step must be EXECUTED, not just discussed
- Failures are expected and valuable — capture them

### Phase 2: SUCCEED

**What happens:** Complete the full workflow end-to-end successfully.

**the AI's role:**
1. Run through the complete workflow applying everything learned in Phase 1
2. Confirm each step's output with the user
3. If any step fails, fix it WITH the user's input (don't silently work around it)
4. The complete successful run must be in the conversation history

**Success criteria:**
- Every step produced the correct output
- the user confirms: "Yes, that's exactly right"
- The full workflow context (including all corrections) is in memory

**Rules:**
- If the workflow hasn't fully succeeded, DO NOT proceed to Phase 3
- Ask the user to confirm success explicitly before moving on

### Phase 3: CODIFY

**What happens:** the AI reviews the successful run and creates a SKILL.md file.

**the AI's role:**
1. Say: "I'm going to review our workflow run and create a skill from it."
2. Analyse the conversation for:
   - The step-by-step sequence that worked
   - The corrections the user made (these become guardrails)
   - The edge cases discovered (these become error handling)
   - The tools and APIs used (these become dependencies)
   - The decision points (these become conditional logic)
3. Write the SKILL.md using this template:

```markdown
---
name: {SkillName}
description: {One-line description with trigger phrases. USE WHEN "trigger1", "trigger2", "trigger3".}
---

# {Skill Name}

{2-3 sentence description of what this skill does and why it exists.}

## When to Use

- {Trigger condition 1}
- {Trigger condition 2}

## Prerequisites

- {Required tool/API/access}
- {Required data/files}

## Workflow

### Step 1: {Step Name}
{What to do, with specific commands/actions.}
{Include the correction/guardrail discovered during training: "NOTE: Do X not Y because..."}

### Step 2: {Step Name}
{...}

## Edge Cases

- **{Edge case}:** {How to handle it — learned from Phase 1 failures}

## Known Issues

{Empty on first creation. Populated by recursive improvement (SkillDoctor).}

## Version History

- v1.0 — Created via SkillForge from successful run on {date}
```

4. Show the user the generated skill for review
5. Save to `~/.claude/skills/{Category}/{SkillName}/SKILL.md`

**Rules:**
- The skill MUST reference specific learnings from the run, not generic instructions
- Every correction the user made becomes a guardrail in the skill
- Every failure becomes an edge case entry
- Include the actual commands/APIs/tools used, not abstractions

### Phase 4: TEST

**What happens:** Run the skill on a fresh instance of the same workflow.

**the AI's role:**
1. Start a conceptually fresh attempt (don't rely on conversation history from the training run)
2. Follow the skill file step by step
3. Verify each step produces correct output
4. If everything passes: skill is ready
5. If anything fails: note the failure and enter **Recursive Improvement**

**Recursive Improvement (when test fails):**
1. Identify what failed and why
2. Fix the immediate issue
3. Update the skill file with the fix (add to Edge Cases or modify the failing step)
4. Log the failure to `~/.claude/MEMORY/LEARNING/skill-failures.jsonl`
5. Re-test

**Rules:**
- A skill isn't "done" until it passes a clean test run
- Each recursive fix makes the skill stronger
- After 3 recursive loops, the skill should be bulletproof

## Output Format

When SkillForge completes, output:

```
SKILL FORGED
  Name: {name}
  Path: {file path}
  Phases: Walk Through -> Succeed -> Codify -> Test
  Training corrections: {count}
  Edge cases captured: {count}
  Status: {READY | NEEDS RECURSIVE FIX}
```

## Anti-Patterns (Don't Do This)

- Writing the skill without doing the workflow first
- Downloading someone else's skill and using it directly
- Skipping Phase 2 (succeed) because "it mostly works"
- Not capturing corrections as guardrails in the skill
- Making the skill too generic — specificity is the point
