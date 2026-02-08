'use client';

import Link from 'next/link';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';

export default function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 to-purple-50 dark:from-gray-900 dark:to-gray-800 flex items-center justify-center p-4">
      <div className="max-w-4xl w-full space-y-8">
        <div className="text-center space-y-4">
          <h1 className="text-4xl md:text-6xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-indigo-600 to-purple-600">
            Welcome to Todo App
          </h1>
          <p className="text-lg md:text-xl text-muted-foreground max-w-2xl mx-auto">
            A beautifully designed todo application with a luxurious feel and seamless user experience
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-12">
          <Card className="bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-lg">
            <CardHeader>
              <CardTitle>Organize</CardTitle>
              <CardDescription>Create and manage your tasks efficiently</CardDescription>
            </CardHeader>
            <CardContent>
              <p>Easily add, edit, and organize your tasks with our intuitive interface.</p>
            </CardContent>
          </Card>

          <Card className="bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-lg">
            <CardHeader>
              <CardTitle>Track</CardTitle>
              <CardDescription>Monitor your progress and stay on top of deadlines</CardDescription>
            </CardHeader>
            <CardContent>
              <p>Visualize your progress and get reminders for important tasks.</p>
            </CardContent>
          </Card>

          <Card className="bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-lg">
            <CardHeader>
              <CardTitle>Achieve</CardTitle>
              <CardDescription>Cross off completed tasks and feel accomplished</CardDescription>
            </CardHeader>
            <CardContent>
              <p>Mark tasks as complete and celebrate your achievements.</p>
            </CardContent>
          </Card>
        </div>

        <div className="flex flex-col sm:flex-row gap-4 justify-center mt-12">
          <Button asChild size="lg" className="rounded-full px-8 py-6 text-base">
            <Link href="/auth/sign-up">Get Started</Link>
          </Button>
          <Button asChild variant="outline" size="lg" className="rounded-full px-8 py-6 text-base">
            <Link href="/auth/sign-in">Sign In</Link>
          </Button>
        </div>
      </div>
    </div>
  );
}