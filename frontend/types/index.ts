// User-related types
export interface User {
  id: number;
  email: string;
  createdAt: string;
  updatedAt: string;
}

// Task-related types
export interface Task {
  id: number;
  title: string;
  description?: string | null;
  isCompleted: boolean;
  userId: number;
  createdAt: string;
  updatedAt: string;
}

export interface TaskFormData {
  title: string;
  description?: string;
}

export interface TaskUpdateData extends Partial<TaskFormData> {
  isCompleted?: boolean;
}

// Authentication types
export interface AuthState {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  token: string | null;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegisterData {
  email: string;
  password: string;
}

// API response types
export interface LoginResponse {
  access_token: string;
  token_type: string;
}

export interface ApiErrorResponse {
  detail: string;
}

export interface ValidationErrorResponse {
  detail: string;
  body?: Array<{
    loc: string[];
    msg: string;
    type: string;
  }>;
}

// Task list state
export interface TaskListState {
  tasks: Task[];
  loading: boolean;
  error: string | null;
  filters: {
    completed?: boolean;
    search?: string;
  };
  pagination: {
    page: number;
    limit: number;
    total: number;
  };
}

// Form state
export interface FormState {
  loading: boolean;
  error: string | null;
  success: boolean;
}