'use client';

import { useState } from 'react';
import { zodResolver } from '@hookform/resolvers/zod';
import { useForm } from 'react-hook-form';
import { z } from 'zod';

import { Button } from '@/components/ui/button';
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { apiClient } from '@/lib/api';
import { useToast } from '@/hooks/use-toast';

const taskFormSchema = z.object({
  title: z.string().min(1, { message: 'Title is required' }).max(255, { message: 'Title must be less than 255 characters' }),
  description: z.string().max(1000, { message: 'Description must be less than 1000 characters' }).optional().or(z.literal('')),
});

type TaskFormValues = z.infer<typeof taskFormSchema>;

interface TaskFormProps {
  onClose: () => void;
  taskId?: number; // If provided, this is an edit form
  initialValues?: Partial<TaskFormValues>; // For editing existing tasks
}

export function TaskForm({ onClose, taskId, initialValues }: TaskFormProps) {
  const [loading, setLoading] = useState(false);
  const { toast } = useToast();

  const form = useForm<TaskFormValues>({
    resolver: zodResolver(taskFormSchema),
    defaultValues: {
      title: initialValues?.title || '',
      description: initialValues?.description || '',
    },
  });

  async function onSubmit(values: TaskFormValues) {
    setLoading(true);
    try {
      if (taskId) {
        // Update existing task
        await apiClient.put(`/tasks/${taskId}`, {
          title: values.title,
          description: values.description,
        });
        toast({
          title: 'Success',
          description: 'Task updated successfully!',
        });
      } else {
        // Create new task
        await apiClient.post('/tasks', {
          title: values.title,
          description: values.description,
        });
        toast({
          title: 'Success',
          description: 'Task created successfully!',
        });
      }
      form.reset();
      onClose();
    } catch (error: any) {
      toast({
        title: 'Error',
        description: error.response?.data?.detail || 'Failed to save task. Please try again.',
        variant: 'destructive',
      });
    } finally {
      setLoading(false);
    }
  }

  return (
    <Form {...form}>
      <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-4">
        <FormField
          control={form.control}
          name="title"
          render={({ field }) => (
            <FormItem>
              <FormLabel>Title *</FormLabel>
              <FormControl>
                <Input placeholder="Task title..." {...field} />
              </FormControl>
              <FormMessage />
            </FormItem>
          )}
        />
        <FormField
          control={form.control}
          name="description"
          render={({ field }) => (
            <FormItem>
              <FormLabel>Description</FormLabel>
              <FormControl>
                <Textarea
                  placeholder="Task description..."
                  rows={3}
                  {...field}
                />
              </FormControl>
              <FormMessage />
            </FormItem>
          )}
        />
        <div className="flex justify-end space-x-2 pt-4">
          <Button type="button" variant="outline" onClick={onClose}>
            Cancel
          </Button>
          <Button type="submit" disabled={loading}>
            {loading ? (taskId ? 'Updating...' : 'Creating...') : taskId ? 'Update Task' : 'Create Task'}
          </Button>
        </div>
      </form>
    </Form>
  );
}