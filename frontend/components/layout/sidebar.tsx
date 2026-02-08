'use client';

import Link from 'next/link';
import { HomeIcon, PlusCircleIcon, UserIcon } from 'lucide-react';
import { Button } from '@/components/ui/button';

export function Sidebar() {
  return (
    <aside className="hidden md:flex md:w-64 lg:w-72 flex-col border-r bg-white dark:bg-gray-800 p-4">
      <div className="flex items-center mb-8">
        <h2 className="text-xl font-bold text-indigo-600 dark:text-indigo-400">Todo App</h2>
      </div>
      <nav className="flex-1">
        <ul className="space-y-2">
          <li>
            <Button
              asChild
              variant="ghost"
              className="w-full justify-start"
            >
              <Link href="/dashboard">
                <HomeIcon className="mr-2 h-4 w-4" />
                Dashboard
              </Link>
            </Button>
          </li>
          <li>
            <Button
              asChild
              variant="ghost"
              className="w-full justify-start"
            >
              <Link href="/tasks/new">
                <PlusCircleIcon className="mr-2 h-4 w-4" />
                New Task
              </Link>
            </Button>
          </li>
          <li>
            <Button
              asChild
              variant="ghost"
              className="w-full justify-start"
            >
              <Link href="/profile">
                <UserIcon className="mr-2 h-4 w-4" />
                Profile
              </Link>
            </Button>
          </li>
        </ul>
      </nav>
    </aside>
  );
}