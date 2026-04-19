'use client'

import { Button } from '@/components/ui/button'
import Link from 'next/link'
import { Search, Mail, BarChart3, Settings, LogOut, Menu, X, Sparkles, TrendingUp, Send, Clock } from 'lucide-react'
import { useState } from 'react'
import Sidebar from '@/components/layout/Sidebar'

export default function DashboardPage() {
  const [sidebarOpen, setSidebarOpen] = useState(true)

  const stats = [
    {
      label: 'Companies Found',
      value: '127',
      icon: Search,
      color: 'from-primary to-primary/50',
      trend: '+12 this week',
    },
    {
      label: 'Emails Sent',
      value: '34',
      icon: Send,
      color: 'from-accent to-accent/50',
      trend: '+8 this week',
    },
    {
      label: 'Response Rate',
      value: '18%',
      icon: TrendingUp,
      color: 'from-secondary to-secondary/50',
      trend: '+3% vs last week',
    },
    {
      label: 'Interviews Scheduled',
      value: '6',
      icon: Clock,
      color: 'from-green-500 to-green-400',
      trend: '+2 this week',
    },
  ]

  const recentCompanies = [
    { id: 1, name: 'TechCorp', industry: 'Technology', size: 'Large', matchScore: 95 },
    { id: 2, name: 'DataFlow AI', industry: 'AI/ML', size: 'Startup', matchScore: 88 },
    { id: 3, name: 'CloudServices Inc', industry: 'SaaS', size: 'Medium', matchScore: 82 },
    { id: 4, name: 'FinanceHub', industry: 'Finance', size: 'Large', matchScore: 79 },
    { id: 5, name: 'StartupStudio', industry: 'Technology', size: 'Startup', matchScore: 75 },
  ]

  const recentEmails = [
    { id: 1, company: 'TechCorp', recipient: 'John Doe', status: 'sent', date: '2 hours ago', opens: 1 },
    { id: 2, company: 'DataFlow AI', recipient: 'Sarah Chen', status: 'opened', date: '4 hours ago', opens: 2 },
    { id: 3, company: 'CloudServices', recipient: 'Mike Johnson', status: 'draft', date: '1 day ago' },
    { id: 4, company: 'FinanceHub', recipient: 'Emma Wilson', status: 'opened', date: '2 days ago', opens: 3 },
  ]

  return (
    <div className="min-h-screen bg-background">
      {/* Mobile menu button */}
      <button
        onClick={() => setSidebarOpen(!sidebarOpen)}
        className="md:hidden fixed top-4 left-4 z-40 p-2 rounded-lg bg-card border border-border/50"
      >
        {sidebarOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
      </button>

      {/* Sidebar */}
      <Sidebar open={sidebarOpen} onClose={() => setSidebarOpen(false)} />

      {/* Main content */}
      <div className="md:ml-64 min-h-screen">
        {/* Top Navigation */}
        <nav className="border-b border-border/40 backdrop-blur-sm sticky top-0 z-40 bg-background/95">
          <div className="px-4 sm:px-6 lg:px-8 py-4 flex items-center justify-between">
            <div>
              <h1 className="text-2xl font-bold text-foreground">Dashboard</h1>
            </div>
            <div className="flex items-center gap-4">
              <Link href="/settings">
                <Button variant="ghost" size="icon">
                  <Settings className="w-5 h-5" />
                </Button>
              </Link>
            </div>
          </div>
        </nav>

        {/* Content */}
        <div className="p-4 sm:p-6 lg:p-8 space-y-8 max-w-7xl mx-auto">
          {/* Welcome Section */}
          <div className="p-6 sm:p-8 rounded-3xl bg-gradient-to-br from-primary/10 to-accent/10 border border-primary/20 space-y-4">
            <div className="space-y-2">
              <div className="flex items-center gap-2">
                <Sparkles className="w-5 h-5 text-primary" />
                <span className="text-sm font-semibold text-primary">AI POWERED MATCHING</span>
              </div>
              <h2 className="text-2xl sm:text-3xl font-bold text-foreground">
                Welcome back! Ready to find more opportunities?
              </h2>
              <p className="text-muted-foreground">
                Your profile is complete and we've identified 127 companies that match your criteria.
              </p>
            </div>
            <div className="flex flex-col sm:flex-row gap-3 pt-2">
              <Link href="/search">
                <Button className="bg-primary hover:bg-primary/90 text-primary-foreground gap-2">
                  <Search className="w-4 h-4" /> Discover Companies
                </Button>
              </Link>
              <Link href="/emails/preview">
                <Button variant="outline" className="gap-2">
                  <Mail className="w-4 h-4" /> Compose Email
                </Button>
              </Link>
            </div>
          </div>

          {/* Stats Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {stats.map((stat, index) => {
              const Icon = stat.icon
              return (
                <div
                  key={index}
                  className="group p-6 rounded-2xl border border-border/50 bg-card hover:border-primary/30 hover:bg-card/80 transition-all duration-300"
                >
                  <div className="space-y-4">
                    <div className="flex items-start justify-between">
                      <div className={`w-12 h-12 rounded-lg bg-gradient-to-br ${stat.color} flex items-center justify-center group-hover:scale-110 transition-transform`}>
                        <Icon className="w-6 h-6 text-white" />
                      </div>
                    </div>
                    <div>
                      <p className="text-muted-foreground text-sm font-medium mb-1">
                        {stat.label}
                      </p>
                      <p className="text-3xl font-bold text-foreground">
                        {stat.value}
                      </p>
                    </div>
                    <p className="text-xs text-primary font-medium">
                      {stat.trend}
                    </p>
                  </div>
                </div>
              )
            })}
          </div>

          {/* Main Grid */}
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            {/* Recent Companies */}
            <div className="lg:col-span-2 p-6 rounded-2xl border border-border/50 bg-card space-y-6">
              <div className="flex items-center justify-between">
                <h3 className="text-xl font-bold text-foreground">Matched Companies</h3>
                <Link href="/search">
                  <Button variant="ghost" size="sm" className="text-primary">
                    View all →
                  </Button>
                </Link>
              </div>

              <div className="space-y-3">
                {recentCompanies.map(company => (
                  <Link key={company.id} href={`/search/${company.id}`}>
                    <div className="p-4 rounded-xl border border-border/30 hover:border-primary/50 hover:bg-card/50 transition-all group cursor-pointer">
                      <div className="flex items-center justify-between">
                        <div className="flex-1">
                          <p className="font-semibold text-foreground group-hover:text-primary transition-colors">
                            {company.name}
                          </p>
                          <p className="text-sm text-muted-foreground">
                            {company.industry} • {company.size}
                          </p>
                        </div>
                        <div className="text-right">
                          <p className="text-2xl font-bold text-primary">
                            {company.matchScore}%
                          </p>
                          <p className="text-xs text-muted-foreground">Match</p>
                        </div>
                      </div>
                    </div>
                  </Link>
                ))}
              </div>
            </div>

            {/* Quick Actions */}
            <div className="p-6 rounded-2xl border border-border/50 bg-card space-y-4">
              <h3 className="text-xl font-bold text-foreground">Quick Actions</h3>

              <div className="space-y-3">
                <Link href="/search" className="block">
                  <Button variant="outline" className="w-full justify-start gap-2">
                    <Search className="w-4 h-4" />
                    Find Companies
                  </Button>
                </Link>
                <Link href="/emails/preview" className="block">
                  <Button variant="outline" className="w-full justify-start gap-2">
                    <Mail className="w-4 h-4" />
                    Compose Email
                  </Button>
                </Link>
                <Link href="/emails" className="block">
                  <Button variant="outline" className="w-full justify-start gap-2">
                    <Send className="w-4 h-4" />
                    Sent Emails
                  </Button>
                </Link>
                <Link href="/settings" className="block">
                  <Button variant="outline" className="w-full justify-start gap-2">
                    <Settings className="w-4 h-4" />
                    Settings
                  </Button>
                </Link>
              </div>
            </div>
          </div>

          {/* Recent Emails */}
          <div className="p-6 rounded-2xl border border-border/50 bg-card space-y-6">
            <div className="flex items-center justify-between">
              <h3 className="text-xl font-bold text-foreground">Recent Emails</h3>
              <Link href="/emails">
                <Button variant="ghost" size="sm" className="text-primary">
                  View all →
                </Button>
              </Link>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-border/30">
                    <th className="text-left py-3 px-4 font-semibold text-muted-foreground">Company</th>
                    <th className="text-left py-3 px-4 font-semibold text-muted-foreground">Recipient</th>
                    <th className="text-left py-3 px-4 font-semibold text-muted-foreground">Status</th>
                    <th className="text-left py-3 px-4 font-semibold text-muted-foreground">Date</th>
                  </tr>
                </thead>
                <tbody>
                  {recentEmails.map(email => (
                    <tr key={email.id} className="border-b border-border/20 hover:bg-card/50 transition-colors">
                      <td className="py-3 px-4 font-medium text-foreground">{email.company}</td>
                      <td className="py-3 px-4 text-foreground">{email.recipient}</td>
                      <td className="py-3 px-4">
                        <span className={`inline-block px-3 py-1 rounded-full text-xs font-medium ${
                          email.status === 'sent' ? 'bg-primary/10 text-primary' :
                          email.status === 'opened' ? 'bg-green-500/10 text-green-600' :
                          'bg-muted text-muted-foreground'
                        }`}>
                          {email.status === 'opened' ? '✓ Opened' : email.status === 'draft' ? 'Draft' : 'Sent'}
                        </span>
                      </td>
                      <td className="py-3 px-4 text-muted-foreground">{email.date}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
