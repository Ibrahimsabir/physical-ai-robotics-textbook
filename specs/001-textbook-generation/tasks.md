---
description: "Task list for textbook generation feature implementation"
---

# Tasks: Textbook Generation

**Input**: Design documents from `/specs/001-textbook-generation/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions
- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure with backend, frontend, and docs directories
- [X] T002 [P] Initialize backend with FastAPI dependencies in backend/requirements.txt
- [X] T003 [P] Initialize frontend with Docusaurus dependencies in docs/package.json
- [X] T004 [P] Initialize documentation site in docs/ with proper structure

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Setup database schema and migrations framework for Neon Postgres
- [ ] T006 [P] Implement authentication/authorization framework with Better-Auth
- [X] T007 [P] Setup API routing and middleware structure in backend/src/main.py
- [X] T008 Create base models/entities that all stories depend on in backend/src/models/
- [X] T009 Configure error handling and logging infrastructure in backend/src/utils/
- [X] T010 Setup environment configuration management with .env files
- [ ] T011 Configure Qdrant Cloud connection for vector storage
- [ ] T012 Setup OpenAI API integration for translation and chatbot features

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Generate Complete Docusaurus Book Structure (Priority: P1) 🎯 MVP

**Goal**: Create a complete Docusaurus-based textbook with all necessary components including chapters, learning outcomes, diagrams, code samples, exercises, glossary, and MCQs

**Independent Test**: Can be fully tested by running the generation command and verifying that a complete Docusaurus book structure is created with all specified content types in the appropriate directories

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T013 [P] [US1] Contract test for POST /api/textbooks/generate endpoint in backend/tests/contract/test_textbook_generation.py
- [ ] T014 [P] [US1] Integration test for textbook generation user journey in backend/tests/integration/test_textbook_generation_flow.py

### Implementation for User Story 1

- [X] T015 [P] [US1] Create Textbook model in backend/src/models/textbook.py
- [X] T016 [P] [US1] Create Chapter model in backend/src/models/chapter.py
- [X] T017 [P] [US1] Create Exercise model in backend/src/models/exercise.py
- [X] T018 [P] [US1] Create MCQ model in backend/src/models/mcq.py
- [X] T019 [P] [US1] Create GlossaryTerm model in backend/src/models/glossary_term.py
- [X] T020 [US1] Implement TextbookGenerationService in backend/src/services/textbook_generation_service.py
- [X] T021 [US1] Implement Chapter generation logic with learning outcomes, exercises, MCQs, and glossary in backend/src/services/textbook_generation_service.py
- [X] T022 [US1] Implement Docusaurus structure generation with /docs, sidebar.js, docusaurus.config.js in backend/src/services/textbook_generation_service.py
- [X] T023 [US1] Implement POST /api/textbooks/generate endpoint in backend/src/api/textbook_routes.py
- [X] T024 [US1] Add validation and error handling for textbook generation in backend/src/api/textbook_routes.py
- [ ] T025 [US1] Generate appropriate diagrams using Mermaid in backend/src/services/textbook_generation_service.py
- [ ] T026 [US1] Ensure Panaversity style compatibility in generated content
- [X] T027 [US1] Add logging for textbook generation operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - Integrate RAG Chatbot with Textbook (Priority: P2)

**Goal**: Provide an integrated chatbot that can answer questions about the textbook content using retrieval-augmented generation (RAG)

**Independent Test**: Can be tested by generating a textbook with the chatbot feature and verifying that the chatbot can accurately answer questions based on the textbook content

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T028 [P] [US2] Contract test for POST /api/chat/{textbook_id}/message endpoint in backend/tests/contract/test_chatbot.py
- [ ] T029 [P] [US2] Integration test for RAG chatbot user journey in backend/tests/integration/test_chatbot_flow.py

### Implementation for User Story 2

- [X] T030 [P] [US2] Create ChatSession model in backend/src/models/chat_session.py
- [X] T031 [P] [US2] Create ChatMessage model in backend/src/models/chat_message.py
- [X] T032 [US2] Implement RAGService with Qdrant vector storage in backend/src/services/rag_service.py
- [X] T033 [US2] Implement textbook content embedding and storage in Qdrant in backend/src/services/rag_service.py
- [X] T034 [US2] Implement POST /api/chat/{textbook_id}/message endpoint in backend/src/api/chat_routes.py
- [X] T035 [US2] Implement GET /api/chat/{textbook_id}/session/{session_id} endpoint in backend/src/api/chat_routes.py
- [X] T036 [US2] Create React chatbot component for frontend/src/components/chatbot/ChatWidget.jsx
- [ ] T037 [US2] Integrate chatbot component into Docusaurus textbook pages
- [ ] T038 [US2] Add streaming support for chat responses using OpenAI ChatKit SDK
- [ ] T039 [US2] Add tool calling capabilities for enhanced chatbot functionality
- [X] T040 [US2] Add logging for chatbot operations

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Implement User Authentication and Profiling (Priority: P3)

**Goal**: Provide authentication and user profiling capabilities that collect background information (hardware availability, programming skill level, GPU ownership, robotics familiarity)

**Independent Test**: Can be tested by registering a new user and verifying that their profile information is collected and stored properly

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T041 [P] [US3] Contract test for POST /api/auth/register endpoint in backend/tests/contract/test_auth.py
- [ ] T042 [P] [US3] Integration test for user registration with profile collection in backend/tests/integration/test_auth_flow.py

### Implementation for User Story 3

- [X] T043 [P] [US3] Create User model in backend/src/models/user.py
- [X] T044 [P] [US3] Create UserProfile model in backend/src/models/profile.py
- [X] T045 [US3] Implement Better-Auth integration with profile collection in backend/src/services/auth_service.py
- [X] T046 [US3] Implement POST /api/auth/register endpoint with profile collection in backend/src/api/auth_routes.py
- [X] T047 [US3] Implement POST /api/auth/login endpoint in backend/src/api/auth_routes.py
- [X] T048 [US3] Create React registration form component in frontend/src/components/auth/RegistrationForm.jsx
- [X] T049 [US3] Implement personalization service that adapts content based on profile in backend/src/services/personalization_service.py
- [X] T050 [US3] Implement POST /api/chapters/{chapter_id}/personalize endpoint in backend/src/api/personalization_routes.py
- [X] T051 [US3] Add "🔧 Personalize This Chapter" button to Docusaurus chapter pages
- [X] T052 [US3] Add logging for authentication and profiling operations

**Checkpoint**: All user stories should now be independently functional

---
## Phase 6: Additional Features - Urdu Translation Engine

**Goal**: Implement Urdu translation feature that can convert textbook content to Urdu

**Independent Test**: Can be tested by sending chapter content for translation and verifying the Urdu output

### Tests for Translation Feature (OPTIONAL - only if tests requested) ⚠️

- [ ] T053 [P] [US4] Contract test for POST /api/chapters/{chapter_id}/translate endpoint in backend/tests/contract/test_translation.py
- [ ] T054 [P] [US4] Integration test for Urdu translation functionality in backend/tests/integration/test_translation_flow.py

### Implementation for Translation Feature

- [X] T055 [US4] Implement translation service using LLM in backend/src/services/translation_service.py
- [X] T056 [US4] Implement POST /api/chapters/{chapter_id}/translate endpoint in backend/src/api/translation_routes.py
- [X] T057 [US4] Add "🌙 Translate to Urdu" button to Docusaurus chapter pages
- [X] T058 [US4] Create React translation component in frontend/src/components/translation/TranslationToggle.jsx
- [X] T059 [US4] Preserve formatting during Urdu translation

**Checkpoint**: All core features should now be functional

---
## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T060 [P] Documentation updates in docs/
- [ ] T061 Code cleanup and refactoring
- [ ] T062 Performance optimization across all stories
- [ ] T063 [P] Additional unit tests (if requested) in backend/tests/unit/
- [ ] T064 Security hardening
- [ ] T065 Run quickstart.md validation
- [ ] T066 Create Claude Code Subagents: Chapter Writer, Code Generator, Diagram Agent, RAG Engineer
- [ ] T067 Create Skills: extractTopics, summarizeChapter, generateExercises, personalizeContent, translateToUrdu

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for POST /api/textbooks/generate endpoint in backend/tests/contract/test_textbook_generation.py"
Task: "Integration test for textbook generation user journey in backend/tests/integration/test_textbook_generation_flow.py"

# Launch all models for User Story 1 together:
Task: "Create Textbook model in backend/src/models/textbook.py"
Task: "Create Chapter model in backend/src/models/chapter.py"
Task: "Create Exercise model in backend/src/models/exercise.py"
Task: "Create MCQ model in backend/src/models/mcq.py"
Task: "Create GlossaryTerm model in backend/src/models/glossary_term.py"
```

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence