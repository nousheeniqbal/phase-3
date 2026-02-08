'use client';

import { ThemeProvider } from '@/components/providers/theme-provider';
import { ReactNode, useState, useEffect } from 'react';

export function ThemeWrapper({ children }: { children: ReactNode }) {
  const [mounted, setMounted] = useState(false);

  // Wait until client mounts to avoid hydration mismatch
  useEffect(() => {
    setMounted(true);
  }, []);

  // During server-side rendering or before mounting, 
  // return children without the theme provider to prevent mismatches
  if (!mounted) {
    // Return children directly without any wrapper to prevent attribute mismatches
    return <>{children}</>;
  }

  return (
    <ThemeProvider
      attribute="class"               // Adds `class="dark"` or `class="light"`
      defaultTheme="system"           // Use system preference
      enableSystem                    // Respect system theme
      disableTransitionOnChange       // Avoid flicker
    >
      {children}
    </ThemeProvider>
  );
}
