import './globals.css';
import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import { Providers } from '@/app/providers';

const inter = Inter({
  subsets: ['latin'],
  display: 'swap',           // recommended → prevents invisible text
});

export const metadata: Metadata = {
  title: 'Todo App',
  description: 'A beautiful and functional todo application',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={`${inter.className} min-h-screen bg-white text-black`}>
        <Providers>
          {children}
        </Providers>
      </body>
    </html>
  );
}
