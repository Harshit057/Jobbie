// User Types
export interface User {
  id: string
  email: string
  name: string
  avatarUrl?: string
  resumeUrl?: string
  createdAt: Date
  updatedAt: Date
}

// Job Preferences
export interface JobPreferences {
  id: string
  userId: string
  industries: string[]
  roles: string[]
  locations: string[]
  minSalary: number
  maxSalary?: number
  employmentType: string[]
  experienceLevel: string
  createdAt: Date
  updatedAt: Date
}

// Company Types
export interface Company {
  id: string
  name: string
  industry: string
  size: 'Startup' | 'Small' | 'Medium' | 'Large' | 'Enterprise'
  location: string
  websiteUrl?: string
  linkedInUrl?: string
  description?: string
  matchScore?: number
  createdAt: Date
  updatedAt: Date
}

// Email Types
export interface Email {
  id: string
  userId: string
  companyId: string
  recipientEmail: string
  recipientName: string
  subject: string
  body: string
  status: 'draft' | 'sent' | 'opened' | 'clicked' | 'replied'
  sentAt?: Date
  openedAt?: Date
  clickedAt?: Date
  repliedAt?: Date
  personalizationScore: number
  createdAt: Date
  updatedAt: Date
}

// Activity Types
export interface Activity {
  id: string
  userId: string
  action: string
  entityType: string
  entityId: string
  metadata?: Record<string, any>
  createdAt: Date
}

// API Response Types
export interface ApiResponse<T> {
  success: boolean
  data?: T
  error?: string
  message?: string
}

// Form Types
export interface SignupFormData {
  email: string
  password: string
  name: string
  confirmPassword: string
}

export interface LoginFormData {
  email: string
  password: string
}

export interface PreferencesFormData {
  industries: string[]
  roles: string[]
  locations: string[]
  minSalary: number
  maxSalary?: number
  employmentType: string[]
  experienceLevel: string
}

// Email Generation Types
export interface EmailGenerationRequest {
  companyId: string
  recipientName: string
  recipientEmail: string
}

export interface EmailGenerationResponse {
  subject: string
  body: string
  personalizationScore: number
}
