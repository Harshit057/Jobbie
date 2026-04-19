'use client'

import { Button } from '@/components/ui/button'
import Link from 'next/link'
import { Menu, LogOut, Settings } from 'lucide-react'
import { useState } from 'react'

interface HeaderProps {
  onMenuClick?: () => void
  userEmail?: string
  onLogout?: () => void
}

export default function Header({ onMenuClick, userEmail, onLogout }: HeaderProps) {
  const [showDropdown, setShowDropdown] = useState(false)

  return (
    <header className="sticky top-0 z-40 w-full border-b border-border bg-background">
      <div className="flex h-16 items-center justify-between px-4 sm:px-6">
        <div className="flex items-center gap-4">
          {onMenuClick && (
            <Button
              variant="ghost"
              size="icon"
              onClick={onMenuClick}
              className="lg:hidden"
            >
              <Menu className="h-5 w-5" />
            </Button>
          )}
          <Link href="/" className="flex items-center gap-2">
            <div className="h-8 w-8 rounded-lg bg-gradient-to-br from-primary to-accent flex items-center justify-center">
              <span className="text-sm font-bold text-white">OA</span>
            </div>
            <span className="hidden font-semibold sm:inline">OutreachAI</span>
          </Link>
        </div>

        <div className="flex items-center gap-4">
          {userEmail && (
            <div className="relative">
              <Button
                variant="outline"
                className="text-sm"
                onClick={() => setShowDropdown(!showDropdown)}
              >
                {userEmail}
              </Button>
              {showDropdown && (
                <div className="absolute right-0 mt-2 w-48 rounded-lg border border-border bg-card shadow-lg">
                  <Link
                    href="/settings"
                    className="flex items-center gap-2 px-4 py-2 hover:bg-muted"
                  >
                    <Settings className="h-4 w-4" />
                    Settings
                  </Link>
                  <button
                    onClick={() => {
                      setShowDropdown(false)
                      onLogout?.()
                    }}
                    className="flex w-full items-center gap-2 px-4 py-2 hover:bg-muted text-destructive"
                  >
                    <LogOut className="h-4 w-4" />
                    Logout
                  </button>
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </header>
  )
}
