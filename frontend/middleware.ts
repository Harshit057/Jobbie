import { NextRequest, NextResponse } from 'next/server'

const protectedRoutes = [
  '/dashboard',
  '/search',
  '/emails',
  '/settings',
  '/onboarding',
]

const authRoutes = ['/auth/login', '/auth/signup']
const publicRoutes = ['/']

/**
 * Middleware for route protection and authentication
 * To enable auth protection:
 * 1. Implement session management (cookies or JWT)
 * 2. Uncomment the auth check code below
 * 3. Add proper token validation
 */
export function middleware(request: NextRequest) {
  const { pathname } = request.nextUrl

  // Check if route is protected
  const isProtected = protectedRoutes.some(route =>
    pathname.startsWith(route)
  )
  const isAuthRoute = authRoutes.includes(pathname)
  const isPublic = publicRoutes.includes(pathname)

  // Get auth token from cookies (when implemented)
  // const token = request.cookies.get('auth-token')?.value

  // Auth Protection Logic (uncomment when ready)
  // if (isProtected && !token) {
  //   const loginUrl = new URL('/auth/login', request.url)
  //   loginUrl.searchParams.set('redirectTo', pathname)
  //   return NextResponse.redirect(loginUrl)
  // }

  // // Redirect authenticated users away from auth pages
  // if (isAuthRoute && token) {
  //   return NextResponse.redirect(new URL('/dashboard', request.url))
  // }

  return NextResponse.next()
}

export const config = {
  matcher: [
    // Protect all routes except static assets
    '/((?!api|_next/static|_next/image|favicon.ico|public).*)',
  ],
}
