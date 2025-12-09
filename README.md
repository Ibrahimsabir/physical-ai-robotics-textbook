# Physical AI & Humanoid Robotics Textbook Generator

This project generates complete Docusaurus-based textbooks with integrated RAG chatbot, authentication, and personalization capabilities for the course "Physical AI & Humanoid Robotics: From Digital Intelligence to Embodied Systems".

## Features

- **Complete Docusaurus Book Generation**: Creates structured textbooks with chapters, learning outcomes, diagrams, code samples, exercises, glossary, and MCQs
- **RAG Chatbot**: Integrated chatbot that answers questions based on textbook content using retrieval-augmented generation
- **User Authentication & Profiling**: Better-Auth integration with collection of user background information
- **Content Personalization**: Adapts content based on user profile (skill level, hardware, learning pace)
- **Urdu Translation**: Translates textbook content to Urdu with formatting preservation
- **Panaversity Style**: Follows the Panaversity style similar to https://ai-native.panaversity.org

## Technology Stack

- **Backend**: Python 3.11 with FastAPI
- **Frontend**: Docusaurus for documentation site
- **Database**: Neon Serverless Postgres
- **Vector Storage**: Qdrant Cloud
- **AI Integration**: OpenAI API
- **Authentication**: Better-Auth

## Setup

1. Clone the repository
2. Set up the backend:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```
4. Set up the documentation site:
   ```bash
   cd docs
   npm install
   npm start
   ```

## API Endpoints

- `POST /api/textbooks/generate` - Generate a complete textbook
- `POST /api/auth/register` - Register a new user with profile
- `POST /api/auth/login` - Authenticate user
- `POST /api/chat/{textbook_id}/message` - Chat with textbook content
- `POST /api/chapters/{chapter_id}/personalize` - Personalize chapter content
- `POST /api/chapters/{chapter_id}/translate` - Translate chapter to Urdu

## Architecture

The system follows a microservice architecture with separate backend and frontend services:

```
backend/
├── src/
│   ├── models/          # Database models
│   ├── services/        # Business logic
│   ├── api/            # API endpoints
│   └── utils/          # Utilities
└── tests/              # Test files

docs/                   # Docusaurus documentation site
├── docs/              # Textbook content
├── src/               # Custom components
├── static/            # Static assets
├── sidebar.js         # Navigation configuration
└── docusaurus.config.js # Site configuration
```

## Environment Variables

Create a `.env` file in the backend directory with the following variables:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/textbook_db
QDRANT_URL=https://your-cluster-url.qdrant.tech
QDRANT_API_KEY=your_qdrant_api_key
OPENAI_API_KEY=your_openai_api_key
JWT_SECRET=your_jwt_secret_key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
BETTER_AUTH_SECRET=your_better_auth_secret
APP_ENV=development
PORT=8000
```

## Running the Application

1. Start the backend:
   ```bash
   cd backend
   python -m src.main
   ```
   The backend will run on `http://localhost:8000`

2. Start the documentation site:
   ```bash
   cd docs
   npm start
   ```
   The documentation site will run on `http://localhost:3000`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.