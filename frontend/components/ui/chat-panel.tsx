'use client';

import { useState, useRef, useEffect } from 'react';
import { X, Send, Bot, User } from 'lucide-react';
import { Button } from './button';
import { Input } from './input';

interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
}

interface ChatPanelProps {
  onClose: () => void;
}

export const ChatPanel = ({ onClose }: ChatPanelProps) => {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: '1',
      role: 'assistant',
      content: 'Hello! I\'m your AI assistant. How can I help you manage your tasks today?',
      timestamp: new Date(),
    }
  ]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  // Auto-scroll to bottom when messages change
  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!inputValue.trim() || isLoading) return;

    // Add user message
    const userMessage: Message = {
      id: Date.now().toString(),
      role: 'user',
      content: inputValue,
      timestamp: new Date(),
    };

    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // Get the token from localStorage
      const token = localStorage.getItem('auth_token');
      
      // If no token, show an error message
      if (!token) {
        const errorMessage: Message = {
          id: (Date.now() + 1).toString(),
          role: 'assistant',
          content: 'Please sign in to use the chatbot assistant.',
          timestamp: new Date(),
        };
        setMessages(prev => [...prev, errorMessage]);
        setIsLoading(false);
        return;
      }

      // Decode the JWT to get the user ID
      // We'll implement a simple JWT decoder to extract the user ID from the token
      const getUserIdFromToken = (token: string): number | null => {
        try {
          // Split the token to get the payload part
          const parts = token.split('.');
          if (parts.length !== 3) {
            console.error('Invalid token format');
            return null;
          }
          
          // Decode the payload (second part)
          // JWT payloads are base64url encoded
          const payload = parts[1];
          // Replace URL-safe base64 characters back to standard
          const base64 = payload.replace(/-/g, '+').replace(/_/g, '/');
          // Add padding if needed
          const pad = base64.length % 4;
          const paddedBase64 = pad ? base64 + '='.repeat(4 - pad) : base64;
          
          // Decode from base64
          const decodedPayload = atob(paddedBase64);
          const parsedPayload = JSON.parse(decodedPayload);
          
          // Extract user ID (could be in 'sub', 'user_id', or similar field)
          const userId = parsedPayload.sub || parsedPayload.user_id || parsedPayload.id;
          return typeof userId === 'string' ? parseInt(userId, 10) : userId;
        } catch (error) {
          console.error('Error decoding token:', error);
          return null;
        }
      };

      const userId = getUserIdFromToken(token);
      if (!userId) {
        const errorMessage: Message = {
          id: (Date.now() + 1).toString(),
          role: 'assistant',
          content: 'Unable to retrieve user information. Please sign in again.',
          timestamp: new Date(),
        };
        setMessages(prev => [...prev, errorMessage]);
        setIsLoading(false);
        return;
      }

      // Use the API base URL from environment variables
      const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';
      const fullUrl = `${API_BASE_URL.replace('/api/v1', '')}/chat/${userId}`;
      
      console.log('Making request to:', fullUrl); // Debug log
      console.log('Token exists:', !!token); // Debug log
      console.log('User ID:', userId); // Debug log
      
      const response = await fetch(fullUrl, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}` // Include the JWT token for authentication
        },
        body: JSON.stringify({
          message: inputValue,
          conversation_id: null // Will be set to actual conversation ID in a real implementation
        })
      });

      console.log('Response status:', response.status); // Debug log
      
      if (!response.ok) {
        // Handle different error statuses
        if (response.status === 401) {
          const errorMessage: Message = {
            id: (Date.now() + 1).toString(),
            role: 'assistant',
            content: 'Authentication failed. Please sign in again.',
            timestamp: new Date(),
          };
          setMessages(prev => [...prev, errorMessage]);
        } else if (response.status === 403) {
          const errorMessage: Message = {
            id: (Date.now() + 1).toString(),
            role: 'assistant',
            content: 'You do not have permission to access this feature.',
            timestamp: new Date(),
          };
          setMessages(prev => [...prev, errorMessage]);
        } else {
          // Get error details from response
          let errorText = `API call failed with status ${response.status}`;
          try {
            const errorData = await response.json();
            errorText += `: ${errorData.detail || JSON.stringify(errorData)}`;
          } catch (e) {
            // If we can't parse the error, use the status text
            errorText += ` - ${response.statusText}`;
          }
          throw new Error(errorText);
        }
        setIsLoading(false);
        return;
      }

      const data = await response.json();
      console.log('Response data:', data); // Debug log

      const assistantMessage: Message = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: data.response,
        timestamp: new Date(),
      };

      setMessages(prev => [...prev, assistantMessage]);
    } catch (error: any) {
      console.error('Error calling chat API:', error);
      const errorMessage: Message = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: `Sorry, I encountered an error: ${error.message || 'Please try again.'}`,
        timestamp: new Date(),
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="fixed bottom-24 right-6 w-full max-w-md h-[70vh] flex flex-col bg-white backdrop-blur-sm rounded-xl shadow-2xl border border-gray-300 overflow-hidden">
      {/* Header */}
      <div className="flex items-center justify-between p-4 border-b border-gray-300 bg-gradient-to-r from-green-500 to-emerald-600 text-white">
        <div className="flex items-center space-x-2">
          <Bot className="h-5 w-5" />
          <span className="font-semibold">AI Task Assistant</span>
        </div>
        <Button
          variant="ghost"
          size="sm"
          onClick={onClose}
          className="text-white hover:bg-white/20"
        >
          <X className="h-5 w-5" />
        </Button>
      </div>

      {/* Messages container */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4 bg-gray-100">
        {messages.map((message) => (
          <div
            key={message.id}
            className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
          >
            <div
              className={`max-w-[80%] rounded-2xl px-4 py-2 ${
                message.role === 'user'
                  ? 'bg-green-500 text-white rounded-br-none'
                  : 'bg-white text-gray-800 border border-gray-300 rounded-bl-none'
              }`}
            >
              <div className="flex items-start space-x-2">
                {message.role === 'assistant' && (
                  <Bot className="h-4 w-4 mt-0.5 flex-shrink-0 text-green-500" />
                )}
                <div className="whitespace-pre-wrap">{message.content}</div>
                {message.role === 'user' && (
                  <User className="h-4 w-4 mt-0.5 flex-shrink-0" />
                )}
              </div>
              <div
                className={`text-xs mt-1 ${
                  message.role === 'user' ? 'text-green-100' : 'text-gray-500'
                }`}
              >
                {message.timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
              </div>
            </div>
          </div>
        ))}
        {isLoading && (
          <div className="flex justify-start">
            <div className="max-w-[80%] rounded-2xl rounded-bl-none bg-white text-gray-800 px-4 py-2 border border-gray-300">
              <div className="flex items-center space-x-2">
                <Bot className="h-4 w-4 mt-0.5 flex-shrink-0 text-green-500" />
                <div className="flex space-x-1">
                  <div className="h-2 w-2 bg-green-500 rounded-full animate-bounce"></div>
                  <div className="h-2 w-2 bg-green-500 rounded-full animate-bounce delay-75"></div>
                  <div className="h-2 w-2 bg-green-500 rounded-full animate-bounce delay-150"></div>
                </div>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Input area */}
      <div className="border-t border-gray-300 p-4 bg-white">
        <form onSubmit={handleSubmit} className="flex space-x-2">
          <Input
            value={inputValue}
            onChange={(e) => setInputValue(e.target.value)}
            placeholder="Ask me to manage your tasks..."
            className="flex-1 rounded-full border-gray-400 focus-visible:ring-green-500 focus:border-green-500"
            disabled={isLoading}
          />
          <Button
            type="submit"
            size="icon"
            className="rounded-full bg-green-500 hover:bg-green-600"
            disabled={!inputValue.trim() || isLoading}
          >
            <Send className="h-4 w-4 text-white" />
          </Button>
        </form>
        <p className="mt-2 text-xs text-center text-gray-600">
          Powered by Cohere AI • Manage tasks with natural language
        </p>
      </div>
    </div>
  );
};