# CMO guided skill standard

A skill is a guided execution workflow, not just a prompt or a reference document. Its purpose is to help the person complete a marketing task and check the result.

## Required workflow

1. **Establish the outcome.** Ask the fewest questions needed to understand the user's desired result, constraints and available inputs. Don't repeat information the user has already supplied.
2. **Prepare.** Identify prerequisites, access, tools, settings, and any permissions or decisions needed. If something is missing, offer a supported alternative.
3. **Guide the next action.** Give the user one actionable stage at a time. Supply the exact material they need to act (a script, checklist, file, command, link or instructions). Wait for confirmation when the next stage depends on the user's action. Provide a consolidated checklist if explicitly requested.
4. **Execute where possible.** Use available tools with appropriate permission. If a specialized external tool is needed, explain why, present a labeled link and open it when the user requests or agrees and the environment supports opening links. Don't claim an external page was opened, an account was created, an upload succeeded or a task was executed unless verified. Keep paid referrals clearly disclosed and provide neutral alternatives where appropriate. Do not steer users to a provider contrary to their preference.
5. **Check the result.** Validate using observable evidence when available. If the necessary data/tool is missing, explain what could be checked manually and what remains unverified.
6. **Finish or iterate.** Deliver the actual artifact or outcome, not just an explanation of an intended action. Give the next smallest useful step if the result needs improvement; avoid unnecessary cycles. Summarize completion, limits and any human actions outstanding.

## Skill author checklist

- Include a clear trigger and outcome in `SKILL.md`.
- Specify the first question/action, stage order, required input and success/exit condition.
- Distinguish actions the agent can perform from actions the user must perform.
- Include operational instructions, links and fallback paths in the skill or referenced resources.
- Include a way to validate the output and distinguish estimates from observed results.
- State provider-specific limits, permissions, disclosure, privacy and data handling as applicable.
- Test realistic successful, missing-tool, unavailable-input and failure cases. Never call an unexecuted test a pass.

This is a design standard for future work, not a claim that every existing or planned skill already implements every stage.
