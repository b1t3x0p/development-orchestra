import { NextResponse } from 'next/server';

export async function GET() {
  return NextResponse.json({
    status: 'ok',
    service: '{{PROJECT_NAME}}',
    timestamp: new Date().toISOString(),
  });
}
