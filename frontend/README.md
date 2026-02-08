# Todo App Frontend

A beautiful and functional todo application frontend built with Next.js 16+, TypeScript, and Tailwind CSS.

## Features

- User authentication (sign up, sign in, sign out)
- Todo management (create, read, update, delete, mark complete)
- Responsive design for mobile and desktop
- Dark/light mode support
- Beautiful UI with glassmorphism and modern design patterns
- Optimistic UI updates
- Form validation with Zod
- Type-safe development with TypeScript

## Tech Stack

- **Framework**: Next.js 16+ (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS with custom configuration
- **UI Components**: Radix UI primitives with custom styling
- **Forms**: React Hook Form with Zod validation
- **HTTP Client**: Axios
- **Icons**: Lucide React
- **Theme**: Next Themes for dark/light mode
- **State Management**: React Context API

## Installation

1. Clone the repository
2. Navigate to the frontend directory
3. Install dependencies:

```bash
npm install
# or
yarn install
```

4. Create an environment file:

```bash
cp .env.local.example .env.local
```

5. Update the environment variables in `.env.local` with your configuration

## Running the Application

### Development

```bash
npm run dev
# or
yarn dev
```

The application will be available at [http://localhost:3000](http://localhost:3000)

### Production

```bash
# Build the application
npm run build
# or
yarn build

# Run the production build
npm run start
# or
yarn start
```

## Project Structure

```
frontend/
├── app/                    # Next.js App Router pages
│   ├── layout.tsx          # Root layout
│   ├── page.tsx            # Home page
│   ├── providers.tsx       # Application providers
│   ├── auth/              # Authentication pages
│   │   ├── sign-in/page.tsx
│   │   └── sign-up/page.tsx
│   └── dashboard/         # Protected routes
│       ├── layout.tsx
│       └── page.tsx
├── components/            # Reusable React components
│   ├── ui/               # Base UI components
│   ├── auth/             # Authentication components
│   ├── tasks/            # Task management components
│   └── layout/           # Layout components
├── lib/                  # Utilities and helper functions
│   ├── api.ts            # API client configuration
│   ├── auth.ts           # Authentication service
│   └── utils.ts          # Utility functions
├── hooks/                # Custom React hooks
│   └── use-toast.ts      # Toast hook implementation
├── types/                # TypeScript type definitions
├── public/               # Static assets
├── styles/               # Global styles
│   └── globals.css       # Tailwind imports and custom styles
├── .env.local.example    # Environment variables example
├── middleware.ts         # Next.js middleware for route protection
├── next.config.js        # Next.js configuration
├── tailwind.config.js    # Tailwind CSS configuration
├── tsconfig.json         # TypeScript configuration
├── package.json          # Dependencies and scripts
└── README.md             # This file
```

## Environment Variables

- `NEXT_PUBLIC_API_BASE_URL`: The base URL for the backend API
- `NEXTAUTH_URL`: The URL of your Next.js application
- `NEXTAUTH_SECRET`: Secret used for encrypting JWTs
- `NODE_ENV`: Environment mode (development/production)

## API Integration

The frontend communicates with the backend API through the `apiClient` instance configured in `lib/api.ts`. All authenticated requests automatically include the JWT token from localStorage in the Authorization header.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## License

This project is licensed under the MIT License.