'use client';

import { createContext, useContext, useEffect, useState, ReactNode } from 'react';
import { apiClient } from '@/lib/api';
import AuthService from '@/lib/auth';
import { AuthState, User } from '@/types';

interface AuthContextType extends AuthState {
  login: (email: string, password: string) => Promise<void>;
  register: (email: string, password: string) => Promise<void>;
  logout: () => void;
  initializeAuth: () => void;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [authState, setAuthState] = useState<AuthState>({
    user: null,
    isAuthenticated: false,
    isLoading: true,
    token: null,
  });

  const initializeAuth = async () => {
    setAuthState(prev => ({ ...prev, isLoading: true }));

    try {
      const isValid = await AuthService.validateToken();
      if (isValid) {
        const token = AuthService.getToken();
        
        // Fetch user details after validating the token
        try {
          const userResponse = await apiClient.get('/auth/me');
          const user = userResponse.data;
          
          setAuthState({
            user,
            isAuthenticated: true,
            isLoading: false,
            token,
          });
        } catch (userError) {
          console.error('Error fetching user details:', userError);
          // If token is valid but user details can't be fetched, still authenticate
          setAuthState({
            user: null,
            isAuthenticated: true,
            isLoading: false,
            token,
          });
        }
      } else {
        // Token is invalid or expired, clear it
        AuthService.logout();
        setAuthState({
          user: null,
          isAuthenticated: false,
          isLoading: false,
          token: null,
        });
      }
    } catch (error) {
      console.error('Error initializing auth:', error);
      setAuthState({
        user: null,
        isAuthenticated: false,
        isLoading: false,
        token: null,
      });
    }
  };

  useEffect(() => {
    initializeAuth();
  }, []);

  const login = async (email: string, password: string) => {
    try {
      const response = await AuthService.login({ email, password });
      
      // Fetch user details after successful login
      const userResponse = await apiClient.get('/auth/me');
      const user = userResponse.data;
      
      setAuthState({
        user,
        isAuthenticated: true,
        isLoading: false,
        token: response.access_token,
      });
    } catch (error: any) {
      throw error;
    }
  };

  const register = async (email: string, password: string) => {
    try {
      const response = await AuthService.register({ email, password });
      
      // Fetch user details after successful registration
      const userResponse = await apiClient.get('/auth/me');
      const user = userResponse.data;
      
      setAuthState({
        user,
        isAuthenticated: true,
        isLoading: false,
        token: response.access_token,
      });
    } catch (error: any) {
      throw error;
    }
  };

  const logout = () => {
    AuthService.logout();
    setAuthState({
      user: null,
      isAuthenticated: false,
      isLoading: false,
      token: null,
    });
  };

  const value = {
    ...authState,
    login,
    register,
    logout,
    initializeAuth,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
}