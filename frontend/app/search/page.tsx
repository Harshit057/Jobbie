'use client'

import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import Link from 'next/link'
import { Search as SearchIcon, Filter, Mail, Star, TrendingUp } from 'lucide-react'
import { useState } from 'react'
import Sidebar from '@/components/layout/Sidebar'

export default function SearchPage() {
  const [searchQuery, setSearchQuery] = useState('')
  const [sortBy, setSortBy] = useState('match')
  const [sidebarOpen, setSidebarOpen] = useState(true)

  const companies = [
    {
      id: 1,
      name: 'TechCorp Industries',
      industry: 'Technology',
      size: 'Large (1000+)',
      location: 'San Francisco, CA',
      description: 'Leading software solutions provider',
      matchScore: 95,
      reasoning: 'Perfect fit for your background and preferences',
      website: 'techcorp.com',
    },
    {
      id: 2,
      name: 'DataFlow AI',
      industry: 'AI/ML',
      size: 'Startup (1-50)',
      location: 'Remote',
      description: 'AI-powered data analytics startup',
      matchScore: 88,
      reasoning: 'Matches your AI/ML interests and remote preference',
      website: 'dataflowai.com',
    },
    {
      id: 3,
      name: 'CloudServices Inc',
      industry: 'SaaS',
      size: 'Medium (201-1000)',
      location: 'Seattle, WA',
      description: 'Enterprise cloud infrastructure provider',
      matchScore: 82,
      reasoning: 'Great company size fit and tech stack alignment',
      website: 'cloudservices.com',
    },
    {
      id: 4,
      name: 'FinanceHub',
      industry: 'Finance',
      size: 'Large (1000+)',
      location: 'New York, NY',
      description: 'Fintech innovation leader',
      matchScore: 79,
      reasoning: 'Strong match on experience level and interests',
      website: 'financehub.io',
    },
    {
      id: 5,
      name: 'StartupStudio',
      industry: 'Technology',
      size: 'Startup (1-50)',
      location: 'Austin, TX',
      description: 'Venture-backed startup incubator',
      matchScore: 75,
      reasoning: 'Early-stage opportunities match your criteria',
      website: 'startupstudio.co',
    },
    {
      id: 6,
      name: 'DesignCo',
      industry: 'Design',
      size: 'Small (51-200)',
      location: 'Los Angeles, CA',
      description: 'Creative design and UX studio',
      matchScore: 72,
      reasoning: 'Strong match for design-focused roles',
      website: 'designco.studio',
    },
  ]

  const filteredCompanies = companies.filter(company =>
    company.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
    company.industry.toLowerCase().includes(searchQuery.toLowerCase())
  )

  const sortedCompanies = [...filteredCompanies].sort((a, b) => {
    if (sortBy === 'match') return b.matchScore - a.matchScore
    if (sortBy === 'name') return a.name.localeCompare(b.name)
    return 0
  })

  return (
    <div className="min-h-screen bg-background">
      <Sidebar open={sidebarOpen} onClose={() => setSidebarOpen(false)} />

      {/* Main content */}
      <div className="md:ml-64 min-h-screen">
        {/* Top Navigation */}
        <nav className="border-b border-border/40 backdrop-blur-sm sticky top-0 z-40 bg-background/95">
          <div className="px-4 sm:px-6 lg:px-8 py-4 flex items-center justify-between">
            <h1 className="text-2xl font-bold text-foreground">Find Companies</h1>
          </div>
        </nav>

        {/* Content */}
        <div className="p-4 sm:p-6 lg:p-8 max-w-7xl mx-auto space-y-8">
          {/* Search and Filter */}
          <div className="space-y-4">
            <div className="flex flex-col sm:flex-row gap-4">
              <div className="flex-1 relative">
                <SearchIcon className="absolute left-3 top-3.5 w-5 h-5 text-muted-foreground" />
                <Input
                  placeholder="Search companies by name or industry..."
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  className="pl-10 bg-card border-border/50 focus:border-primary h-11"
                />
              </div>
              <select
                value={sortBy}
                onChange={(e) => setSortBy(e.target.value)}
                className="px-4 py-2 rounded-lg border border-border/50 bg-card text-foreground focus:border-primary outline-none"
              >
                <option value="match">Best Match</option>
                <option value="name">Company Name</option>
              </select>
            </div>
            <p className="text-sm text-muted-foreground">
              Showing {sortedCompanies.length} companies · Based on your preferences and resume
            </p>
          </div>

          {/* Companies Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {sortedCompanies.map(company => (
              <div
                key={company.id}
                className="group p-6 rounded-2xl border border-border/50 bg-card hover:border-primary/30 hover:shadow-lg hover:shadow-primary/5 transition-all duration-300 space-y-4"
              >
                {/* Header */}
                <div className="space-y-2">
                  <div className="flex items-start justify-between gap-3">
                    <div className="flex-1">
                      <h3 className="text-lg font-bold text-foreground group-hover:text-primary transition-colors">
                        {company.name}
                      </h3>
                      <p className="text-sm text-muted-foreground mt-1">
                        {company.industry} · {company.size}
                      </p>
                    </div>
                    <div className="text-right">
                      <p className="text-3xl font-bold text-primary">
                        {company.matchScore}%
                      </p>
                      <p className="text-xs text-muted-foreground">Match</p>
                    </div>
                  </div>
                  <p className="text-sm text-foreground">
                    {company.description}
                  </p>
                </div>

                {/* Info */}
                <div className="space-y-2 py-3 border-y border-border/30">
                  <div className="flex items-center gap-2 text-sm">
                    <TrendingUp className="w-4 h-4 text-muted-foreground" />
                    <span className="text-muted-foreground">{company.location}</span>
                  </div>
                  <p className="text-xs text-primary font-medium">
                    {company.reasoning}
                  </p>
                </div>

                {/* Actions */}
                <div className="flex gap-2 pt-2">
                  <Link href={`/emails/preview?company=${company.id}`} className="flex-1">
                    <Button className="w-full bg-primary hover:bg-primary/90 text-primary-foreground gap-2 h-10">
                      <Mail className="w-4 h-4" />
                      Compose Email
                    </Button>
                  </Link>
                  <Button variant="outline" size="icon" className="h-10 w-10">
                    <Star className="w-4 h-4" />
                  </Button>
                </div>
              </div>
            ))}
          </div>

          {sortedCompanies.length === 0 && (
            <div className="text-center py-12">
              <p className="text-muted-foreground">No companies found matching your search</p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
