import { NextRequest, NextResponse } from 'next/server';

// Protect routes that require authentication
export function middleware(request: NextRequest) {
  // Define protected routes
  const protectedPaths = ['/dashboard', '/tasks', '/profile'];
  const isProtectedRoute = protectedPaths.some(path =>
    request.nextUrl.pathname.startsWith(path)
  );

  // Check if user is authenticated (has token in localStorage)
  // Since middleware runs server-side, we can't directly access localStorage
  // Instead, we'll check for the presence of the token in the request headers
  // (this would be set by a client-side wrapper or by sending the token with requests)

  // For now, we'll allow all requests but in a real app you would verify the token
  if (isProtectedRoute) {
    // In a real implementation, you would verify the JWT token here
    // and redirect to login if it's invalid/expired
  }

  return NextResponse.next();
}

// Define which paths the middleware should run on
export const config = {
  matcher: [
    /*
     * Match all request paths except for the ones starting with:
     * - api (API routes)
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico (favicon file)
     */
    {
      source: '/((?!api|_next/static|_next/image|favicon.ico).*)',
      missing: [
        { type: 'header', key: 'next-router-prefetch' },
        { type: 'header', key: 'purpose', value: 'prefetch' }
      ]
    }
  ]
};