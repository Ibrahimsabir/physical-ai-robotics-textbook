<!--
Sync Impact Report:
- Version change: N/A → 1.0.0
- Added principles: Complete Docusaurus Book Generation, Full-Stack AI-Native Implementation, Authentication & User Profiling, Personalization System, Urdu Translation Engine, Subagents & Skills Architecture
- Added sections: Technology Stack Requirements, Development Workflow & Deployment
- Templates requiring updates: ✅ All checked and aligned
- Follow-up TODOs: None
-->
# Physical AI & Humanoid Robotics: From Digital Intelligence to Embodied Systems Constitution

## Core Principles

### Complete Docusaurus Book Generation
Every book project must generate a complete Docusaurus structure with /docs, /sidebar.js, /docusaurus.config.js, /src/pages, and /static/img directories; All content must follow Panaversity style and be fully compatible with Docusaurus; Every chapter must include learning outcomes, diagrams, code samples, hands-on exercises, glossary, and MCQs

### Full-Stack AI-Native Implementation
Every book must include a complete RAG chatbot with FastAPI backend, Qdrant vector store, Neon Postgres for auth and profiles, and React frontend; All components must use OpenAI ChatKit SDK with streaming and tool calling capabilities

### Authentication & User Profiling (NON-NEGOTIABLE)
Every system must implement Better-Auth with signup forms collecting user background (hardware availability, programming skill level, GPU ownership, robotics familiarity); All user data must be stored in Neon Postgres following GDPR compliance

### Personalization System
Every chapter must include a '🔧 Personalize This Chapter' button that rewrites content based on user profile (skill level, hardware, learning pace); Backend routes and frontend React components must be generated and integrated with Docusaurus

### Urdu Translation Engine
Every chapter must include a '🌙 Translate to Urdu' button that sends content to backend for LLM translation and displays output in-place; Backend routes and frontend components must be fully implemented

### Subagents & Skills Architecture
At least 4 reusable Claude Code Subagents must be created (Chapter Writer, Code Generator, Diagram Agent, RAG Engineer) plus Skills for extractTopics, summarizeChapter, generateExercises, personalizeContent, and translateToUrdu

## Technology Stack Requirements
Mandatory technologies: Docusaurus for documentation, FastAPI for backend, Neon Serverless Postgres for database, Qdrant Cloud for vector storage, Better-Auth for authentication, OpenAI ChatKit SDK for chat interface, GitHub Pages for deployment. No alternative technologies without explicit architectural review.

## Development Workflow & Deployment
Every change must ensure the repo remains buildable; GitHub repo setup with proper structure; Deployment on GitHub Pages or Vercel for frontend, Render/Railway for backend; Connection to Qdrant Cloud & Neon databases; Clean README.md and 90-second demo script preparation required

## Governance
All PRs must verify buildability and Docusaurus compatibility; All chapters must follow Panaversity style; Code must be compatible with provided technology stack; All user profile data must be properly stored in Neon Postgres; Deployment configurations must be validated before merge; Every feature must include proper error handling and observability

**Version**: 1.0.0 | **Ratified**: 2025-12-09 | **Last Amended**: 2025-12-09