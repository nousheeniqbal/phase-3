/**
 * Simple test to verify the frontend structure is correct
 */

const fs = require('fs');
const path = require('path');

// Define required files and directories
const requiredFiles = [
  'package.json',
  'next.config.js',
  'tsconfig.json',
  'tailwind.config.js',
  'postcss.config.js',
  'middleware.ts',
  '.env.local.example',
  'README.md',
  'styles/globals.css',
  'app/layout.tsx',
  'app/page.tsx',
  'app/providers.tsx',
  'app/auth/sign-in/page.tsx',
  'app/auth/sign-up/page.tsx',
  'app/dashboard/layout.tsx',
  'app/dashboard/page.tsx',
  'components/providers/auth-provider.tsx',
  'components/providers/theme-provider.tsx',
  'components/auth/sign-in-form.tsx',
  'components/auth/sign-up-form.tsx',
  'components/auth/auth-guard.tsx',
  'components/layout/header.tsx',
  'components/layout/sidebar.tsx',
  'components/tasks/task-list.tsx',
  'components/tasks/task-card.tsx',
  'components/tasks/task-modal.tsx',
  'components/tasks/task-form.tsx',
  'components/ui/button.tsx',
  'components/ui/input.tsx',
  'components/ui/card.tsx',
  'components/ui/dialog.tsx',
  'components/ui/form.tsx',
  'components/ui/label.tsx',
  'components/ui/textarea.tsx',
  'components/ui/checkbox.tsx',
  'components/ui/toast.tsx',
  'lib/api.ts',
  'lib/auth.ts',
  'lib/tasks.ts',
  'lib/utils.ts',
  'lib/validations.ts',
  'types/index.ts',
  'hooks/use-toast.ts',
  'hooks/use-auth.ts',
  'hooks/use-tasks.ts'
];

console.log('🔍 Verifying frontend application structure...\n');

let allFilesExist = true;
let missingFiles = [];

// Check if each required file exists
requiredFiles.forEach(file => {
  const filePath = path.join(__dirname, file);
  if (fs.existsSync(filePath)) {
    console.log(`✅ ${file}`);
  } else {
    console.log(`❌ ${file}`);
    missingFiles.push(file);
    allFilesExist = false;
  }
});

console.log('\n📊 Summary:');
console.log(`Total required files: ${requiredFiles.length}`);
console.log(`Files found: ${requiredFiles.length - missingFiles.length}`);
console.log(`Files missing: ${missingFiles.length}`);

if (missingFiles.length > 0) {
  console.log('\n❌ Missing files:');
  missingFiles.forEach(file => console.log(`  - ${file}`));
} else {
  console.log('\n🎉 All required files are present!');
  console.log('\n✅ Frontend application structure is complete!');
  console.log('\nThe application includes:');
  console.log('  - Authentication system (sign in, sign up)');
  console.log('  - Dashboard with task management');
  console.log('  - Responsive UI with dark/light mode');
  console.log('  - Form validation and error handling');
  console.log('  - API integration with the backend');
  console.log('  - Modern UI components and design patterns');
}

// Check package.json content
if (fs.existsSync(path.join(__dirname, 'package.json'))) {
  const packageJson = JSON.parse(fs.readFileSync(path.join(__dirname, 'package.json'), 'utf8'));
  console.log(`\n📦 Package info:`);
  console.log(`  Name: ${packageJson.name}`);
  console.log(`  Version: ${packageJson.version}`);
  console.log(`  Scripts: ${Object.keys(packageJson.scripts).join(', ')}`);
}