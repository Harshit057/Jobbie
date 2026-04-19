'use client'

import { Button } from '@/components/ui/button'
import Link from 'next/link'
import { usePathname } from 'next/navigation'
import { Zap, Search, Mail, Send, Settings, LogOut, BarChart3 } from 'lucide-react'

interface SidebarProps {
  open?: boolean
  onClose?: () => void
}

export default function Sidebar({ open = true, onClose }: SidebarProps) {
  const pathname = usePathname()

  const menuItems = [
    {
      icon: BarChart3,
      label: 'Dashboard',
      href: '/dashboard',
    },
    {
      icon: Search,
      label: 'Find Companies',
      href: '/search',
    },
    {
      icon: Mail,
      label: 'Compose Email',
      href: '/emails/preview',
    },
    {
      icon: Send,
      label: 'Sent Emails',
      href: '/emails',
    },
    {
      icon: Settings,
      label: 'Settings',
      href: '/settings',
    },
  ]

  const isActive = (href: string) => {
    return pathname.startsWith(href.split('/')[1])
  }

  return (
    <>
      {/* Mobile overlay */}
      {open && (
        <div
          className="fixed inset-0 bg-black/30 z-30 md:hidden"
          onClick={onClose}
        />
      )}

      {/* Sidebar */}
      <aside
        className={`fixed left-0 top-0 bottom-0 w-64 bg-sidebar border-r border-sidebar-border z-40 transition-all duration-300 ${
          open ? 'translate-x-0' : '-translate-x-full md:translate-x-0'
        }`}
      >
        <div className="h-full flex flex-col">
          {/* Logo */}
          <Link
            href="/"
            className="flex items-center gap-2 p-6 border-b border-sidebar-border group"
          >
            <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-sidebar-primary to-sidebar-accent flex items-center justify-center">
              <Zap className="w-5 h-5 text-sidebar-primary-foreground" />
            </div>
            <span className="text-lg font-bold bg-gradient-to-r from-sidebar-primary to-sidebar-accent bg-clip-text text-transparent">
              OutreachAI
            </span>
          </Link>

          {/* Navigation */}
          <nav className="flex-1 p-4 space-y-2">
            {menuItems.map(item => {
              const Icon = item.icon
              const active = isActive(item.href)

              return (
                <Link
                  key={item.href}
                  href={item.href}
                  onClick={onClose}
                  className={`flex items-center gap-3 px-4 py-3 rounded-lg transition-all duration-200 ${
                    active
                      ? 'bg-sidebar-primary text-sidebar-primary-foreground'
                      : 'text-sidebar-foreground hover:bg-sidebar-accent/20'
                  }`}
                >
                  <Icon className="w-5 h-5" />
                  <span className="font-medium">{item.label}</span>
                </Link>
              )
            })}
          </nav>

          {/* Footer */}
          <div className="p-4 border-t border-sidebar-border space-y-3">
            <Button
              variant="outline"
              className="w-full justify-start gap-2 text-sidebar-foreground border-sidebar-border hover:bg-sidebar-accent/20"
              onClick={() => {
                // Handle logout
                window.location.href = '/'
              }}
            >
              <LogOut className="w-4 h-4" />
              Logout
            </Button>
          </div>
        </div>
      </aside>
    </>
  )
}
