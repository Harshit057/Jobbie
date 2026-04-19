import { validateEmail, validatePassword } from './helpers'

export interface ValidationResult {
  valid: boolean
  errors: Record<string, string>
}

export function validateSignupForm(data: {
  name: string
  email: string
  password: string
  confirmPassword: string
}): ValidationResult {
  const errors: Record<string, string> = {}

  // Name validation
  if (!data.name || data.name.trim().length < 2) {
    errors.name = 'Name must be at least 2 characters'
  }

  // Email validation
  if (!data.email || !validateEmail(data.email)) {
    errors.email = 'Please enter a valid email address'
  }

  // Password validation
  if (!data.password) {
    errors.password = 'Password is required'
  } else {
    const passwordCheck = validatePassword(data.password)
    if (!passwordCheck.valid) {
      errors.password = passwordCheck.errors[0]
    }
  }

  // Confirm password
  if (data.password !== data.confirmPassword) {
    errors.confirmPassword = 'Passwords do not match'
  }

  return {
    valid: Object.keys(errors).length === 0,
    errors,
  }
}

export function validateLoginForm(data: {
  email: string
  password: string
}): ValidationResult {
  const errors: Record<string, string> = {}

  if (!data.email || !validateEmail(data.email)) {
    errors.email = 'Please enter a valid email address'
  }

  if (!data.password || data.password.length < 1) {
    errors.password = 'Password is required'
  }

  return {
    valid: Object.keys(errors).length === 0,
    errors,
  }
}

export function validatePreferencesForm(data: {
  industries: string[]
  roles: string[]
  locations: string[]
  minSalary: number
}): ValidationResult {
  const errors: Record<string, string> = {}

  if (!data.industries || data.industries.length === 0) {
    errors.industries = 'Select at least one industry'
  }

  if (!data.roles || data.roles.length === 0) {
    errors.roles = 'Select at least one job role'
  }

  if (!data.locations || data.locations.length === 0) {
    errors.locations = 'Select at least one location'
  }

  if (data.minSalary < 0) {
    errors.minSalary = 'Salary must be a positive number'
  }

  return {
    valid: Object.keys(errors).length === 0,
    errors,
  }
}
