'use client';

import { AuthProvider } from '@/components/providers/auth-provider';
import { ThemeProvider } from '@/components/providers/theme-provider';
import { GlobalProviders } from '@/components/providers/global-providers';

export function Providers({ children }: { children: React.ReactNode }) {
  return (
    <ThemeProvider
      attribute="class"
      defaultTheme="light"
      enableSystem={false}
      disableTransitionOnChange
    >
      <AuthProvider>
        <GlobalProviders>
          {children}
        </GlobalProviders>
      </AuthProvider>
    </ThemeProvider>
  );
}