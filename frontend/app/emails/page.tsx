'use client'

import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import Link from 'next/link'
import { Search as SearchIcon, Mail, Eye, Trash2, Filter, Download } from 'lucide-react'
import { useState } from 'react'
import Sidebar from '@/components/layout/Sidebar'

export default function SentEmailsPage() {
  const [searchQuery, setSearchQuery] = useState('')
  const [filterStatus, setFilterStatus] = useState('all')
  const [sidebarOpen, setSidebarOpen] = useState(true)

  const emails = [
    {
      id: 1,
      company: 'TechCorp Industries',
      recipient: 'John Doe',
      recipientEmail: 'john@techcorp.com',
      subject: 'Exciting Opportunity to Collaborate',
      date: 'Today, 2:30 PM',
      status: 'sent',
      opened: true,
      openCount: 1,
      personalizationScore: 92,
    },
    {
      id: 2,
      company: 'DataFlow AI',
      recipient: 'Sarah Chen',
      recipientEmail: 'sarah@dataflowai.com',
      subject: 'Let\'s Connect - Software Engineering',
      date: 'Today, 1:15 PM',
      status: 'opened',
      opened: true,
      openCount: 2,
      personalizationScore: 88,
    },
    {
      id: 3,
      company: 'CloudServices Inc',
      recipient: 'Mike Johnson',
      recipientEmail: 'mike@cloudservices.com',
      subject: 'Full-Stack Developer Opportunity',
      date: 'Yesterday, 4:45 PM',
      status: 'draft',
      opened: false,
      personalizationScore: 85,
    },
    {
      id: 4,
      company: 'FinanceHub',
      recipient: 'Emma Wilson',
      recipientEmail: 'emma@financehub.io',
      subject: 'Your Tech Talent Needs - Let\'s Talk',
      date: '2 days ago',
      status: 'opened',
      opened: true,
      openCount: 3,
      personalizationScore: 91,
    },
    {
      id: 5,
      company: 'StartupStudio',
      recipient: 'Alex Rodriguez',
      recipientEmail: 'alex@startupstudio.co',
      subject: 'Building Great Products Together',
      date: '3 days ago',
      status: 'sent',
      opened: false,
      personalizationScore: 80,
    },
    {
      id: 6,
      company: 'DesignCo',
      recipient: 'Lisa Park',
      recipientEmail: 'lisa@designco.studio',
      subject: 'Creative Product Developer Inquiry',
      date: '1 week ago',
      status: 'opened',
      opened: true,
      openCount: 1,
      personalizationScore: 87,
    },
  ]

  const filteredEmails = emails.filter(email => {
    const matchesSearch = email.company.toLowerCase().includes(searchQuery.toLowerCase()) ||
      email.recipient.toLowerCase().includes(searchQuery.toLowerCase()) ||
      email.recipientEmail.toLowerCase().includes(searchQuery.toLowerCase())

    const matchesFilter = filterStatus === 'all' || email.status === filterStatus

    return matchesSearch && matchesFilter
  })

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'draft':
        return 'bg-muted text-muted-foreground'
      case 'sent':
        return 'bg-primary/10 text-primary'
      case 'opened':
        return 'bg-green-500/10 text-green-600'
      default:
        return 'bg-muted text-muted-foreground'
    }
  }

  const getStatusLabel = (status: string) => {
    switch (status) {
      case 'draft':
        return 'Draft'
      case 'sent':
        return '✓ Sent'
      case 'opened':
        return '✓ Opened'
      default:
        return status
    }
  }

  return (
    <div className="min-h-screen bg-background">
      <Sidebar open={sidebarOpen} onClose={() => setSidebarOpen(false)} />

      {/* Main content */}
      <div className="md:ml-64 min-h-screen">
        {/* Top Navigation */}
        <nav className="border-b border-border/40 backdrop-blur-sm sticky top-0 z-40 bg-background/95">
          <div className="px-4 sm:px-6 lg:px-8 py-4 flex items-center justify-between">
            <h1 className="text-2xl font-bold text-foreground">Sent Emails</h1>
            <Link href="/emails/preview">
              <Button className="bg-primary hover:bg-primary/90 text-primary-foreground gap-2">
                <Mail className="w-4 h-4" />
                <span className="hidden sm:inline">Compose</span>
              </Button>
            </Link>
          </div>
        </nav>

        {/* Content */}
        <div className="p-4 sm:p-6 lg:p-8 max-w-7xl mx-auto space-y-6">
          {/* Stats */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="p-4 rounded-xl border border-border/50 bg-card">
              <p className="text-xs text-muted-foreground font-medium mb-1">Total Sent</p>
              <p className="text-2xl font-bold text-foreground">{emails.length}</p>
            </div>
            <div className="p-4 rounded-xl border border-border/50 bg-card">
              <p className="text-xs text-muted-foreground font-medium mb-1">Opened</p>
              <p className="text-2xl font-bold text-green-600">
                {emails.filter(e => e.opened).length}
              </p>
            </div>
            <div className="p-4 rounded-xl border border-border/50 bg-card">
              <p className="text-xs text-muted-foreground font-medium mb-1">Open Rate</p>
              <p className="text-2xl font-bold text-primary">
                {Math.round((emails.filter(e => e.opened).length / emails.length) * 100)}%
              </p>
            </div>
            <div className="p-4 rounded-xl border border-border/50 bg-card">
              <p className="text-xs text-muted-foreground font-medium mb-1">Avg. Score</p>
              <p className="text-2xl font-bold text-accent">
                {Math.round(emails.reduce((sum, e) => sum + e.personalizationScore, 0) / emails.length)}%
              </p>
            </div>
          </div>

          {/* Search and Filter */}
          <div className="space-y-4">
            <div className="flex flex-col sm:flex-row gap-4">
              <div className="flex-1 relative">
                <SearchIcon className="absolute left-3 top-3.5 w-5 h-5 text-muted-foreground" />
                <Input
                  placeholder="Search by company, recipient..."
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  className="pl-10 bg-card border-border/50 focus:border-primary h-11"
                />
              </div>
              <select
                value={filterStatus}
                onChange={(e) => setFilterStatus(e.target.value)}
                className="px-4 py-2 rounded-lg border border-border/50 bg-card text-foreground focus:border-primary outline-none"
              >
                <option value="all">All Emails</option>
                <option value="draft">Drafts</option>
                <option value="sent">Sent</option>
                <option value="opened">Opened</option>
              </select>
            </div>
          </div>

          {/* Emails Table */}
          <div className="rounded-2xl border border-border/50 bg-card overflow-hidden">
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="border-b border-border/30 bg-muted/20">
                  <tr>
                    <th className="text-left py-4 px-6 font-semibold text-muted-foreground">Company</th>
                    <th className="text-left py-4 px-6 font-semibold text-muted-foreground">Recipient</th>
                    <th className="text-left py-4 px-6 font-semibold text-muted-foreground">Status</th>
                    <th className="text-center py-4 px-6 font-semibold text-muted-foreground">Score</th>
                    <th className="text-left py-4 px-6 font-semibold text-muted-foreground">Date</th>
                    <th className="text-right py-4 px-6 font-semibold text-muted-foreground">Actions</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-border/30">
                  {filteredEmails.map(email => (
                    <tr key={email.id} className="hover:bg-muted/20 transition-colors">
                      <td className="py-4 px-6">
                        <div>
                          <p className="font-semibold text-foreground">{email.company}</p>
                          <p className="text-xs text-muted-foreground">{email.recipientEmail}</p>
                        </div>
                      </td>
                      <td className="py-4 px-6">
                        <p className="text-foreground">{email.recipient}</p>
                      </td>
                      <td className="py-4 px-6">
                        <span className={`inline-block px-3 py-1 rounded-full text-xs font-medium ${getStatusColor(email.status)}`}>
                          {getStatusLabel(email.status)}
                        </span>
                      </td>
                      <td className="py-4 px-6 text-center">
                        <div className="flex items-center justify-center">
                          <div className="w-12 h-12 rounded-full bg-primary/10 flex items-center justify-center">
                            <span className="text-sm font-bold text-primary">
                              {email.personalizationScore}%
                            </span>
                          </div>
                        </div>
                      </td>
                      <td className="py-4 px-6">
                        <p className="text-sm text-muted-foreground">{email.date}</p>
                      </td>
                      <td className="py-4 px-6 text-right">
                        <div className="flex items-center justify-end gap-2">
                          <button className="p-2 hover:bg-muted rounded-lg transition-colors">
                            <Eye className="w-4 h-4 text-muted-foreground hover:text-foreground" />
                          </button>
                          <button className="p-2 hover:bg-destructive/10 rounded-lg transition-colors">
                            <Trash2 className="w-4 h-4 text-muted-foreground hover:text-destructive" />
                          </button>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            {filteredEmails.length === 0 && (
              <div className="text-center py-12">
                <Mail className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
                <p className="text-muted-foreground font-medium mb-2">No emails found</p>
                <p className="text-sm text-muted-foreground">Try adjusting your filters or search query</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}
