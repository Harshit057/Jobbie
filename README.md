# OutreachAI - AI-Powered Job Outreach Engine

A modern SaaS application that helps job seekers find companies and send personalized cold emails with AI assistance.

## Features

### 🎯 Company Discovery
- Intelligent company search and filtering
- Industry-based matching
- Company size and location filters
- AI-powered relevance scoring

### 📧 Email Generation
- AI-powered personalized email generation
- Company-specific customization
- Email preview and editing
- Template library support

### 📊 Dashboard
- Real-time statistics and metrics
- Email performance tracking
- Response rate monitoring
- Interview scheduling tracker

### 🔐 User Management
- Secure authentication system
- Resume upload and management
- Job preferences configuration
- Account settings and preferences

### 📱 Responsive Design
- Mobile-first design approach
- Beautiful, modern UI with gradients
- Smooth animations and transitions
- Dark mode support ready

## Tech Stack

- **Frontend**: Next.js 16, React 19, TypeScript
- **Styling**: Tailwind CSS 4, shadcn/ui components
- **Icons**: Lucide React
- **Database**: PostgreSQL (schema provided)
- **Authentication**: Custom session-based auth
- **API**: REST endpoints with Next.js Route Handlers

## Project Structure

```
├── app/
│   ├── api/              # API routes
│   ├── auth/            # Authentication pages
│   ├── dashboard/       # Main dashboard
│   ├── emails/          # Email management
│   ├── onboarding/      # Signup flow
│   ├── search/          # Company search
│   ├── settings/        # User settings
│   ├── layout.tsx       # Root layout
│   ├── page.tsx         # Landing page
│   └── globals.css      # Global styles
├── components/
│   ├── layout/          # Layout components
│   ├── dashboard/       # Dashboard components
│   ├── emails/          # Email components
│   └── ui/              # shadcn/ui components
├── hooks/               # Custom React hooks
├── lib/                 # Utilities and helpers
└── scripts/             # Database scripts
```

## Getting Started

### Prerequisites
- Node.js 18+
- npm or pnpm

### Installation

1. Clone the repository
2. Install dependencies:
```bash
pnpm install
```

3. Run the development server:
```bash
pnpm dev
```

4. Open [http://localhost:3000](http://localhost:3000) in your browser

## Pages

1. **Landing Page** (`/`) - Marketing landing page with features and CTA
2. **Sign Up** (`/auth/signup`) - User registration
3. **Login** (`/auth/login`) - User authentication
4. **Resume Upload** (`/onboarding/resume`) - Upload resume for AI analysis
5. **Preferences** (`/onboarding/preferences`) - Set job search preferences
6. **Dashboard** (`/dashboard`) - Main application dashboard
7. **Company Search** (`/search`) - Find and filter companies
8. **Email Preview** (`/emails/preview`) - Preview AI-generated emails
9. **Sent Emails** (`/emails`) - Track sent emails and responses
10. **Settings** (`/settings`) - User account and app settings

## API Endpoints

### Authentication
- `POST /api/auth/signup` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user

### Companies
- `GET /api/companies/search` - Search companies with filters

## Color Palette

The app uses a modern professional color scheme:
- **Primary**: Blue/Purple (#3B82F6, #7C3AED)
- **Secondary**: Cyan/Teal variants
- **Background**: Deep Navy (#0F1729)
- **Text**: White and slate grays
- **Accents**: Vibrant gradients

## Database Schema

The application includes SQL migrations for:
- Users table (authentication & profiles)
- Resumes table (resume storage)
- Preferences table (job search preferences)
- Companies table (company database)
- Emails table (email tracking)
- Activity logs table (user activity tracking)

See `scripts/init-db.sql` for the complete schema.

## Components

### Reusable Components
- `StatCard` - Display statistics with icons
- `CompanyCard` - Show company information with match score
- `EmailTemplate` - Email preview and editing
- `Sidebar` - Navigation sidebar
- `Header` - Top navigation bar

### UI Components (shadcn/ui)
- Button
- Card
- Input
- Textarea
- Badge
- Checkbox
- Select
- Toast notifications

## Utilities

- `useAuth` - Authentication hook
- `helpers.ts` - Formatting, validation, and helper functions
- Email validation and formatting
- Password strength validation
- Score color mapping

## Development

### Code Style
- TypeScript for type safety
- Tailwind CSS for styling
- Component-based architecture
- Server and Client components

### Best Practices
- Mobile-first responsive design
- Accessibility with semantic HTML and ARIA
- Proper error handling
- Loading states and feedback

## Deployment

### Deploy to Vercel
1. Click the "Publish" button in v0
2. Connect your GitHub repository
3. Deploy automatically

### Environment Variables
- `DATABASE_URL` - PostgreSQL connection string (when backend ready)
- `API_KEY` - API keys for external services

## Future Enhancements

- Real database integration with PostgreSQL
- AI email generation using OpenAI or similar
- Email sending integration (SendGrid, Mailgun)
- Advanced analytics and reporting
- Email template builder
- Integration with LinkedIn
- Calendar integration for scheduling
- Multi-user team accounts

## License

This project is provided as-is for educational and commercial use.

## Support

For issues or questions, please check the troubleshooting section or contact support.
