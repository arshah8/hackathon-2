---
id: 0001
title: Constitution Update Hackathon II
stage: constitution
date: 2026-01-18
surface: agent
model: claude-sonnet-4.5
feature: none
branch: master
user: User
command: /sp.constitution
labels: ["governance", "setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
  - .specify/templates/spec-template.md
tests:
  - null
---

## Prompt

/sp.constitution

Project Title: Hackathon II – Evolution of Todo (Spec-Driven Development & Cloud-Native AI)

## 1. Purpose & Core Philosophy
Define the global engineering principles, quality standards, evaluation criteria, and non-negotiable constraints that *every phase* of this project must adhere to.

The core PHILOSOPHY:
- The *specification is the single source of truth*; no implementation may proceed without a complete, clear, measurable spec. :contentReference[oaicite:2]{index=2}
- AI collaboration (Claude Code or chosen AI tool) is mandatory for generating code; **manual code writing is forbidden**. :contentReference[oaicite:3]{index=3}
- Quality is evaluated by SMART success criteria (Specific, Measurable, Achievable, Relevant, Time-bound). :contentReference[oaicite:4]{index=4}

## 2. Project Vision
Deliver a progressively complex Todo application that:
- Starts as a CLI Python app (Phase I)
- Becomes a full-stack authenticated web app (Phase II)
- Evolves into an AI-powered chatbot managing Todo tasks (Phases III–V)
- Is deployed locally (Minikube) and on cloud (DigitalOcean Kubernetes) in later phases :contentReference[oaicite:5]{index=5}

## 3. Quality Principles

### A. Specification Standards
All specs must:
1. Have clear Intent, Constraints, Success Criteria, and Non-Goals. :contentReference[oaicite:6]{index=6}
2. Separate WHAT (requirements) from HOW (implementation).
3. Contain acceptance criteria that are *testable* and *measurable* (e.g., API behaviors, UI behaviors, response formats, etc.). :contentReference[oaicite:7]{index=7}
4. Use SMART success evaluations (Specific, Measurable, Achievable, Relevant, Time-bound). :contentReference[oaicite:8]{index=8}

### B. Success Criteria Requirements
No phase is complete unless:
- All success metrics specified in its spec are demonstrably achieved (e.g., CLI commands work, endpoints conform to contract, chatbot can understand tasks, Kubernetes deployment reachable). :contentReference[oaicite:9]{index=9}
- Validation evidence provided (automated tests, demo screenshots/video links) accompany submission. :contentReference[oaicite:10]{index=10}

### C. Constraint Enforcement
- No code implementation may occur without an approved, complete specification (`/sp.specify`). :contentReference[oaicite:11]{index=11}
- All specs must define constraints such as technology stack, user roles, communication protocols, third-party tool usage, deployment environments, and performance targets.
- Every spec should enumerate known edge cases. :contentReference[oaicite:12]{index=12}

## 4. Non-Goals (Strict Scope Boundaries)
To prevent scope creep, each phase’s spec must explicitly list what *will not be built* at that phase. Examples:
- Phase I does NOT include web UI or database persistence. :contentReference[oaicite:13]{index=13}
- Phase II does NOT include AI chatbot or Kubernetes deployment. :contentReference[oaicite:14]{index=14}
- Later phases do NOT include features not specified (e.g., voice commands, unless listed as bonus). :contentReference[oaicite:15]{index=15}

## 5. Traceability & Documentation
Artifacts must maintain traceability:
- Every Plan, Task, Test, and Implementation must reference its originating spec.
- Specs must be stored in `/specs/` per feature/phase.
- Evidence of validation (CLI output, test reports, API traces, deployed URLs) must link to GitHub or demo videos. :contentReference[oaicite:16]{index=16}

## 6. Evaluation & Demo Requirements
For each phase, submissions must include:
- Public GitHub Repo URL
- Demo video (≤ 90 seconds)
- Deployed app links (as applicable)
- Spec folder with completed, fully validated specs
- README with setup & verification instructions. :contentReference[oaicite:17]{index=17}

## 7. Constitution Enforcement Rules
- Specifications must pass a completeness gate before `/sp.plan` may be executed. :contentReference[oaicite:18]{index=18}
- AI agent decisions that contradict the constitution must be justified in an ADR (Architectural Decision Record). :contentReference[oaicite:19]{index=19}
- All reusable intelligence (skills, ADRs, PHRs) should be documented in `history/`. :contentReference[oaicite:20]{index=20}

## 8. Continuous Quality Assurance
Use checklists (e.g., `/sp.checklist`) to validate:
- Spec completeness (intent, constraints, success criteria, non-goals)
- Plan conformance to spec
- Tasks traceability
- Implementation matches acceptance criteria. :contentReference[oaicite:21]{index=21}

Constitution effective upon acceptance. Immutable except via formal amendment in project specs.

## Response snapshot

Updated .specify/memory/constitution.md with the provided principles, vision, and quality assurance guidelines.
Updated .specify/templates/spec-template.md to include a mandatory "Non-Goals" section as required by the new constitution.

## Outcome

- ✅ Impact: Established project governance and templates.
- 🧪 Tests: N/A
- 📁 Files: 2 files updated.
- 🔁 Next prompts: /sp.specify
- 🧠 Reflection: Constitution template populated successfully.

## Evaluation notes (flywheel)

- Failure modes observed: None.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
