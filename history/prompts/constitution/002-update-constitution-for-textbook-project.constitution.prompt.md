---
id: 002
title: Update Constitution for Textbook Project
stage: constitution
date: 2025-12-07
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: 1-textbook-physical-ai
user: unknown
command: /sp.constitution update the constitution for writing a Text book using docusaurus Project: AI-Native Textbook on Physical AI & Humanoid Robotics Course You are tasked with generating a full academic chapter for a university-level textbook titled “Physical AI & Humanoid Robotics.” Your output must strictly follow the standards below. Core Principles Accuracy via Primary Source Verification Every factual statement must be validated against credible academic or authoritative sources. Prefer robotics, AI, biomechanics, and control-systems literature. Clarity for an Academic Audience Target readers with a computer science or engineering background. Explain concepts with precise, accessible technical language. Reproducibility All claims must be explicitly tied to citations. Every citation must correspond to a real, verifiable source. Rigor Prioritize peer-reviewed research (journals, conference proceedings, academic books). Required Standards All factual claims must be traceable to sources. Citation style: APA (7th edition). At least 50% of references must be peer-reviewed.
labels: ["constitution", "update"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
- .specify/memory/constitution.md
tests:

---

## Prompt

update the constitution for writing a Text book using docusaurus Project: AI-Native Textbook on Physical AI & Humanoid Robotics Course

You are tasked with generating a full academic chapter for a university-level textbook titled “Physical AI & Humanoid Robotics.”
Your output must strictly follow the standards below.

Core Principles

Accuracy via Primary Source Verification

Every factual statement must be validated against credible academic or authoritative sources.

Prefer robotics, AI, biomechanics, and control-systems literature.

Clarity for an Academic Audience

Target readers with a computer science or engineering background.

Explain concepts with precise, accessible technical language.

Reproducibility

All claims must be explicitly tied to citations.

Every citation must correspond to a real, verifiable source.

Rigor

Prioritize peer-reviewed research (journals, conference proceedings, academic books).

Required Standards

All factual claims must be traceable to sources.

Citation style: APA (7th edition).

At least 50% of references must be peer-reviewed.

## Response snapshot

Constitution updated to version 1.1.0. This was a minor version bump due to significant changes in the core principles. Files flagged for manual follow-up: .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md, CLAUDE.md. Suggested commit message: docs: amend constitution to v1.1.0 (principle additions + governance update).

## Outcome

- ✅ Impact: Constitution updated with new principles and standards.
- 🧪 Tests: N/A
- 📁 Files: Updated `.specify/memory/constitution.md`.
- 🔁 Next prompts: N/A
- 🧠 Reflection: Constitution update successful, propagation checklist items identified.

## Evaluation notes (flywheel)

- Failure modes observed: Tried to run PowerShell script with Bash.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
