# API Gateway - Frontend Contract

**Backend**: Python FastAPI (modernized from Java Spring Boot)

This document defines the contract between the frontend (Next.js) and backend (Python FastAPI API Gateway).

## Base URL

- **Development**: `http://localhost:8000/api`
- **Production**: `https://api.jobbie.com/api`

## Authentication

All protected endpoints require a JWT token in the Authorization header:

```
Authorization: Bearer <token>
```

## Common Response Format

### Success Response
```json
{
  "success": true,
  "message": "Operation successful",
  "data": { ... },
  "timestamp": "2026-02-28T10:00:00"
}
```

### Error Response
```json
{
  "success": false,
  "message": "Error message",
  "data": null,
  "timestamp": "2026-02-28T10:00:00"
}
```

## API Endpoints

### 1. User Management

#### Create User
```http
POST /users
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123",
  "firstName": "John",
  "lastName": "Doe",
  "phone": "+1234567890",
  "linkedinUrl": "https://linkedin.com/in/johndoe"
}
```

**Response: 201 Created**
```json
{
  "id": "uuid",
  "email": "user@example.com",
  "firstName": "John",
  "lastName": "Doe",
  "phone": "+1234567890",
  "linkedinUrl": "https://linkedin.com/in/johndoe",
  "createdAt": "2026-02-28T10:00:00",
  "updatedAt": "2026-02-28T10:00:00"
}
```

#### Upload Resume
```http
POST /users/resume
Content-Type: multipart/form-data

userId: "uuid"
file: (binary)
resumeText: "Optional text content"
```

**Response: 200 OK**
```json
{
  "id": "uuid",
  "resumeUrl": "https://...",
  "resumeText": "Parsed resume text",
  "skills": ["Java", "Spring Boot", "React"],
  "currentRole": "Software Engineer",
  "yearsOfExperience": 5
}
```

#### Get User
```http
GET /users/{id}
Authorization: Bearer <token>
```

**Response: 200 OK**
```json
{
  "id": "uuid",
  "email": "user@example.com",
  "firstName": "John",
  "lastName": "Doe",
  "skills": ["Java", "React"],
  "currentRole": "Software Engineer",
  "yearsOfExperience": 5
}
```

---

### 2. Job Preferences

#### Create/Update Preferences
```http
POST /preferences
Content-Type: application/json
Authorization: Bearer <token>

{
  "userId": "uuid",
  "desiredRoles": ["Software Engineer", "Full Stack Developer"],
  "desiredLocations": ["Germany", "Remote"],
  "desiredIndustries": ["Technology", "AI/ML"],
  "salaryMin": "60000",
  "salaryMax": "100000",
  "currency": "EUR",
  "remotePreferred": true,
  "workType": "FULL_TIME",
  "skillsToHighlight": ["Java", "React", "Spring Boot"]
}
```

**Response: 201 Created**
```json
{
  "id": "uuid",
  "userId": "uuid",
  "desiredRoles": ["Software Engineer", "Full Stack Developer"],
  "desiredLocations": ["Germany", "Remote"],
  "desiredIndustries": ["Technology", "AI/ML"],
  "salaryMin": "60000",
  "salaryMax": "100000",
  "currency": "EUR",
  "remotePreferred": true,
  "workType": "FULL_TIME",
  "skillsToHighlight": ["Java", "React", "Spring Boot"],
  "createdAt": "2026-02-28T10:00:00",
  "updatedAt": "2026-02-28T10:00:00"
}
```

#### Get Preferences
```http
GET /preferences/{userId}
Authorization: Bearer <token>
```

**Response: 200 OK** - Same as create response

---

### 3. Company Search

#### Search Companies (POST)
```http
POST /companies/search
Content-Type: application/json
Authorization: Bearer <token>

{
  "location": "Germany",
  "role": "AI Engineer",
  "industry": "Technology",
  "companySize": "MEDIUM",
  "skills": ["Python", "TensorFlow"],
  "keyword": "machine learning",
  "page": 0,
  "limit": 20
}
```

**Response: 200 OK**
```json
{
  "companies": [
    {
      "id": "uuid",
      "name": "TechCorp GmbH",
      "description": "Leading AI and Machine Learning company",
      "industry": "Technology",
      "location": "Berlin, Germany",
      "website": "https://techcorp.com",
      "linkedinUrl": "https://linkedin.com/company/techcorp",
      "companySize": "MEDIUM",
      "openRoles": ["AI Engineer", "ML Engineer"],
      "technologies": ["Python", "TensorFlow", "AWS"],
      "logoUrl": "https://...",
      "matchScore": 95
    }
  ],
  "totalCount": 100,
  "page": 0,
  "limit": 20,
  "totalPages": 5
}
```

#### Search Companies (GET)
```http
GET /companies?location=Germany&role=AI Engineer&page=0&limit=20
Authorization: Bearer <token>
```

**Response: 200 OK** - Same as POST response

---

### 4. Email Generation

#### Generate Email
```http
POST /emails/generate
Content-Type: application/json
Authorization: Bearer <token>

{
  "userId": "uuid",
  "companyId": "uuid",
  "role": "AI Engineer",
  "recipientName": "John Smith",
  "recipientRole": "HR Manager",
  "tone": "PROFESSIONAL",
  "emailType": "APPLICATION",
  "additionalContext": "I saw your posting on LinkedIn"
}
```

**Response: 201 Created**
```json
{
  "id": "uuid",
  "subject": "Application for AI Engineer Position",
  "body": "Dear John Smith,\n\nI am writing to...",
  "recipientName": "John Smith",
  "recipientEmail": null,
  "companyName": "TechCorp GmbH",
  "role": "AI Engineer",
  "status": "DRAFT"
}
```

#### Send Email
```http
POST /emails/send
Content-Type: application/json
Authorization: Bearer <token>

{
  "emailId": "uuid",
  "recipientEmail": "hr@techcorp.com",
  "ccEmails": "manager@techcorp.com",
  "bccEmails": null
}
```

**Response: 200 OK**
```json
{
  "id": "uuid",
  "subject": "Application for AI Engineer Position",
  "body": "Email content...",
  "recipientEmail": "hr@techcorp.com",
  "companyName": "TechCorp GmbH",
  "role": "AI Engineer",
  "status": "SENT"
}
```

---

## Enums and Constants

### Work Type
- `FULL_TIME`
- `PART_TIME`
- `CONTRACT`
- `INTERNSHIP`

### Company Size
- `STARTUP` (1-50 employees)
- `SMALL` (51-200 employees)
- `MEDIUM` (201-1000 employees)
- `LARGE` (1001-5000 employees)
- `ENTERPRISE` (5000+ employees)

### Email Tone
- `PROFESSIONAL`
- `CASUAL`
- `ENTHUSIASTIC`

### Email Type
- `APPLICATION`
- `INQUIRY`
- `FOLLOW_UP`
- `NETWORKING`

---

## Error Codes

| Code | Message | Description |
|------|---------|-------------|
| 400 | Bad Request | Invalid request parameters |
| 401 | Unauthorized | Missing or invalid JWT token |
| 403 | Forbidden | Insufficient permissions |
| 404 | Not Found | Resource not found |
| 409 | Conflict | Resource already exists |
| 422 | Unprocessable Entity | Validation error |
| 500 | Internal Server Error | Server error |

---

## Frontend Integration Example

```typescript
// api/client.ts
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8080/api';

export const createUser = async (userData: CreateUserRequest) => {
  const response = await fetch(`${API_BASE_URL}/users`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(userData),
  });
  
  if (!response.ok) {
    throw new Error('Failed to create user');
  }
  
  return response.json();
};

export const searchCompanies = async (filters: SearchCompaniesRequest) => {
  const token = localStorage.getItem('jwt_token');
  
  const response = await fetch(`${API_BASE_URL}/companies/search`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`,
    },
    body: JSON.stringify(filters),
  });
  
  if (!response.ok) {
    throw new Error('Failed to search companies');
  }
  
  return response.json();
};
```

---

## Development Notes

1. All timestamps are in ISO 8601 format
2. UUIDs are used for all resource IDs
3. Pagination starts at page 0
4. Default page size is 20 items
5. CORS is configured to allow requests from `http://localhost:3000`
6. JWT tokens expire after 24 hours

---

## Changelog

### Version 1.0.0 (2026-02-28)
- Initial API contract definition
- User management endpoints
- Job preference endpoints
- Company search endpoints
- Email generation endpoints
