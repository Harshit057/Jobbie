'use client'

import { Button } from '@/components/ui/button'
import { Textarea } from '@/components/ui/textarea'
import { Input } from '@/components/ui/input'
import Link from 'next/link'
import { useSearchParams } from 'next/navigation'
import { Send, ArrowLeft, Copy, RefreshCw, Sparkles } from 'lucide-react'
import { useState } from 'react'
import Sidebar from '@/components/layout/Sidebar'

export default function EmailPreviewPage() {
  const searchParams = useSearchParams()
  const companyId = searchParams.get('company')

  const [email, setEmail] = useState({
    subject: 'Exciting Opportunity to Collaborate at TechCorp Industries',
    body: `Hi John,

I came across TechCorp Industries and was genuinely impressed by your recent innovations in cloud infrastructure and AI integration. Your work on scalable solutions aligns perfectly with my background in full-stack development and passion for building robust systems.

I've been following your company's growth and would love to discuss how I can contribute to your team. With 5 years of experience in software development and a proven track record of delivering high-impact projects, I believe I could bring valuable expertise to your organization.

Would you be open to a quick 15-minute call next week to explore potential opportunities?

Looking forward to connecting,
John Doe
LinkedIn: linkedin.com/in/johndoe
Portfolio: johndoe.dev`,
    recipientEmail: 'hiring@techcorp.com',
    recipientName: 'John Doe',
  })

  const [sidebarOpen, setSidebarOpen] = useState(true)
  const [copied, setCopied] = useState(false)
  const [sent, setSent] = useState(false)

  const handleCopy = () => {
    navigator.clipboard.writeText(email.body)
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
  }

  const handleSend = async () => {
    setSent(true)
    // Simulate sending
    await new Promise(resolve => setTimeout(resolve, 1500))
    setSent(false)
  }

  return (
    <div className="min-h-screen bg-background">
      <Sidebar open={sidebarOpen} onClose={() => setSidebarOpen(false)} />

      {/* Main content */}
      <div className="md:ml-64 min-h-screen">
        {/* Top Navigation */}
        <nav className="border-b border-border/40 backdrop-blur-sm sticky top-0 z-40 bg-background/95">
          <div className="px-4 sm:px-6 lg:px-8 py-4 flex items-center justify-between">
            <div className="flex items-center gap-3">
              <Link href="/search" className="p-2 hover:bg-card rounded-lg transition-colors">
                <ArrowLeft className="w-5 h-5" />
              </Link>
              <h1 className="text-2xl font-bold text-foreground">Compose Email</h1>
            </div>
          </div>
        </nav>

        {/* Content */}
        <div className="p-4 sm:p-6 lg:p-8 max-w-4xl mx-auto space-y-6">
          {/* AI Generated Notice */}
          <div className="p-4 rounded-lg bg-primary/10 border border-primary/20 flex items-center gap-3">
            <Sparkles className="w-5 h-5 text-primary flex-shrink-0" />
            <div>
              <p className="font-medium text-foreground text-sm">AI-Generated Email</p>
              <p className="text-xs text-muted-foreground">Personalized and ready to send. Feel free to edit.</p>
            </div>
          </div>

          {/* Email Editor */}
          <div className="space-y-6 p-6 rounded-2xl border border-border/50 bg-card">
            <div>
              <h2 className="text-xl font-bold text-foreground mb-4">Email Details</h2>
              
              <div className="space-y-4">
                {/* Recipient Name */}
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Recipient Name
                  </label>
                  <Input
                    type="text"
                    value={email.recipientName}
                    onChange={(e) => setEmail({ ...email, recipientName: e.target.value })}
                    className="bg-background border-border/50 focus:border-primary"
                  />
                </div>

                {/* Recipient Email */}
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Recipient Email
                  </label>
                  <Input
                    type="email"
                    value={email.recipientEmail}
                    onChange={(e) => setEmail({ ...email, recipientEmail: e.target.value })}
                    className="bg-background border-border/50 focus:border-primary"
                  />
                </div>

                {/* Subject */}
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Subject
                  </label>
                  <Input
                    type="text"
                    value={email.subject}
                    onChange={(e) => setEmail({ ...email, subject: e.target.value })}
                    className="bg-background border-border/50 focus:border-primary"
                  />
                </div>

                {/* Body */}
                <div>
                  <label className="block text-sm font-medium text-foreground mb-2">
                    Email Body
                  </label>
                  <Textarea
                    value={email.body}
                    onChange={(e) => setEmail({ ...email, body: e.target.value })}
                    className="bg-background border-border/50 focus:border-primary min-h-80"
                    placeholder="Your email body..."
                  />
                </div>
              </div>
            </div>

            {/* Actions */}
            <div className="flex flex-col sm:flex-row gap-3 pt-4 border-t border-border/30">
              <Button
                onClick={handleCopy}
                variant="outline"
                className="gap-2"
              >
                <Copy className="w-4 h-4" />
                {copied ? 'Copied!' : 'Copy Email'}
              </Button>
              <Button
                variant="outline"
                className="gap-2"
              >
                <RefreshCw className="w-4 h-4" />
                Regenerate
              </Button>
              <div className="flex-1" />
              <Link href="/emails" className="flex-1 sm:flex-none">
                <Button variant="outline" className="w-full">
                  Save as Draft
                </Button>
              </Link>
              <Button
                onClick={handleSend}
                disabled={sent}
                className="flex-1 sm:flex-none bg-primary hover:bg-primary/90 text-primary-foreground gap-2"
              >
                <Send className="w-4 h-4" />
                {sent ? 'Sending...' : 'Send Email'}
              </Button>
            </div>
          </div>

          {/* Email Preview */}
          <div className="space-y-6 p-6 rounded-2xl border border-border/50 bg-muted/20">
            <div>
              <h2 className="text-xl font-bold text-foreground mb-4">Preview</h2>
              
              <div className="bg-background rounded-xl p-6 space-y-4">
                <div className="space-y-1 pb-4 border-b border-border/30">
                  <p className="text-xs text-muted-foreground uppercase tracking-wide">Subject</p>
                  <p className="text-lg font-semibold text-foreground">{email.subject}</p>
                </div>

                <div className="space-y-1 pb-4 border-b border-border/30">
                  <p className="text-xs text-muted-foreground uppercase tracking-wide">To</p>
                  <p className="text-foreground">{email.recipientEmail}</p>
                </div>

                <div className="pt-4 space-y-3 text-foreground whitespace-pre-wrap text-sm leading-relaxed">
                  {email.body}
                </div>
              </div>
            </div>
          </div>

          {/* Tips */}
          <div className="p-6 rounded-2xl border border-border/50 bg-card space-y-4">
            <h3 className="font-bold text-foreground">Tips for Better Cold Emails</h3>
            <ul className="space-y-2 text-sm text-muted-foreground">
              <li className="flex gap-2">
                <span className="text-primary font-bold">•</span>
                <span>Keep your email to 3-4 paragraphs for better response rates</span>
              </li>
              <li className="flex gap-2">
                <span className="text-primary font-bold">•</span>
                <span>Personalize with specific company details or recent achievements</span>
              </li>
              <li className="flex gap-2">
                <span className="text-primary font-bold">•</span>
                <span>Include a clear call-to-action (CTA) for next steps</span>
              </li>
              <li className="flex gap-2">
                <span className="text-primary font-bold">•</span>
                <span>End with your contact information and professional links</span>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  )
}
