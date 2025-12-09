# Data Model: Textbook Generation

## Entities

### User
- **id**: UUID (Primary Key)
- **email**: String (Unique, Required)
- **name**: String (Required)
- **created_at**: DateTime (Default: now)
- **updated_at**: DateTime (Default: now)

### UserProfile
- **id**: UUID (Primary Key)
- **user_id**: UUID (Foreign Key to User, Unique)
- **hardware_availability**: String (Enum: "none", "basic", "advanced", "professional")
- **programming_skill_level**: String (Enum: "beginner", "intermediate", "advanced", "expert")
- **gpu_ownership**: String (Enum: "none", "consumer", "professional", "datacenter")
- **robotics_familiarity**: String (Enum: "none", "basic", "intermediate", "advanced")
- **learning_pace**: String (Enum: "slow", "normal", "fast")
- **created_at**: DateTime (Default: now)
- **updated_at**: DateTime (Default: now)

### Textbook
- **id**: UUID (Primary Key)
- **title**: String (Required)
- **description**: Text
- **author_id**: UUID (Foreign Key to User)
- **is_published**: Boolean (Default: false)
- **created_at**: DateTime (Default: now)
- **updated_at**: DateTime (Default: now)

### Chapter
- **id**: UUID (Primary Key)
- **textbook_id**: UUID (Foreign Key to Textbook)
- **title**: String (Required)
- **content**: Text (Required)
- **learning_outcomes**: JSON (Array of strings)
- **chapter_number**: Integer (Required)
- **created_at**: DateTime (Default: now)
- **updated_at**: DateTime (Default: now)

### Exercise
- **id**: UUID (Primary Key)
- **chapter_id**: UUID (Foreign Key to Chapter)
- **title**: String (Required)
- **description**: Text (Required)
- **difficulty_level**: String (Enum: "easy", "medium", "hard")
- **created_at**: DateTime (Default: now)
- **updated_at**: DateTime (Default: now)

### MCQ
- **id**: UUID (Primary Key)
- **chapter_id**: UUID (Foreign Key to Chapter)
- **question**: Text (Required)
- **options**: JSON (Array of strings, Required)
- **correct_answer**: String (Required)
- **explanation**: Text
- **created_at**: DateTime (Default: now)
- **updated_at**: DateTime (Default: now)

### GlossaryTerm
- **id**: UUID (Primary Key)
- **chapter_id**: UUID (Foreign Key to Chapter)
- **term**: String (Required)
- **definition**: Text (Required)
- **created_at**: DateTime (Default: now)
- **updated_at**: DateTime (Default: now)

### ChatSession
- **id**: UUID (Primary Key)
- **user_id**: UUID (Foreign Key to User, Optional for anonymous)
- **textbook_id**: UUID (Foreign Key to Textbook)
- **created_at**: DateTime (Default: now)

### ChatMessage
- **id**: UUID (Primary Key)
- **session_id**: UUID (Foreign Key to ChatSession)
- **role**: String (Enum: "user", "assistant")
- **content**: Text (Required)
- **timestamp**: DateTime (Default: now)

## Relationships

- User → UserProfile (One-to-One)
- User → Textbook (One-to-Many)
- Textbook → Chapter (One-to-Many)
- Chapter → Exercise (One-to-Many)
- Chapter → MCQ (One-to-Many)
- Chapter → GlossaryTerm (One-to-Many)
- User → ChatSession (One-to-Many, Optional)
- Textbook → ChatSession (One-to-Many)
- ChatSession → ChatMessage (One-to-Many)

## Validation Rules

- User email must be valid email format
- UserProfile must have all required background information fields
- Chapter numbers within a textbook must be unique
- MCQ options must have at least 2 options
- User must be authenticated to create textbooks (except for public/shared ones)

## State Transitions

- Textbook: draft → published (when author decides to publish)
- User: unauthenticated → authenticated (when login successful)