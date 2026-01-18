---
description: "Task list for CLI Todo Application implementation"
---

# Tasks: CLI Todo Application

**Input**: Design documents from `/specs/001-cli-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**:
- Unit tests are required by the plan.
- Testing approach: `pytest` for both unit and integration tests.
- All test tasks are explicit and must be verified to fail before implementation.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1)
- Includes exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure (src/, tests/, models/, services/, cli/) per implementation plan
- [x] T002 Initialize Python project (create `__init__.py` files in all dirs)
- [x] T003 [P] Create configuration file in src/config.py
- [x] T004 [P] Create initial conftest.py in tests/conftest.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 Create Task data model in src/models/task.py
- [x] T006 Create unit tests for Task model in tests/unit/test_models.py
- [x] T007 Implement StorageService class skeleton in src/services/storage.py
- [x] T008 Create unit tests for StorageService in tests/unit/test_storage.py
- [x] T009 Implement full StorageService functionality (JSON load/save) in src/services/storage.py
- [x] T010 Create TaskService class skeleton in src/services/task_service.py
- [x] T011 Create unit tests for TaskService (foundation) in tests/unit/test_service.py

**Checkpoint**: Foundation ready (Models, Storage, Service skeletons) - user story implementation can now begin.

---

## Phase 3: User Story 1 - Manage Tasks via CLI (Priority: P1) 🎯 MVP

**Goal**: As a single local user, I want to manage my todo list using command-line arguments.

**Independent Test**: Can be tested by running the application executable with `add`, `list`, `update`, `complete`, `delete` commands.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T012 [P] [US1] Create integration tests for Add Task flow in tests/integration/test_cli_flows.py
- [x] T013 [P] [US1] Create integration tests for List Tasks flow in tests/integration/test_cli_flows.py
- [x] T014 [P] [US1] Create integration tests for Update/Complete/Delete flows in tests/integration/test_cli_flows.py

### Implementation for User Story 1

- [x] T015 [US1] Implement `add_task` method in src/services/task_service.py
- [x] T016 [US1] Implement `list_tasks` method in src/services/task_service.py
- [x] T017 [US1] Implement `update_task` and `complete_task` methods in src/services/task_service.py
- [x] T018 [US1] Implement `delete_task` method in src/services/task_service.py
- [x] T019 [US1] Implement CLI command dispatcher in src/cli/commands.py
- [x] T020 [US1] Implement entry point in src/main.py
- [x] T021 [US1] Add error handling and user feedback in src/cli/commands.py
- [x] T022 [US1] Verify all integration tests pass

**Checkpoint**: At this point, the CLI Todo App is fully functional.

---

## Phase 4: Polish & Cross-Cutting Concerns

**Purpose**: Improvements and final validation

- [x] T023 [P] Add Docstrings to all modules
- [x] T024 Run quickstart.md validation steps manually
- [x] T025 [P] Improve error messages for edge cases (corrupt JSON, permissions)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS User Story 1
- **User Story 1 (Phase 3)**: Depends on Foundational completion
- **Polish (Phase 4)**: Depends on User Story 1 completion

### User Story Dependencies

- **User Story 1**: Depends on Task Model, Storage Service, and Task Service skeleton.

### Within User Story 1

- Tests MUST be written first (T012-T014).
- Service methods (T015-T018) must be implemented before CLI dispatch (T019).
- Main entry point (T020) depends on CLI dispatch.

### Parallel Opportunities

- **Setup**: T003 and T004 can run in parallel.
- **Foundational**: T006 (Test Models) and T008 (Test Storage) can run in parallel.
- **Story 1 Testing**: T012, T013, T014 can run in parallel.

---

## Implementation Strategy

### MVP First (User Story 1)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (Data Model & Storage)
3. Complete Phase 3: User Story 1 (Core CLI Features)
4. **STOP and VALIDATE**: Run `python src/main.py` commands manually to verify.
5. Deploy/Complete.

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
