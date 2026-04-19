'use client'

import { Card } from '@/components/ui/card'
import { Checkbox } from '@/components/ui/checkbox'
import { Button } from '@/components/ui/button'
import { Slider } from '@/components/ui/slider'
import { X } from 'lucide-react'
import { useState } from 'react'
import { INDUSTRIES, COMPANY_SIZES } from '@/lib/constants'

interface FilterPanelProps {
  onFilterChange?: (filters: FilterState) => void
  onReset?: () => void
}

export interface FilterState {
  industries: string[]
  companySize: string[]
  matchScore: [number, number]
}

export default function FilterPanel({ onFilterChange, onReset }: FilterPanelProps) {
  const [filters, setFilters] = useState<FilterState>({
    industries: [],
    companySize: [],
    matchScore: [0, 100],
  })

  const handleIndustryChange = (industry: string, checked: boolean) => {
    const newIndustries = checked
      ? [...filters.industries, industry]
      : filters.industries.filter(i => i !== industry)

    const newFilters = { ...filters, industries: newIndustries }
    setFilters(newFilters)
    onFilterChange?.(newFilters)
  }

  const handleSizeChange = (size: string, checked: boolean) => {
    const newSizes = checked
      ? [...filters.companySize, size]
      : filters.companySize.filter(s => s !== size)

    const newFilters = { ...filters, companySize: newSizes }
    setFilters(newFilters)
    onFilterChange?.(newFilters)
  }

  const handleScoreChange = (value: [number, number]) => {
    const newFilters = { ...filters, matchScore: value }
    setFilters(newFilters)
    onFilterChange?.(newFilters)
  }

  const handleReset = () => {
    const resetFilters: FilterState = {
      industries: [],
      companySize: [],
      matchScore: [0, 100],
    }
    setFilters(resetFilters)
    onReset?.()
  }

  const hasActiveFilters =
    filters.industries.length > 0 ||
    filters.companySize.length > 0 ||
    filters.matchScore[0] > 0 ||
    filters.matchScore[1] < 100

  return (
    <Card className="p-6 space-y-6">
      <div>
        <h3 className="font-semibold text-foreground mb-4">Industries</h3>
        <div className="space-y-3">
          {INDUSTRIES.slice(0, 8).map(industry => (
            <label key={industry} className="flex items-center gap-3 cursor-pointer">
              <Checkbox
                checked={filters.industries.includes(industry)}
                onCheckedChange={(checked) =>
                  handleIndustryChange(industry, checked as boolean)
                }
              />
              <span className="text-sm text-muted-foreground hover:text-foreground">
                {industry}
              </span>
            </label>
          ))}
        </div>
      </div>

      <div className="border-t border-border pt-6">
        <h3 className="font-semibold text-foreground mb-4">Company Size</h3>
        <div className="space-y-3">
          {COMPANY_SIZES.map(size => (
            <label key={size} className="flex items-center gap-3 cursor-pointer">
              <Checkbox
                checked={filters.companySize.includes(size)}
                onCheckedChange={(checked) =>
                  handleSizeChange(size, checked as boolean)
                }
              />
              <span className="text-sm text-muted-foreground hover:text-foreground">
                {size}
              </span>
            </label>
          ))}
        </div>
      </div>

      <div className="border-t border-border pt-6">
        <h3 className="font-semibold text-foreground mb-4">Match Score</h3>
        <div className="space-y-4">
          <Slider
            min={0}
            max={100}
            step={5}
            value={filters.matchScore}
            onValueChange={handleScoreChange}
            className="w-full"
          />
          <div className="flex justify-between text-sm text-muted-foreground">
            <span>{filters.matchScore[0]}%</span>
            <span>{filters.matchScore[1]}%</span>
          </div>
        </div>
      </div>

      {hasActiveFilters && (
        <Button
          variant="outline"
          size="sm"
          onClick={handleReset}
          className="w-full gap-2"
        >
          <X className="h-4 w-4" />
          Clear Filters
        </Button>
      )}
    </Card>
  )
}
