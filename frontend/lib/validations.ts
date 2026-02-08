import { z } from 'zod';

// Sign in form validation schema
export const signInSchema = z.object({
  email: z.string().min(1, { message: 'Email is required' }).email({ message: 'Invalid email format' }),
  password: z.string().min(1, { message: 'Password is required' }),
});

// Sign up form validation schema
export const signUpSchema = z
  .object({
    email: z.string().min(1, { message: 'Email is required' }).email({ message: 'Invalid email format' }),
    password: z.string().min(8, { message: 'Password must be at least 8 characters' }),
    confirmPassword: z.string(),
  })
  .refine((data) => data.password === data.confirmPassword, {
    message: "Passwords don't match",
    path: ['confirmPassword'],
  });

// Task form validation schema
export const taskFormSchema = z.object({
  title: z.string().min(1, { message: 'Title is required' }).max(255, { message: 'Title must be less than 255 characters' }),
  description: z.string().max(1000, { message: 'Description must be less than 1000 characters' }).optional().or(z.literal('')),
});

// Export types
export type SignInFormValues = z.infer<typeof signInSchema>;
export type SignUpFormValues = z.infer<typeof signUpSchema>;
export type TaskFormValues = z.infer<typeof taskFormSchema>;