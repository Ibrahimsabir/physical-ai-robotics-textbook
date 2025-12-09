# Implementation Plan: Textbook Generation

**Branch**: `001-textbook-generation` | **Date**: 2025-12-09 | **Spec**: [link]
**Input**: Feature specification from `/specs/001-textbook-generation/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

The textbook generation feature will create a complete Docusaurus-based textbook with integrated RAG chatbot, authentication, and personalization capabilities. The system will generate structured educational content with chapters, learning outcomes, diagrams, code samples, exercises, and assessments. It will include a backend with FastAPI, Neon Postgres for authentication and profiles, and Qdrant for vector storage for the RAG chatbot. The frontend will be integrated into Docusaurus with React components for chat functionality and personalization.

## Technical Context

**Language/Version**: Python 3.11 for backend services, JavaScript/TypeScript for frontend components
**Primary Dependencies**: Docusaurus, FastAPI, Neon Postgres, Qdrant Cloud, Better-Auth, OpenAI ChatKit SDK
**Storage**: Neon Serverless Postgres for user profiles and auth, Qdrant Cloud for vector storage of textbook content
**Testing**: pytest for backend, Jest for frontend components
**Target Platform**: Web application (Linux server deployment)
**Project Type**: Web application (frontend + backend)
**Performance Goals**: Textbook generation completes in under 5 minutes for 8 chapters, RAG responses under 3 seconds
**Constraints**: Must support Docusaurus integration, maintain Panaversity style compatibility, support Urdu translation
**Scale/Scope**: Support 1000+ concurrent users for chatbot, handle textbook content of 100+ chapters

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Based on the constitution file for Physical AI & Humanoid Robotics project:
- All textbook content must follow Panaversity style
- Must implement complete Docusaurus book structure with /docs, /sidebar.js, /docusaurus.config.js, /src/pages, and /static/img
- Must include RAG chatbot with FastAPI backend, Qdrant vector store, Neon Postgres for auth and profiles
- Must implement Better-Auth with signup forms collecting user background
- Must include personalization system with '🔧 Personalize This Chapter' button
- Must include Urdu translation engine with '🌙 Translate to Urdu' button
- Must create at least 4 reusable Claude Code Subagents and required Skills

## Project Structure

### Documentation (this feature)
```text
specs/001-textbook-generation/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)
```text
backend/
├── src/
│   ├── models/
│   │   ├── user.py
│   │   ├── profile.py
│   │   ├── chapter.py
│   │   └── textbook.py
│   ├── services/
│   │   ├── auth_service.py
│   │   ├── textbook_generation_service.py
│   │   ├── rag_service.py
│   │   ├── personalization_service.py
│   │   └── translation_service.py
│   ├── api/
│   │   ├── auth_routes.py
│   │   ├── textbook_routes.py
│   │   ├── chat_routes.py
│   │   ├── personalization_routes.py
│   │   └── translation_routes.py
│   └── main.py
└── tests/
    ├── contract/
    ├── integration/
    └── unit/

frontend/
├── src/
│   ├── components/
│   │   ├── chatbot/
│   │   ├── personalization/
│   │   └── translation/
│   ├── pages/
│   └── services/
├── static/
│   └── img/
└── tests/

docs/
├── docs/
├── src/
│   ├── pages/
│   └── components/
├── static/
│   └── img/
├── sidebar.js
└── docusaurus.config.js
```

**Structure Decision**: Web application structure with separate backend and frontend services, with Docusaurus documentation site that integrates the textbook content and frontend components.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |