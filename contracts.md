# IfalAI Clone - API Contracts

## Frontend-Backend Integration Plan

### Current Mock Data
- **Chat Messages**: Currently using mock responses in ChatWidget.jsx
- **User Profile**: Static data for Ifal Fahri A
- **Navigation**: Static links and actions

### API Endpoints to Implement

#### 1. Chat System
- **POST /api/chat/message**
  - Request: `{ message: string, sessionId: string }`
  - Response: `{ response: string, timestamp: datetime }`
  - Purpose: Handle AI chat interactions

- **GET /api/chat/history/{sessionId}**
  - Response: `{ messages: Array<ChatMessage> }`
  - Purpose: Retrieve chat history for a session

#### 2. Portfolio Data
- **GET /api/profile**
  - Response: `{ name: string, title: string, description: string, skills: Array<string> }`
  - Purpose: Dynamic profile information

- **GET /api/projects**
  - Response: `{ projects: Array<Project> }`
  - Purpose: Portfolio projects (if adding project pages)

#### 3. Analytics/Tracking
- **POST /api/analytics/visit**
  - Request: `{ timestamp: datetime, userAgent: string, page: string }`
  - Purpose: Track page visits

### Database Models

#### ChatMessage
```python
{
  id: ObjectId,
  sessionId: string,
  message: string,
  sender: "user" | "bot",
  timestamp: datetime,
  response_generated: boolean
}
```

#### ProfileData
```python
{
  id: ObjectId,
  name: string,
  title: string,
  description: string,
  skills: Array<string>,
  social_links: Object,
  updated_at: datetime
}
```

### Frontend Changes Required
1. Replace mock chat responses with API calls
2. Add session management for chat
3. Dynamic profile data loading
4. Error handling for API failures

### Backend Implementation Priority
1. Chat system with session management
2. Profile data API
3. Analytics tracking
4. AI integration for intelligent responses