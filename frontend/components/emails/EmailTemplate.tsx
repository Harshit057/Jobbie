'use client'

import { Card } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Copy, Send, Download } from 'lucide-react'
import { useState } from 'react'

interface EmailTemplateProps {
  to: string
  subject: string
  body: string
  companyName?: string
  onSend?: () => void
  onEdit?: (body: string) => void
}

export default function EmailTemplate({
  to,
  subject,
  body,
  companyName,
  onSend,
  onEdit,
}: EmailTemplateProps) {
  const [copied, setCopied] = useState(false)

  const handleCopy = () => {
    navigator.clipboard.writeText(body)
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
  }

  return (
    <div className="space-y-6">
      <Card className="p-8 bg-white dark:bg-card">
        {/* Email Header */}
        <div className="mb-8 border-b border-border pb-4">
          <div className="space-y-2">
            <p className="text-sm text-muted-foreground">
              <span className="font-semibold">To:</span> {to}
            </p>
            <p className="text-sm text-muted-foreground">
              <span className="font-semibold">Subject:</span> {subject}
            </p>
          </div>
        </div>

        {/* Email Body */}
        <div className="space-y-6 text-foreground whitespace-pre-wrap text-sm leading-relaxed">
          {body}
        </div>

        {/* Email Signature */}
        <div className="mt-8 border-t border-border pt-4">
          <p className="text-xs text-muted-foreground">
            Sent via OutreachAI
          </p>
        </div>
      </Card>

      {/* Actions */}
      <div className="flex flex-col sm:flex-row gap-3">
        <Button
          onClick={handleCopy}
          variant="outline"
          className="gap-2"
        >
          <Copy className="h-4 w-4" />
          {copied ? 'Copied!' : 'Copy Email'}
        </Button>
        <Button
          onClick={onSend}
          className="gap-2 bg-gradient-to-r from-primary to-accent hover:from-primary/90 hover:to-accent/90"
        >
          <Send className="h-4 w-4" />
          Send Email
        </Button>
        <Button
          onClick={() => {
            const newBody = prompt('Edit your email:', body)
            if (newBody && onEdit) {
              onEdit(newBody)
            }
          }}
          variant="outline"
          className="gap-2"
        >
          Edit Email
        </Button>
      </div>

      {/* Metrics */}
      <Card className="p-4 bg-muted/50">
        <div className="grid grid-cols-3 gap-4 text-center">
          <div>
            <p className="text-2xl font-bold text-primary">
              {subject.length}
            </p>
            <p className="text-xs text-muted-foreground">Characters</p>
          </div>
          <div>
            <p className="text-2xl font-bold text-accent">
              {body.split(' ').length}
            </p>
            <p className="text-xs text-muted-foreground">Words</p>
          </div>
          <div>
            <p className="text-2xl font-bold text-secondary">92%</p>
            <p className="text-xs text-muted-foreground">Personalization</p>
          </div>
        </div>
      </Card>
    </div>
  )
}
