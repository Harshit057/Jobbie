import { useState, useCallback } from 'react'

export interface User {
  id: string
  email: string
  name: string
  resumeUrl?: string
  jobPreferences?: {
    industries: string[]
    roles: string[]
    locations: string[]
    minSalary: number
  }
}

export function useAuth() {
  const [user, setUser] = useState<User | null>(null)
  const [loading, setLoading] = useState(false)

  const signup = useCallback(async (email: string, password: string, name: string) => {
    setLoading(true)
    try {
      // Simulated API call
      const response = await fetch('/api/auth/signup', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, password, name }),
      })
      const data = await response.json()
      setUser(data.user)
      return data
    } catch (error) {
      throw error
    } finally {
      setLoading(false)
    }
  }, [])

  const login = useCallback(async (email: string, password: string) => {
    setLoading(true)
    try {
      const response = await fetch('/api/auth/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, password }),
      })
      const data = await response.json()
      setUser(data.user)
      return data
    } catch (error) {
      throw error
    } finally {
      setLoading(false)
    }
  }, [])

  const logout = useCallback(async () => {
    setLoading(true)
    try {
      await fetch('/api/auth/logout', { method: 'POST' })
      setUser(null)
    } catch (error) {
      throw error
    } finally {
      setLoading(false)
    }
  }, [])

  return { user, loading, signup, login, logout }
}
