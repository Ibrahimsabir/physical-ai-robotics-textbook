# Quickstart Guide: Textbook Generation

## Getting Started

This guide will help you set up and start using the textbook generation system.

### Prerequisites

- Python 3.11+
- Node.js 18+ (for Docusaurus)
- Access to Neon Serverless Postgres
- Access to Qdrant Cloud
- OpenAI API key (for translation and chatbot features)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. **Set up backend environment**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Set up frontend environment**
   ```bash
   cd frontend
   npm install
   ```

4. **Set up Docusaurus documentation site**
   ```bash
   cd docs
   npm install
   ```

### Environment Configuration

Create `.env` files in both backend and frontend directories:

**Backend `.env`**:
```env
DATABASE_URL=your_neon_postgres_url
QDRANT_URL=your_qdrant_cloud_url
QDRANT_API_KEY=your_qdrant_api_key
OPENAI_API_KEY=your_openai_api_key
JWT_SECRET=your_jwt_secret
BETTER_AUTH_SECRET=your_auth_secret
```

**Frontend `.env`**:
```env
VITE_API_BASE_URL=http://localhost:8000/api
VITE_OPENAI_API_KEY=your_openai_api_key
```

### Running the System

1. **Start the backend server**
   ```bash
   cd backend
   python -m src.main
   ```
   The backend will run on `http://localhost:8000`

2. **Start the Docusaurus documentation site**
   ```bash
   cd docs
   npm start
   ```
   The documentation site will run on `http://localhost:3000`

3. **Access the application**
   - Documentation site: `http://localhost:3000`
   - Backend API: `http://localhost:8000`
   - API documentation: `http://localhost:8000/docs`

### Basic Usage

1. **Register as a new user**
   - Navigate to the registration page
   - Provide your profile information (hardware availability, programming skill level, etc.)
   - Complete the registration process

2. **Generate a textbook**
   - Use the API endpoint: `POST /api/textbooks/generate`
   - Provide textbook title, description, and chapter content
   - Wait for the generation to complete

3. **Interact with the chatbot**
   - Navigate to any textbook chapter
   - Use the integrated chat widget to ask questions
   - Get responses based on the textbook content

4. **Personalize content**
   - Click the "🔧 Personalize This Chapter" button
   - Content will adapt based on your profile information

5. **Translate to Urdu**
   - Click the "🌙 Translate to Urdu" button
   - View the translated content in place

### API Examples

**Generate a textbook:**
```bash
curl -X POST http://localhost:8000/api/textbooks/generate \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{
    "title": "Physical AI & Humanoid Robotics",
    "description": "A comprehensive textbook on physical AI and humanoid robotics",
    "chapters": [
      {
        "title": "Introduction to Physical AI",
        "content": "Physical AI is the intersection of artificial intelligence and physical systems...",
        "learning_outcomes": ["Understand basic concepts", "Identify key challenges"],
        "chapter_number": 1
      }
    ]
  }'
```

**Chat with the textbook:**
```bash
curl -X POST http://localhost:8000/api/chat/{textbook_id}/message \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{
    "message": "What is Physical AI?"
  }'
```

### Troubleshooting

- **Database connection errors**: Verify your Neon Postgres URL in the environment variables
- **Qdrant connection errors**: Check your Qdrant Cloud URL and API key
- **Translation not working**: Ensure your OpenAI API key is properly configured
- **Frontend not connecting to backend**: Verify API base URL in frontend environment variables