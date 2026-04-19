import { NextRequest, NextResponse } from 'next/server'

export async function POST(request: NextRequest) {
  try {
    const { companyName, recipientName, recipientEmail } = await request.json()

    // Validation
    if (!companyName || !recipientName || !recipientEmail) {
      return NextResponse.json(
        { error: 'Missing required fields' },
        { status: 400 }
      )
    }

    // Simulated AI email generation
    const subject = `Exciting Opportunity at ${companyName}`
    const body = `Dear ${recipientName},

I recently came across ${companyName} and was impressed by your work in this space. Your commitment to innovation and excellence aligns well with my career goals and values.

With my background in software engineering and passion for building scalable solutions, I believe I could make a meaningful contribution to your team. I'm particularly interested in learning more about the projects your team is currently working on.

Would you be open to a brief 15-minute call next week to discuss potential opportunities? I'm flexible with timing and happy to work around your schedule.

Best regards,
Your Name`

    return NextResponse.json({
      success: true,
      data: {
        subject,
        body,
        personalizationScore: 92,
      },
    })
  } catch (error) {
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    )
  }
}
