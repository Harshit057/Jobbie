# Jobbie Frontend

Next.js 14 frontend application for the Jobbie job search platform.

## Overview

This is a modern, responsive web application built with Next.js 14 (App Router), TypeScript, and Tailwind CSS. It provides a seamless user experience for job seekers to manage their profiles, search for companies, and generate personalized application emails.

## Features

- 🔐 **Authentication** - Secure login and signup with JWT
- 📄 **Resume Management** - Upload and parse resumes
- 🎯 **Job Preferences** - Set desired roles, locations, and salary expectations
- 🔍 **Company Search** - Advanced filtering by location, role, industry
- ✉️ **Email Generation** - AI-powered personalized application emails
- 📊 **Dashboard** - Track applications and view recommendations
- 🎨 **Modern UI** - Beautiful, responsive design with Shadcn/ui components

## Tech Stack

- **Framework**: Next.js 14 with App Router
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **UI Components**: Shadcn/ui
- **State Management**: React Hooks + Context API
- **Form Handling**: React Hook Form
- **Data Fetching**: Native fetch with custom hooks
- **Authentication**: JWT tokens

## Project Structure

```
frontend/
├── app/
│   ├── api/              # API route handlers (Next.js routes)
│   │   ├── auth/         # Authentication endpoints
│   │   ├── companies/    # Company search endpoints
│   │   └── emails/       # Email generation endpoints
│   ├── auth/             # Auth pages (login, signup)
│   ├── dashboard/        # Dashboard page
│   ├── emails/           # Email management pages
│   ├── onboarding/       # Onboarding flow (resume, preferences)
│   ├── search/           # Company search page
│   ├── settings/         # User settings
│   ├── layout.tsx        # Root layout
│   ├── page.tsx          # Home page
│   └── globals.css       # Global styles
│
├── components/
│   ├── ui/               # Shadcn/ui components
│   ├── dashboard/        # Dashboard-specific components
│   ├── emails/           # Email-related components
│   ├── layout/           # Layout components (Header, Sidebar)
│   └── search/           # Search-related components
│
├── hooks/                # Custom React hooks
│   ├── useAuth.ts        # Authentication hook
│   ├── useFetch.ts       # Data fetching hook
│   └── use-toast.ts      # Toast notifications
│
├── lib/                  # Utility functions
│   ├── constants.ts      # App constants
│   ├── helpers.ts        # Helper functions
│   ├── utils.ts          # Utility functions
│   └── validation.ts     # Validation schemas
│
├── types/                # TypeScript type definitions
│   └── index.ts
│
├── public/               # Static assets
├── package.json
├── tsconfig.json
├── tailwind.config.ts
└── next.config.mjs
```

## Getting Started

### Prerequisites

- Node.js 18 or higher
- pnpm (recommended) or npm

### Installation

```bash
# Install dependencies
pnpm install

# Copy environment variables
cp .env.example .env.local

# Update .env.local with your values
NEXT_PUBLIC_API_URL=http://localhost:8080/api
NEXT_PUBLIC_APP_URL=http://localhost:3000
```

### Development

```bash
# Start development server
pnpm dev

# Build for production
pnpm build

# Start production server
pnpm start

# Run linter
pnpm lint

# Run type checking
pnpm type-check
```

The app will be available at `http://localhost:3000`

## Environment Variables

Create a `.env.local` file with the following variables:

```env
# API Configuration
NEXT_PUBLIC_API_URL=http://localhost:8080/api

# App Configuration
NEXT_PUBLIC_APP_URL=http://localhost:3000

# Optional: Analytics, monitoring, etc.
# NEXT_PUBLIC_GA_ID=your-google-analytics-id
```

## API Integration

The frontend communicates with the Spring Boot API Gateway. All API calls should go through the `/api` routes or use the custom hooks:

```typescript
// Using custom hook
import { useFetch } from '@/hooks/useFetch';

const { data, loading, error } = useFetch<CompanyResponse[]>('/companies/search', {
  method: 'POST',
  body: JSON.stringify(searchFilters)
});

// Direct API call
const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/users`, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${token}`
  },
  body: JSON.stringify(userData)
});
```

## Key Pages

- `/` - Landing page
- `/auth/login` - User login
- `/auth/signup` - User registration
- `/onboarding/resume` - Resume upload
- `/onboarding/preferences` - Job preferences setup
- `/dashboard` - User dashboard
- `/search` - Company search
- `/emails` - Email management
- `/emails/preview` - Email preview and editing
- `/settings` - User settings

## Components

### UI Components (Shadcn/ui)

All base UI components are in `components/ui/`:
- Button, Input, Select, Textarea
- Card, Dialog, Sheet, Drawer
- Table, Tabs, Accordion
- Form, Label, Checkbox, Radio
- Toast, Alert, Badge
- And many more...

### Custom Components

- `<Header />` - App header with navigation
- `<Sidebar />` - Dashboard sidebar
- `<CompanyCard />` - Company display card
- `<EmailTemplate />` - Email template editor
- `<FilterPanel />` - Search filters

## Styling

- **Tailwind CSS** for utility-first styling
- **CSS Variables** for theming (light/dark mode support)
- **Responsive Design** - Mobile-first approach
- **Custom Animations** via Tailwind

```tsx
// Example component with Tailwind
<div className="flex items-center justify-between p-4 bg-white dark:bg-gray-800 rounded-lg shadow-md">
  <h2 className="text-xl font-semibold text-gray-900 dark:text-white">
    Company Name
  </h2>
  <Button variant="outline" size="sm">
    View Details
  </Button>
</div>
```

## State Management

Currently using React hooks and Context API. Consider adding Zustand or Redux for more complex state management as the app grows.

## Authentication Flow

1. User signs up/logs in via `/auth/signup` or `/auth/login`
2. Backend returns JWT token
3. Token stored in localStorage
4. Token included in Authorization header for protected routes
5. `useAuth` hook manages auth state across the app

## Deployment

### Vercel (Recommended)

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel deploy

# Deploy to production
vercel --prod
```

### Docker

```bash
# Build Docker image
docker build -t jobbie-frontend .

# Run container
docker run -p 3000:3000 jobbie-frontend
```

### Environment Variables in Production

Make sure to set these in your deployment platform:
- `NEXT_PUBLIC_API_URL` - Production API URL
- `NEXT_PUBLIC_APP_URL` - Production frontend URL

## Testing

```bash
# Run tests (when configured)
pnpm test

# Run tests in watch mode
pnpm test:watch

# Run E2E tests
pnpm test:e2e
```

## Performance Optimizations

- Server Components by default (Next.js 14)
- Image optimization with `next/image`
- Font optimization with `next/font`
- Code splitting and lazy loading
- API route caching strategies

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Troubleshooting

### Common Issues

**Issue: API calls failing**
- Check if backend is running on `http://localhost:8080`
- Verify `NEXT_PUBLIC_API_URL` in `.env.local`
- Check CORS settings in backend

**Issue: Styles not loading**
- Clear `.next` folder: `rm -rf .next`
- Restart dev server: `pnpm dev`

**Issue: TypeScript errors**
- Run type check: `pnpm type-check`
- Check `tsconfig.json` configuration

## Contributing

1. Follow the existing code style
2. Use TypeScript for all new files
3. Add proper types/interfaces
4. Use Tailwind CSS for styling
5. Test your changes thoroughly

## Scripts

```json
{
  "dev": "next dev",
  "build": "next build",
  "start": "next start",
  "lint": "next lint",
  "type-check": "tsc --noEmit"
}
```

## License

MIT License
