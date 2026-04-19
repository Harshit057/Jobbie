'use client'

import { Card } from '@/components/ui/card'
import { LucideIcon } from 'lucide-react'

interface StatCardProps {
  label: string
  value: string | number
  icon: LucideIcon
  trend?: string
  color?: string
}

export default function StatCard({
  label,
  value,
  icon: Icon,
  trend,
  color = 'from-primary to-primary/50',
}: StatCardProps) {
  return (
    <Card className="relative overflow-hidden p-6 transition-all hover:shadow-lg">
      <div
        className={`absolute -right-8 -top-8 h-20 w-20 rounded-full bg-gradient-to-br ${color} opacity-10`}
      />
      <div className="relative z-10">
        <div className="flex items-start justify-between">
          <div>
            <p className="text-sm font-medium text-muted-foreground">{label}</p>
            <p className="mt-2 text-3xl font-bold text-foreground">{value}</p>
            {trend && (
              <p className="mt-2 text-xs text-muted-foreground">{trend}</p>
            )}
          </div>
          <div
            className={`rounded-lg bg-gradient-to-br ${color} p-3 text-white`}
          >
            <Icon className="h-6 w-6" />
          </div>
        </div>
      </div>
    </Card>
  )
}
