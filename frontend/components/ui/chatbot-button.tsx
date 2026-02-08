'use client';

import { useState, useEffect } from 'react';
import { Button } from './button';
import { Bot } from 'lucide-react';
import { ChatPanel } from './chat-panel';

export const ChatBotButton = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [hasMounted, setHasMounted] = useState(false);

  useEffect(() => {
    setHasMounted(true);
  }, []);

  if (!hasMounted) {
    // Don't render anything on the server to prevent hydration errors
    return null;
  }

  return (
    <>
      {/* Floating chatbot button */}
      <div className="fixed bottom-6 right-6 z-50">
        <Button
          onClick={() => setIsOpen(true)}
          className="w-16 h-16 rounded-full shadow-lg bg-gradient-to-r from-green-500 to-emerald-600 hover:from-green-600 hover:to-emerald-700 flex items-center justify-center animate-pulse"
          aria-label="Open chatbot"
        >
          <Bot className="h-7 w-7 text-white" />
        </Button>
      </div>

      {/* Chat panel modal */}
      {isOpen && (
        <div className="fixed inset-0 z-50 overflow-y-auto">
          <div className="flex items-end justify-center min-h-screen pt-4 px-4 pb-20 text-center sm:block sm:p-0">
            {/* Background overlay */}
            <div
              className="fixed inset-0 bg-gray-500 bg-opacity-75 transition-opacity"
              onClick={() => setIsOpen(false)}
              aria-hidden="true"
            />

            {/* Panel container */}
            <div className="inline-block align-bottom bg-transparent border-0 rounded-lg text-left overflow-hidden shadow-xl transform transition-all sm:my-8 sm:align-middle sm:max-w-lg sm:w-full">
              <div className="bg-transparent">
                <ChatPanel onClose={() => setIsOpen(false)} />
              </div>
            </div>
          </div>
        </div>
      )}
    </>
  );
};