import { NextRequest, NextResponse } from 'next/server'

const mockCompanies = [
  { id: 1, name: 'TechCorp', industry: 'Technology', size: 'Large', matchScore: 95, location: 'San Francisco, CA' },
  { id: 2, name: 'DataFlow AI', industry: 'AI/ML', size: 'Startup', matchScore: 88, location: 'New York, NY' },
  { id: 3, name: 'CloudServices Inc', industry: 'SaaS', size: 'Medium', matchScore: 82, location: 'Seattle, WA' },
  { id: 4, name: 'FinanceHub', industry: 'Finance', size: 'Large', matchScore: 79, location: 'Boston, MA' },
  { id: 5, name: 'StartupStudio', industry: 'Technology', size: 'Startup', matchScore: 75, location: 'Austin, TX' },
]

export async function GET(request: NextRequest) {
  try {
    const { searchParams } = new URL(request.url)
    const query = searchParams.get('q') || ''
    const industry = searchParams.get('industry')

    let results = mockCompanies

    if (query) {
      results = results.filter(c =>
        c.name.toLowerCase().includes(query.toLowerCase())
      )
    }

    if (industry) {
      results = results.filter(c => c.industry === industry)
    }

    return NextResponse.json({
      success: true,
      data: results,
      total: results.length,
    })
  } catch (error) {
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    )
  }
}
