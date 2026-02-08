# Quickstart Guide: Frontend for Todo Application

## Prerequisites
- Node.js 18+ (recommended: use LTS version)
- npm or yarn package manager
- Git
- Access to the backend API (running on http://localhost:8000/api/v1 by default)

## Setup Instructions

### 1. Clone and Navigate
```bash
git clone <repository-url>
cd frontend
```

### 2. Install Dependencies
```bash
npm install
# or
yarn install
```

### 3. Configure Environment Variables
Create a `.env.local` file in the frontend root directory:
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api/v1
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=your-nextauth-secret-key
```

### 4. Run the Development Server
```bash
npm run dev
# or
yarn dev
```

The application will start on `http://localhost:3000`

## Project Structure Overview

```
frontend/
├── app/                    # Next.js 16+ App Router pages
│   ├── layout.tsx          # Root layout
│   ├── page.tsx            # Home page
│   ├── auth/              # Authentication pages
│   │   ├── sign-in/page.tsx
│   │   └── sign-up/page.tsx
│   └── dashboard/         # Protected routes
│       └── page.tsx
├── components/            # Reusable React components
│   ├── ui/               # Base UI components
│   ├── auth/             # Authentication components
│   └── tasks/            # Task management components
├── lib/                  # Utilities and helper functions
├── hooks/                # Custom React hooks
├── types/                # TypeScript type definitions
├── public/               # Static assets
└── styles/               # Global styles
```

## Key Commands

```bash
# Development
npm run dev

# Build for production
npm run build

# Run production build locally
npm run start

# Run tests
npm run test

# Lint code
npm run lint

# Format code
npm run format
```

## Environment Configuration

### Development
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api/v1
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=dev-secret-change-in-production
NODE_ENV=development
```

### Production
```env
NEXT_PUBLIC_API_BASE_URL=https://api.yourdomain.com/v1
NEXTAUTH_URL=https://yourdomain.com
NEXTAUTH_SECRET=your-production-secret
NODE_ENV=production
```

## Running with Backend

### Option 1: Separate Terminals
Terminal 1 (Backend):
```bash
cd backend
uvicorn src.main:app --reload
```

Terminal 2 (Frontend):
```bash
cd frontend
npm run dev
```

### Option 2: Using Docker Compose
```bash
# From the root directory
docker-compose -f docker-compose.frontend.yml up
```

## Testing the Application

1. Visit `http://localhost:3000` in your browser
2. Click "Sign Up" to create a new account
3. Log in with your credentials
4. Add, edit, complete, and delete tasks to test functionality
5. Verify that all UI interactions work smoothly

## Troubleshooting

### Common Issues

1. **API Connection Errors**: Verify backend is running and URL is correct in environment variables
2. **Authentication Issues**: Check that JWT tokens are properly stored and sent with requests
3. **Build Errors**: Clear node_modules and reinstall dependencies
4. **Hot Reload Not Working**: Restart development server
5. **CORS Issues**: Ensure backend allows requests from frontend origin

### Port Conflicts
- Frontend runs on port 3000 by default
- Backend runs on port 8000 by default
- Update ports in environment variables if conflicts occur

## Next Steps

1. Customize the UI to match your design requirements
2. Add additional features beyond the basic todo functionality
3. Implement comprehensive testing (unit, integration, E2E)
4. Set up CI/CD pipeline for automated deployment
5. Add performance monitoring and error tracking