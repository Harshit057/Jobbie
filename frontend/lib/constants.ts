// Industries
export const INDUSTRIES = [
  'Technology',
  'Finance',
  'Healthcare',
  'Education',
  'Retail',
  'Manufacturing',
  'Real Estate',
  'Transportation',
  'Telecommunications',
  'Media & Entertainment',
  'Energy',
  'Automotive',
  'Aerospace & Defense',
  'Hospitality',
  'Food & Beverage',
  'Construction',
  'Agriculture',
  'AI/ML',
  'SaaS',
  'E-commerce',
]

// Job Roles
export const JOB_ROLES = [
  'Software Engineer',
  'Product Manager',
  'Data Scientist',
  'UX Designer',
  'DevOps Engineer',
  'Backend Engineer',
  'Frontend Engineer',
  'Full Stack Engineer',
  'ML Engineer',
  'QA Engineer',
  'Solutions Architect',
  'Engineering Manager',
  'Technical Lead',
  'Product Designer',
  'Growth Manager',
]

// Company Sizes
export const COMPANY_SIZES = [
  'Startup (1-50)',
  'Small (50-200)',
  'Medium (200-1000)',
  'Large (1000-10000)',
  'Enterprise (10000+)',
]

// Employment Types
export const EMPLOYMENT_TYPES = [
  'Full-time',
  'Part-time',
  'Contract',
  'Temporary',
  'Internship',
]

// Experience Levels
export const EXPERIENCE_LEVELS = [
  'Entry Level (0-2 years)',
  'Mid Level (2-5 years)',
  'Senior (5-10 years)',
  'Lead/Manager (10+ years)',
]

// US Locations (Top 20)
export const US_LOCATIONS = [
  'San Francisco, CA',
  'New York, NY',
  'Los Angeles, CA',
  'Seattle, WA',
  'Boston, MA',
  'Austin, TX',
  'Denver, CO',
  'Chicago, IL',
  'Miami, FL',
  'Dallas, TX',
  'Portland, OR',
  'Atlanta, GA',
  'Phoenix, AZ',
  'Washington, DC',
  'Las Vegas, NV',
  'Salt Lake City, UT',
  'Minneapolis, MN',
  'Houston, TX',
  'Philadelphia, PA',
  'Remote',
]

// Salary Ranges
export const SALARY_RANGES = [
  { label: '$0 - $50K', value: 0 },
  { label: '$50K - $75K', value: 50000 },
  { label: '$75K - $100K', value: 75000 },
  { label: '$100K - $150K', value: 100000 },
  { label: '$150K - $200K', value: 150000 },
  { label: '$200K+', value: 200000 },
]

// API Configuration
export const API_CONFIG = {
  baseUrl: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:3000/api',
  timeout: 30000,
  retries: 3,
}

// App Configuration
export const APP_CONFIG = {
  name: 'OutreachAI',
  description: 'AI-powered job outreach engine',
  version: '1.0.0',
  author: 'OutreachAI Team',
}

// Toast Messages
export const TOAST_MESSAGES = {
  emailSent: 'Email sent successfully!',
  emailFailed: 'Failed to send email. Please try again.',
  preferencesUpdated: 'Preferences updated successfully!',
  resumeUploaded: 'Resume uploaded successfully!',
  settingsSaved: 'Settings saved successfully!',
  error: 'An error occurred. Please try again.',
}

// UI Constants
export const UI_CONFIG = {
  itemsPerPage: 10,
  debounceDelay: 300,
  toastDuration: 3000,
}
