'use client';

import { ReactNode } from 'react';
import { ChatBotButton } from '@/components/ui/chatbot-button';

export function GlobalProviders({ children }: { children: ReactNode }) {
  return (
    <>
      {children}
      <ChatBotButton />
    </>
  );
}