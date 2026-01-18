<!--
Sync Impact Report:
- Version change: Template → 1.0.0
- Modified principles: Populated from "Hackathon II" input.
- Added sections: Project Vision, Continuous Quality Assurance.
- Removed sections: N/A (Template filled).
- Templates requiring updates:
  - .specify/templates/spec-template.md (⚠ pending - needs Non-Goals section)
-->
# Hackathon II – Evolution of Todo Constitution

## Core Principles

### I. Single Source of Truth
The *specification is the single source of truth*; no implementation may proceed without a complete, clear, measurable spec.

### II. AI-First Development
AI collaboration (Claude Code or chosen AI tool) is mandatory for generating code; **manual code writing is forbidden**.

### III. SMART Quality
Quality is evaluated by SMART success criteria (Specific, Measurable, Achievable, Relevant, Time-bound). Success requires demonstrable achievement of metrics and validation evidence.

### IV. Specification Standards
All specs must have clear Intent, Constraints, and Success Criteria; separate WHAT from HOW; contain testable acceptance criteria; and define non-goals to prevent scope creep.

### V. Constraint & Traceability
No implementation without spec. All artifacts (Plan, Task, Test) must reference originating spec. Evidence of validation must link to GitHub or demo videos.

### VI. Evaluation & Enforcement
Submissions must include GitHub URL, Demo Video (≤90s), Deployed Links, Spec Folder, and README. Constitution violations require ADRs.

## Project Vision

Deliver a progressively complex Todo application that:
- Starts as a CLI Python app (Phase I)
- Becomes a full-stack authenticated web app (Phase II)
- Evolves into an AI-powered chatbot managing Todo tasks (Phases III–V)
- Is deployed locally (Minikube) and on cloud (DigitalOcean Kubernetes) in later phases

## Continuous Quality Assurance

Use checklists (e.g., `/sp.checklist`) to validate:
- Spec completeness (intent, constraints, success criteria, non-goals)
- Plan conformance to spec
- Tasks traceability
- Implementation matches acceptance criteria.

## Governance

Constitution effective upon acceptance. Immutable except via formal amendment in project specs.
- AI agent decisions that contradict the constitution must be justified in an ADR (Architectural Decision Record).
- Specifications must pass a completeness gate before `/sp.plan` may be executed.
- All reusable intelligence should be documented in history.

**Version**: 1.0.0 | **Ratified**: 2026-01-18 | **Last Amended**: 2026-01-18
