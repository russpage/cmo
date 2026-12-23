# CMO — public marketing skills for AI assistants

**A public library of marketing operating skills and starter templates for building AI agents without writing code.**

This repository is for CMOs and marketing leaders who want an AI assistant to follow a clear, repeatable way of working. Each skill is a plain-English `SKILL.md` file. You give that file to Claude, ChatGPT, Cursor, or Microsoft 365 Copilot, then ask for the job in ordinary language.

I'm Russ Page. I've spent 25 years working across the disciplines that make up marketing, and I'm teaching marketing automation at BYU. The goal here is simple: turn tested operating habits into instructions an assistant can follow, and keep a human in charge of anything that sends, publishes, or spends.

Everything in this public library is generic and reusable. It does not include private client files, live account connections, or proprietary frameworks.

## Quick start

You do not need to write code. Pick the assistant you already use, add one skill, and try a short request.

**The always-works method:** open the skill's `SKILL.md` file, copy the whole file, paste it into a new chat, and add one sentence such as: “Follow this skill. Grill me on next month's campaign plan.”

### Cursor

1. Open this repository in Cursor, or copy one skill folder into your project.
2. Put the skill folder where Cursor looks for skills: `.cursor/skills/grill-me/SKILL.md` (the folder name should match the skill name).
3. In Agent chat, type `/` and choose the skill, or describe the task and let Cursor pick it up.
4. Answer the assistant's questions in plain English.

If you only want to try a skill once, paste `SKILL.md` into chat. You do not have to install anything first.

### Claude (Projects and Claude Code)

**Claude Projects (claude.ai or the Claude app)**

1. Create a Project for the marketing work.
2. Upload the `SKILL.md` file to the Project files, or paste its text into the Project instructions.
3. Start a chat in that Project and name the skill: “Use the grill-me skill on this launch plan.”

**Claude skills upload**

1. Open your skills in Claude (Customize → Skills, or the Skills page on your plan).
2. Upload the `SKILL.md` file, or a ZIP of the skill folder with `SKILL.md` inside that folder.
3. Turn the skill on, then ask for the task in a normal sentence.

**Claude Code**

1. Copy the skill folder into `.claude/skills/` in the project, or into your personal skills folder.
2. Start a session and type `/grill-me`, or describe the task.

### ChatGPT (Projects, Skills, and Custom GPTs)

**ChatGPT Projects**

1. Create a Project.
2. Upload the `SKILL.md` file to the Project.
3. Open Project settings and paste a short instruction such as: “Follow the attached skill files. Ask before you assume.”
4. Start a chat in the Project and name the skill.

**ChatGPT Skills, when your account has them**

1. In the sidebar, open Plugins, then the Skills tab.
2. Choose Add → Upload from your computer, and select `SKILL.md`.
3. After ChatGPT finishes its scan, start a chat and pick the skill, or describe the task.

Skills availability depends on your ChatGPT plan and workspace settings. If you do not see Skills, use a Project or paste the file into chat.

**Custom GPTs, if your account still has them**

Custom GPTs have been retiring. If your workspace can still edit a GPT:

1. Open the GPT editor.
2. Paste the skill text into Instructions.
3. Upload any starter templates you want the GPT to fill in as Knowledge files.
4. Test in Preview before you rely on it.

If Custom GPTs are no longer available on your account, use Projects or Skills instead.

### Microsoft 365 Copilot

Skills in Microsoft 365 Copilot currently require Microsoft Copilot (Premium), plus permission to open Agents & Skills.

1. Download the skill's `SKILL.md` file.
2. In Microsoft Copilot, open Home, then Agents → More agents.
3. Choose Add → Upload skill, and upload `SKILL.md`.
4. Review the name and description, then save.
5. Select the skill and describe the task, or leave automatic use on and ask in a normal Copilot conversation.

If upload is not available in your tenant, paste the `SKILL.md` text into the chat and ask Copilot to follow it for that conversation.

## Skills in this library

| Skill | What it is for |
| --- | --- |
| [Grill Me](skills/grill-me/SKILL.md) | A structured interview that sharpens a marketing plan, campaign, or workflow before any build work. |
| [Loop Me](skills/loop-me/SKILL.md) | A critique-and-revise loop that scores a draft against a rubric until it passes or needs a human decision. |
| [Writing for Agents](skills/writing-for-agents/SKILL.md) | How to write crisp skill instructions and briefs: exact outcomes, clear guardrails, concrete examples. |
| [Research](skills/research/SKILL.md) | Source-backed market, audience, and competitor research, with a finding-first summary. |
| [Retro](skills/retro/SKILL.md) | A post-campaign or weekly review: what worked, what broke, what to update, and what stays `TODO`. |
| [Handoff](skills/handoff/SKILL.md) | A clean brief so work can move between tools or sessions without losing facts or decisions. |
| [Approval Queue](skills/approval-queue/SKILL.md) | The human-in-the-loop brakes: draft and check the work, then queue one action for approval. |
| [Marketing Measurement](skills/marketing-measurement/SKILL.md) | Keep attribution, direct influence, and incrementality separate so reports do not mix correlation with lift. |

### Also already published here

These skills were published earlier in this repository. They stay available.

| Skill | What it is for |
| --- | --- |
| [VoicePrint](skills/voiceprint/README.md) | Prepare voice recordings for AI voice cloning, with a read-aloud script, natural speech prompts, and optional phonetic checks. |
| [DataReady](skills/dataready/README.md) | Prepare messy data for databases, CRM imports, analysis, and ETL/ELT, with cleaning, validation, and a documented readiness decision. |
| [SignalCheck](skills/signalcheck/README.md) | Check website tags and events, investigate failures, and retest fixes. |
| [Product Language Fit](skills/product-language-fit/README.md) | Connect product facts and customer evidence to a supported reason to choose, then write or audit the message. |

## Starter templates

Copy a template, fill in the blanks, and keep the filled copy in your private working folder. The files in this repository stay blank on purpose.

| Template | What it is for |
| --- | --- |
| [AGENTS.md](templates/AGENTS.md) | A starter operating manual for a Home Repo: verified facts only, no guessing, human approval before send, publish, or spend. |
| [client-context.md](templates/client-context.md) | A blank context sheet for the offer, pricing, ideal customer, goals, approvers, and open `TODO` items. |
| [glossary.md](templates/glossary.md) | A blank vocabulary table for terms, program names, segments, and words to avoid. |
| [waiting-on-me.md](templates/waiting-on-me.md) | A blank human approval queue with one concrete action per item. |
| [eval-rubric.md](templates/eval-rubric.md) | A blank Pass/Fail QA rubric for campaigns, emails, or executive reports. |

## Public skills and a private Home Repo

Keep generic operating habits public. Keep your proprietary frameworks, client data, and live connectors in a separate private Home Repo.

**Public (this repository):** interview habits, research rules, retrospectives, handoffs, approval queues, measurement language, and blank templates anyone can reuse.

**Private (your Home Repo):** filled context sheets, brand voice, customer lists, account IDs, passwords, connector setup, and any method that is unique to your firm or your clients.

A simple split:

1. Use this public library for how the assistant should work.
2. Keep a private Home Repo for who you are working for and what you are allowed to touch.
3. Never paste live customer data, credentials, or private strategy into a public repository or a public chat you do not control.

## How these skills work together

A practical sequence for a campaign or weekly operating rhythm:

1. Fill [client-context.md](templates/client-context.md) and [glossary.md](templates/glossary.md) in your private folder.
2. Run [Grill Me](skills/grill-me/SKILL.md) before anyone builds.
3. Use [Research](skills/research/SKILL.md) when a claim needs a live source.
4. Draft the work, then run [Loop Me](skills/loop-me/SKILL.md) against a filled `eval-rubric.md`, the starter [eval-rubric.md](templates/eval-rubric.md), or the starter gates inside the Loop Me skill if no rubric file is at hand.
5. Put send, publish, or spend actions on [waiting-on-me.md](templates/waiting-on-me.md) with [Approval Queue](skills/approval-queue/SKILL.md).
6. Report results with [Marketing Measurement](skills/marketing-measurement/SKILL.md).
7. Close the loop with [Retro](skills/retro/SKILL.md), and use [Handoff](skills/handoff/SKILL.md) if another person or tool picks up the work.

## What this project is, and is not

- Repeatable methods rather than prompts you have to reinvent.
- Source material and assumptions you can inspect.
- Human judgment and oversight where they matter.
- Explicit limits instead of unsupported promises.

This is an evolving independent project, not a completed marketing platform or an official BYU resource. If you try a skill, share what worked, what didn't, or what you'd change.

https://github.com/russpage/cmo/issues

