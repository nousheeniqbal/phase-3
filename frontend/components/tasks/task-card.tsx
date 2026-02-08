'use client';

import { useState } from 'react';
import { Task } from '@/types';
import { Button } from '@/components/ui/button';
import { Checkbox } from '@/components/ui/checkbox';
import { apiClient } from '@/lib/api';
import { TrashIcon, PencilIcon } from 'lucide-react';

interface TaskCardProps {
  task: Task;
  onUpdate: () => void;
}

export function TaskCard({ task, onUpdate }: TaskCardProps) {
  const [isDeleting, setIsDeleting] = useState(false);

  const handleToggleComplete = async () => {
    try {
      await apiClient.patch(`/tasks/${task.id}/complete`, {
        is_completed: !task.isCompleted,
      });
      onUpdate();
    } catch (error) {
      console.error('Error toggling task completion:', error);
    }
  };

  const handleDelete = async () => {
    if (!window.confirm('Are you sure you want to delete this task?')) {
      return;
    }

    setIsDeleting(true);
    try {
      await apiClient.delete(`/tasks/${task.id}`);
      onUpdate();
    } catch (error) {
      console.error('Error deleting task:', error);
    } finally {
      setIsDeleting(false);
    }
  };

  return (
    <div className={`p-4 rounded-lg border shadow-sm transition-all ${
      task.isCompleted
        ? 'bg-green-50/30 border-green-200 dark:bg-green-900/20 dark:border-green-800'
        : 'bg-white dark:bg-gray-800 border-gray-200 dark:border-gray-700'
    }`}>
      <div className="flex items-start space-x-4">
        <div className="flex items-center h-5 mt-0.5">
          <Checkbox
            id={`task-${task.id}`}
            checked={task.isCompleted}
            onCheckedChange={handleToggleComplete}
          />
        </div>
        <div className="flex-1 min-w-0">
          <h3 className={`text-lg font-medium truncate ${
            task.isCompleted
              ? 'line-through text-gray-500 dark:text-gray-400'
              : 'text-gray-900 dark:text-white'
          }`}>
            {task.title}
          </h3>
          {task.description && (
            <p className={`mt-1 text-sm ${
              task.isCompleted
                ? 'line-through text-gray-400 dark:text-gray-500'
                : 'text-gray-600 dark:text-gray-300'
            }`}>
              {task.description}
            </p>
          )}
          <div className="mt-2 text-xs text-gray-500 dark:text-gray-400">
            Created: {new Date(task.createdAt).toLocaleDateString()}
          </div>
        </div>
        <div className="flex space-x-2">
          <Button
            variant="outline"
            size="sm"
            onClick={() => alert(`Edit task: ${task.title}`)}
          >
            <PencilIcon className="h-4 w-4" />
          </Button>
          <Button
            variant="outline"
            size="sm"
            onClick={handleDelete}
            disabled={isDeleting}
          >
            {isDeleting ? (
              <div className="h-4 w-4 animate-spin rounded-full border-2 border-transparent border-t-current" />
            ) : (
              <TrashIcon className="h-4 w-4" />
            )}
          </Button>
        </div>
      </div>
    </div>
  );
}