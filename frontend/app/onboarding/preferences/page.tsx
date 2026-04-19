'use client'

import { Button } from '@/components/ui/button'
import { useState } from 'react'
import Link from 'next/link'
import { useRouter } from 'next/navigation'
import { ArrowRight, Zap, ChevronDown } from 'lucide-react'

export default function PreferencesPage() {
  const [preferences, setPreferences] = useState({
    industries: [] as string[],
    jobTitles: [] as string[],
    companySizes: [] as string[],
    locations: [] as string[],
    remotePreference: 'any',
    experienceLevel: 'any',
  })
  const [loading, setLoading] = useState(false)
  const router = useRouter()

  const industries = ['Technology', 'Finance', 'Healthcare', 'E-commerce', 'SaaS', 'AI/ML', 'Startups', 'Enterprise']
  const jobTitles = ['Software Engineer', 'Product Manager', 'Data Scientist', 'Designer', 'DevOps', 'Full-stack', 'Backend', 'Frontend']
  const companySizes = ['Startup (1-50)', 'Small (51-200)', 'Medium (201-1000)', 'Large (1000+)']
  const locations = ['Remote', 'San Francisco', 'New York', 'Austin', 'Seattle', 'Los Angeles', 'London', 'Toronto']
  const remoteOptions = ['Remote', 'Hybrid', 'On-site', 'Any']
  const experienceOptions = ['Intern', 'Junior (0-2y)', 'Mid (2-5y)', 'Senior (5-10y)', 'Lead (10+y)', 'Any']

  const toggleSelection = (key: keyof typeof preferences, value: string) => {
    const arr = preferences[key] as string[]
    if (arr.includes(value)) {
      setPreferences(prev => ({
        ...prev,
        [key]: arr.filter(item => item !== value),
      }))
    } else {
      setPreferences(prev => ({
        ...prev,
        [key]: [...arr, value],
      }))
    }
  }

  const handleContinue = async () => {
    setLoading(true)
    try {
      // Simulate saving preferences
      await new Promise(resolve => setTimeout(resolve, 1000))
      router.push('/dashboard')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-background via-background to-muted/20">
      {/* Navigation */}
      <nav className="border-b border-border/40 backdrop-blur-sm sticky top-0 z-50 bg-background/95">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex items-center justify-between">
          <Link href="/" className="flex items-center gap-2 group">
            <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-primary to-accent flex items-center justify-center">
              <Zap className="w-5 h-5 text-primary-foreground" />
            </div>
            <span className="text-xl font-bold bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent group-hover:opacity-80 transition-opacity">
              OutreachAI
            </span>
          </Link>
        </div>
      </nav>

      {/* Content */}
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        {/* Progress indicator */}
        <div className="flex gap-4 mb-12">
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-full bg-green-600 text-white flex items-center justify-center text-sm font-semibold">
              ✓
            </div>
            <span className="text-sm font-medium text-foreground">Resume</span>
          </div>
          <div className="flex-1 h-1 bg-primary rounded-full mt-4" />
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-full bg-primary text-primary-foreground flex items-center justify-center text-sm font-semibold">
              2
            </div>
            <span className="text-sm font-medium text-foreground">Preferences</span>
          </div>
        </div>

        {/* Main content */}
        <div className="max-w-2xl">
          <div className="space-y-8">
            <div className="space-y-2">
              <h1 className="text-4xl font-bold text-foreground">Tell us about your ideal role</h1>
              <p className="text-lg text-muted-foreground">
                Help us find the perfect companies and opportunities for you. You can adjust these later.
              </p>
            </div>

            <div className="space-y-8">
              {/* Industries */}
              <div className="space-y-4">
                <div>
                  <h3 className="text-lg font-semibold text-foreground mb-3">Industries</h3>
                  <p className="text-sm text-muted-foreground mb-4">Which industries interest you?</p>
                </div>
                <div className="grid grid-cols-2 gap-3">
                  {industries.map(industry => (
                    <button
                      key={industry}
                      onClick={() => toggleSelection('industries', industry)}
                      className={`p-3 rounded-lg border-2 font-medium transition-all text-center ${
                        preferences.industries.includes(industry)
                          ? 'border-primary bg-primary/10 text-primary'
                          : 'border-border/50 text-foreground hover:border-primary/50'
                      }`}
                    >
                      {industry}
                    </button>
                  ))}
                </div>
              </div>

              {/* Job Titles */}
              <div className="space-y-4">
                <div>
                  <h3 className="text-lg font-semibold text-foreground mb-3">Job Titles</h3>
                  <p className="text-sm text-muted-foreground mb-4">What roles are you interested in?</p>
                </div>
                <div className="grid grid-cols-2 gap-3">
                  {jobTitles.map(title => (
                    <button
                      key={title}
                      onClick={() => toggleSelection('jobTitles', title)}
                      className={`p-3 rounded-lg border-2 font-medium transition-all text-center ${
                        preferences.jobTitles.includes(title)
                          ? 'border-primary bg-primary/10 text-primary'
                          : 'border-border/50 text-foreground hover:border-primary/50'
                      }`}
                    >
                      {title}
                    </button>
                  ))}
                </div>
              </div>

              {/* Company Sizes */}
              <div className="space-y-4">
                <div>
                  <h3 className="text-lg font-semibold text-foreground mb-3">Company Size</h3>
                  <p className="text-sm text-muted-foreground mb-4">What size companies appeal to you?</p>
                </div>
                <div className="grid grid-cols-2 gap-3">
                  {companySizes.map(size => (
                    <button
                      key={size}
                      onClick={() => toggleSelection('companySizes', size)}
                      className={`p-3 rounded-lg border-2 font-medium transition-all text-center ${
                        preferences.companySizes.includes(size)
                          ? 'border-primary bg-primary/10 text-primary'
                          : 'border-border/50 text-foreground hover:border-primary/50'
                      }`}
                    >
                      {size}
                    </button>
                  ))}
                </div>
              </div>

              {/* Locations */}
              <div className="space-y-4">
                <div>
                  <h3 className="text-lg font-semibold text-foreground mb-3">Preferred Locations</h3>
                  <p className="text-sm text-muted-foreground mb-4">Where would you like to work?</p>
                </div>
                <div className="grid grid-cols-2 gap-3">
                  {locations.map(location => (
                    <button
                      key={location}
                      onClick={() => toggleSelection('locations', location)}
                      className={`p-3 rounded-lg border-2 font-medium transition-all text-center ${
                        preferences.locations.includes(location)
                          ? 'border-primary bg-primary/10 text-primary'
                          : 'border-border/50 text-foreground hover:border-primary/50'
                      }`}
                    >
                      {location}
                    </button>
                  ))}
                </div>
              </div>

              {/* Remote Preference */}
              <div className="space-y-4">
                <div>
                  <h3 className="text-lg font-semibold text-foreground mb-3">Work Arrangement</h3>
                  <p className="text-sm text-muted-foreground mb-4">What work arrangement do you prefer?</p>
                </div>
                <div className="grid grid-cols-2 gap-3">
                  {remoteOptions.map(option => (
                    <button
                      key={option}
                      onClick={() => setPreferences(prev => ({ ...prev, remotePreference: option }))}
                      className={`p-3 rounded-lg border-2 font-medium transition-all text-center ${
                        preferences.remotePreference === option
                          ? 'border-primary bg-primary/10 text-primary'
                          : 'border-border/50 text-foreground hover:border-primary/50'
                      }`}
                    >
                      {option}
                    </button>
                  ))}
                </div>
              </div>

              {/* Experience Level */}
              <div className="space-y-4">
                <div>
                  <h3 className="text-lg font-semibold text-foreground mb-3">Experience Level</h3>
                  <p className="text-sm text-muted-foreground mb-4">What's your experience level?</p>
                </div>
                <div className="grid grid-cols-2 gap-3">
                  {experienceOptions.map(option => (
                    <button
                      key={option}
                      onClick={() => setPreferences(prev => ({ ...prev, experienceLevel: option }))}
                      className={`p-3 rounded-lg border-2 font-medium transition-all text-center ${
                        preferences.experienceLevel === option
                          ? 'border-primary bg-primary/10 text-primary'
                          : 'border-border/50 text-foreground hover:border-primary/50'
                      }`}
                    >
                      {option}
                    </button>
                  ))}
                </div>
              </div>
            </div>

            <div className="flex gap-3 pt-6">
              <Link href="/onboarding/resume" className="flex-1">
                <Button variant="outline" className="w-full h-12 font-medium">
                  Back
                </Button>
              </Link>
              <Button
                onClick={handleContinue}
                disabled={loading}
                className="flex-1 h-12 bg-primary hover:bg-primary/90 text-primary-foreground font-medium gap-2"
              >
                {loading ? 'Creating dashboard...' : 'Complete Setup'}
                {!loading && <ArrowRight className="w-4 h-4" />}
              </Button>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
