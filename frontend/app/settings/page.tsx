'use client'

import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Textarea } from '@/components/ui/textarea'
import Link from 'next/link'
import { Save, LogOut, ChevronRight, Bell, Lock, User, Palette, HelpCircle, Trash2 } from 'lucide-react'
import { useState } from 'react'
import Sidebar from '@/components/layout/Sidebar'

export default function SettingsPage() {
  const [sidebarOpen, setSidebarOpen] = useState(true)
  const [activeTab, setActiveTab] = useState('account')
  const [saved, setSaved] = useState(false)
  const [settings, setSettings] = useState({
    fullName: 'John Doe',
    email: 'john@example.com',
    emailSignature: 'Best regards,\nJohn Doe\nLinkedIn: linkedin.com/in/johndoe\nPortfolio: johndoe.dev',
    autoFollowUp: true,
    followUpDays: 7,
    dailyEmailLimit: 10,
    emailNotifications: true,
    weeklySummary: true,
  })

  const handleSave = async () => {
    setSaved(true)
    await new Promise(resolve => setTimeout(resolve, 1000))
    setSaved(false)
  }

  const tabs = [
    { id: 'account', label: 'Account', icon: User },
    { id: 'email', label: 'Email Settings', icon: Bell },
    { id: 'preferences', label: 'Preferences', icon: Palette },
    { id: 'privacy', label: 'Privacy & Security', icon: Lock },
    { id: 'support', label: 'Help & Support', icon: HelpCircle },
  ]

  return (
    <div className="min-h-screen bg-background">
      <Sidebar open={sidebarOpen} onClose={() => setSidebarOpen(false)} />

      {/* Main content */}
      <div className="md:ml-64 min-h-screen">
        {/* Top Navigation */}
        <nav className="border-b border-border/40 backdrop-blur-sm sticky top-0 z-40 bg-background/95">
          <div className="px-4 sm:px-6 lg:px-8 py-4">
            <h1 className="text-2xl font-bold text-foreground">Settings</h1>
          </div>
        </nav>

        {/* Content */}
        <div className="p-4 sm:p-6 lg:p-8 max-w-6xl mx-auto">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
            {/* Sidebar Navigation */}
            <div className="md:col-span-1">
              <nav className="space-y-2">
                {tabs.map(tab => {
                  const Icon = tab.icon
                  return (
                    <button
                      key={tab.id}
                      onClick={() => setActiveTab(tab.id)}
                      className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg transition-all ${
                        activeTab === tab.id
                          ? 'bg-primary text-primary-foreground'
                          : 'text-foreground hover:bg-muted'
                      }`}
                    >
                      <Icon className="w-5 h-5" />
                      <span className="font-medium">{tab.label}</span>
                    </button>
                  )
                })}
              </nav>
            </div>

            {/* Content Area */}
            <div className="md:col-span-3">
              {/* Account Settings */}
              {activeTab === 'account' && (
                <div className="space-y-6">
                  <div className="p-6 rounded-2xl border border-border/50 bg-card space-y-6">
                    <div>
                      <h2 className="text-2xl font-bold text-foreground mb-1">Account Settings</h2>
                      <p className="text-muted-foreground">Manage your account information</p>
                    </div>

                    <div className="space-y-4">
                      <div>
                        <label className="block text-sm font-medium text-foreground mb-2">
                          Full Name
                        </label>
                        <Input
                          value={settings.fullName}
                          onChange={(e) => setSettings({ ...settings, fullName: e.target.value })}
                          className="bg-background border-border/50 focus:border-primary"
                        />
                      </div>

                      <div>
                        <label className="block text-sm font-medium text-foreground mb-2">
                          Email Address
                        </label>
                        <Input
                          type="email"
                          value={settings.email}
                          onChange={(e) => setSettings({ ...settings, email: e.target.value })}
                          className="bg-background border-border/50 focus:border-primary"
                        />
                      </div>
                    </div>
                  </div>

                  <div className="p-6 rounded-2xl border border-border/50 bg-card space-y-6">
                    <div>
                      <h3 className="text-xl font-bold text-foreground mb-4">Account Actions</h3>
                    </div>

                    <div className="space-y-3">
                      <Button variant="outline" className="w-full justify-start gap-2">
                        <Lock className="w-4 h-4" />
                        Change Password
                      </Button>
                      <Button variant="outline" className="w-full justify-start gap-2">
                        <LogOut className="w-4 h-4" />
                        Logout
                      </Button>
                      <Button variant="outline" className="w-full justify-start gap-2 text-destructive hover:text-destructive">
                        <Trash2 className="w-4 h-4" />
                        Delete Account
                      </Button>
                    </div>
                  </div>
                </div>
              )}

              {/* Email Settings */}
              {activeTab === 'email' && (
                <div className="space-y-6">
                  <div className="p-6 rounded-2xl border border-border/50 bg-card space-y-6">
                    <div>
                      <h2 className="text-2xl font-bold text-foreground mb-1">Email Settings</h2>
                      <p className="text-muted-foreground">Configure your email preferences</p>
                    </div>

                    <div className="space-y-4">
                      <div>
                        <label className="block text-sm font-medium text-foreground mb-2">
                          Email Signature
                        </label>
                        <Textarea
                          value={settings.emailSignature}
                          onChange={(e) => setSettings({ ...settings, emailSignature: e.target.value })}
                          className="bg-background border-border/50 focus:border-primary min-h-32"
                        />
                        <p className="text-xs text-muted-foreground mt-2">
                          This signature will be added to the end of all your emails
                        </p>
                      </div>

                      <div>
                        <label className="block text-sm font-medium text-foreground mb-2">
                          Daily Email Limit
                        </label>
                        <div className="flex items-center gap-4">
                          <Input
                            type="number"
                            min="1"
                            max="100"
                            value={settings.dailyEmailLimit}
                            onChange={(e) => setSettings({ ...settings, dailyEmailLimit: parseInt(e.target.value) })}
                            className="bg-background border-border/50 focus:border-primary w-32"
                          />
                          <span className="text-sm text-muted-foreground">emails per day</span>
                        </div>
                      </div>

                      <div className="space-y-3 pt-4 border-t border-border/30">
                        <label className="flex items-center gap-3 cursor-pointer">
                          <input
                            type="checkbox"
                            checked={settings.emailNotifications}
                            onChange={(e) => setSettings({ ...settings, emailNotifications: e.target.checked })}
                            className="w-4 h-4 rounded border-border/50"
                          />
                          <span className="text-sm font-medium text-foreground">
                            Email notifications on activity
                          </span>
                        </label>
                        <label className="flex items-center gap-3 cursor-pointer">
                          <input
                            type="checkbox"
                            checked={settings.weeklySummary}
                            onChange={(e) => setSettings({ ...settings, weeklySummary: e.target.checked })}
                            className="w-4 h-4 rounded border-border/50"
                          />
                          <span className="text-sm font-medium text-foreground">
                            Weekly performance summary
                          </span>
                        </label>
                      </div>
                    </div>
                  </div>
                </div>
              )}

              {/* Preferences */}
              {activeTab === 'preferences' && (
                <div className="space-y-6">
                  <div className="p-6 rounded-2xl border border-border/50 bg-card space-y-6">
                    <div>
                      <h2 className="text-2xl font-bold text-foreground mb-1">Preferences</h2>
                      <p className="text-muted-foreground">Customize your outreach preferences</p>
                    </div>

                    <div className="space-y-4">
                      <div className="space-y-3 p-4 rounded-lg bg-muted/20 border border-border/30">
                        <label className="flex items-center gap-3 cursor-pointer">
                          <input
                            type="checkbox"
                            checked={settings.autoFollowUp}
                            onChange={(e) => setSettings({ ...settings, autoFollowUp: e.target.checked })}
                            className="w-4 h-4 rounded border-border/50"
                          />
                          <div>
                            <p className="text-sm font-medium text-foreground">
                              Enable automatic follow-ups
                            </p>
                            <p className="text-xs text-muted-foreground mt-1">
                              Automatically send follow-up emails to non-respondents
                            </p>
                          </div>
                        </label>

                        {settings.autoFollowUp && (
                          <div className="ml-7 pt-3 border-t border-border/30">
                            <label className="block text-sm font-medium text-foreground mb-2">
                              Follow-up after (days)
                            </label>
                            <Input
                              type="number"
                              min="1"
                              max="30"
                              value={settings.followUpDays}
                              onChange={(e) => setSettings({ ...settings, followUpDays: parseInt(e.target.value) })}
                              className="bg-background border-border/50 focus:border-primary w-32"
                            />
                          </div>
                        )}
                      </div>
                    </div>
                  </div>
                </div>
              )}

              {/* Privacy & Security */}
              {activeTab === 'privacy' && (
                <div className="space-y-6">
                  <div className="p-6 rounded-2xl border border-border/50 bg-card space-y-6">
                    <div>
                      <h2 className="text-2xl font-bold text-foreground mb-1">Privacy & Security</h2>
                      <p className="text-muted-foreground">Manage your privacy and security settings</p>
                    </div>

                    <div className="space-y-4">
                      <div className="p-4 rounded-lg bg-muted/20 border border-border/30 space-y-3">
                        <div className="flex items-start justify-between">
                          <div>
                            <p className="font-medium text-foreground">Two-Factor Authentication</p>
                            <p className="text-sm text-muted-foreground mt-1">
                              Add an extra layer of security to your account
                            </p>
                          </div>
                          <Button variant="outline" size="sm">
                            Enable
                          </Button>
                        </div>
                      </div>

                      <div className="p-4 rounded-lg bg-muted/20 border border-border/30 space-y-3">
                        <div className="flex items-start justify-between">
                          <div>
                            <p className="font-medium text-foreground">Active Sessions</p>
                            <p className="text-sm text-muted-foreground mt-1">
                              Manage your active sessions across devices
                            </p>
                          </div>
                          <Button variant="outline" size="sm">
                            View All
                          </Button>
                        </div>
                      </div>

                      <div className="p-4 rounded-lg bg-muted/20 border border-border/30 space-y-3">
                        <label className="flex items-center gap-3 cursor-pointer">
                          <input
                            type="checkbox"
                            defaultChecked
                            className="w-4 h-4 rounded border-border/50"
                          />
                          <p className="text-sm font-medium text-foreground">
                            Allow data analytics for improvement
                          </p>
                        </label>
                      </div>
                    </div>
                  </div>
                </div>
              )}

              {/* Help & Support */}
              {activeTab === 'support' && (
                <div className="space-y-6">
                  <div className="p-6 rounded-2xl border border-border/50 bg-card space-y-6">
                    <div>
                      <h2 className="text-2xl font-bold text-foreground mb-1">Help & Support</h2>
                      <p className="text-muted-foreground">Find answers and get help</p>
                    </div>

                    <div className="space-y-3">
                      <Link href="#" className="block p-4 rounded-lg border border-border/30 hover:border-primary/50 hover:bg-muted/20 transition-all">
                        <div className="flex items-center justify-between">
                          <div>
                            <p className="font-medium text-foreground">Documentation</p>
                            <p className="text-sm text-muted-foreground mt-1">
                              Read our detailed guides and documentation
                            </p>
                          </div>
                          <ChevronRight className="w-5 h-5 text-muted-foreground" />
                        </div>
                      </Link>

                      <Link href="#" className="block p-4 rounded-lg border border-border/30 hover:border-primary/50 hover:bg-muted/20 transition-all">
                        <div className="flex items-center justify-between">
                          <div>
                            <p className="font-medium text-foreground">Contact Support</p>
                            <p className="text-sm text-muted-foreground mt-1">
                              Get help from our support team
                            </p>
                          </div>
                          <ChevronRight className="w-5 h-5 text-muted-foreground" />
                        </div>
                      </Link>

                      <Link href="#" className="block p-4 rounded-lg border border-border/30 hover:border-primary/50 hover:bg-muted/20 transition-all">
                        <div className="flex items-center justify-between">
                          <div>
                            <p className="font-medium text-foreground">FAQ</p>
                            <p className="text-sm text-muted-foreground mt-1">
                              Find answers to frequently asked questions
                            </p>
                          </div>
                          <ChevronRight className="w-5 h-5 text-muted-foreground" />
                        </div>
                      </Link>

                      <Link href="#" className="block p-4 rounded-lg border border-border/30 hover:border-primary/50 hover:bg-muted/20 transition-all">
                        <div className="flex items-center justify-between">
                          <div>
                            <p className="font-medium text-foreground">Report a Bug</p>
                            <p className="text-sm text-muted-foreground mt-1">
                              Help us improve by reporting issues
                            </p>
                          </div>
                          <ChevronRight className="w-5 h-5 text-muted-foreground" />
                        </div>
                      </Link>
                    </div>
                  </div>

                  <div className="p-6 rounded-2xl border border-border/50 bg-card">
                    <p className="text-sm text-muted-foreground mb-2">Version</p>
                    <p className="font-mono text-sm text-foreground">OutreachAI v1.0.0</p>
                  </div>
                </div>
              )}

              {/* Save Button */}
              <div className="flex gap-3 mt-6">
                <Button
                  onClick={handleSave}
                  className="bg-primary hover:bg-primary/90 text-primary-foreground gap-2"
                >
                  <Save className="w-4 h-4" />
                  {saved ? 'Saved!' : 'Save Changes'}
                </Button>
                <Link href="/dashboard">
                  <Button variant="outline">Cancel</Button>
                </Link>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
