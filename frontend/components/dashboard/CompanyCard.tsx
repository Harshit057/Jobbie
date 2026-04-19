'use client'

import { Card } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Mail, ArrowRight } from 'lucide-react'
import { getScoreColor } from '@/lib/helpers'

interface CompanyCardProps {
  name: string
  industry: string
  size: string
  matchScore: number
  onEmail?: () => void
}

export default function CompanyCard({
  name,
  industry,
  size,
  matchScore,
  onEmail,
}: CompanyCardProps) {
  return (
    <Card className="flex flex-col overflow-hidden transition-all hover:shadow-lg">
      <div className="flex-1 space-y-4 p-6">
        <div>
          <h3 className="text-lg font-semibold text-foreground">{name}</h3>
          <p className="text-sm text-muted-foreground">{industry}</p>
        </div>

        <div className="flex flex-wrap gap-2">
          <Badge variant="outline">{size}</Badge>
          <Badge variant="secondary" className="ml-auto">
            {matchScore}% Match
          </Badge>
        </div>

        <div className="border-t border-border pt-4">
          <div className="mb-2 flex items-center justify-between">
            <span className="text-xs font-medium text-muted-foreground">
              Match Score
            </span>
            <span className={`text-sm font-bold ${getScoreColor(matchScore)}`}>
              {matchScore}%
            </span>
          </div>
          <div className="h-2 w-full overflow-hidden rounded-full bg-muted">
            <div
              className="h-full bg-gradient-to-r from-primary to-accent"
              style={{ width: `${matchScore}%` }}
            />
          </div>
        </div>
      </div>

      <div className="border-t border-border p-4">
        <Button
          onClick={onEmail}
          className="w-full gap-2 bg-gradient-to-r from-primary to-accent hover:from-primary/90 hover:to-accent/90"
        >
          <Mail className="h-4 w-4" />
          Send Email
          <ArrowRight className="ml-auto h-4 w-4" />
        </Button>
      </div>
    </Card>
  )
}
