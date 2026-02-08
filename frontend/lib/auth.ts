import { apiClient } from './api';

interface User {
  id: number;
  email: string;
  createdAt: string;
  updatedAt: string;
}

interface LoginCredentials {
  email: string;
  password: string;
}

interface RegisterData {
  email: string;
  password: string;
}

interface LoginResponse {
  access_token: string;
  token_type: string;
}

interface ApiResponse<T> {
  data: T;
  status: number;
}

class AuthService {
  static async login(credentials: LoginCredentials): Promise<LoginResponse> {
    try {
      const response = await apiClient.post<LoginResponse>('/auth/login', {
        email: credentials.email,
        password: credentials.password,
      });
      // Store token in localStorage
      localStorage.setItem('auth_token', response.data.access_token);
      return response.data;
    } catch (error: any) {
      throw new Error(error.response?.data?.detail || 'Login failed');
    }
  }

  static async register(userData: RegisterData): Promise<LoginResponse> {
    try {
      const response = await apiClient.post<LoginResponse>('/auth/register', {
        email: userData.email,
        password: userData.password,
      });
      // Store token in localStorage
      localStorage.setItem('auth_token', response.data.access_token);
      return response.data;
    } catch (error: any) {
      throw new Error(error.response?.data?.detail || 'Registration failed');
    }
  }

  static logout(): void {
    localStorage.removeItem('auth_token');
    // Optionally redirect to login page
    window.location.href = '/auth/sign-in';
  }

  static isAuthenticated(): boolean {
    const token = localStorage.getItem('auth_token');
    return !!token;
  }

  static getToken(): string | null {
    return localStorage.getItem('auth_token');
  }

  static async validateToken(): Promise<boolean> {
    try {
      const token = localStorage.getItem('auth_token');
      if (!token) {
        return false;
      }

      // Check if token is expired by decoding the payload
      const payload = AuthService.decodeToken(token);
      if (payload && payload.exp) {
        const currentTime = Math.floor(Date.now() / 1000);
        if (currentTime >= payload.exp) {
          // Token is expired
          return false;
        }
      }

      // Optionally verify token with backend
      const response = await apiClient.get('/auth/me');
      return !!response.data && !!response.data.id;
    } catch (error) {
      console.error('Token validation failed:', error);
      return false;
    }
  }

  private static decodeToken(token: string): any {
    try {
      const parts = token.split('.');
      if (parts.length !== 3) {
        console.error('Invalid token format');
        return null;
      }

      const payload = parts[1];
      const base64 = payload.replace(/-/g, '+').replace(/_/g, '/');
      const pad = base64.length % 4;
      const paddedBase64 = pad ? base64 + '='.repeat(4 - pad) : base64;
      const decodedPayload = atob(paddedBase64);
      return JSON.parse(decodedPayload);
    } catch (error) {
      console.error('Error decoding token:', error);
      return null;
    }
  }
}

export default AuthService;