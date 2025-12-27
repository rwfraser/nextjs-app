# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Common Commands

### Development
```powershell
npm run dev          # Start development server on http://localhost:3000
npm run build        # Build production bundle
npm start            # Start production server (run build first)
npm run lint         # Run ESLint
```

### Package Management
```powershell
npm install          # Install dependencies
npm install <pkg>    # Add new dependency
```

## Architecture Overview

This is a Next.js 16.1.1 application using the **App Router** architecture (not Pages Router).

### Key Technologies
- **Next.js 16** with App Router
- **React 19** 
- **TypeScript 5** with strict mode enabled
- **Tailwind CSS 4** via PostCSS plugin
- **ESLint 9** with Next.js config

### Project Structure
- `app/` - App Router directory containing routes and layouts
  - `layout.tsx` - Root layout with font configuration (Geist Sans, Geist Mono)
  - `page.tsx` - Home page route
  - `globals.css` - Global Tailwind styles
  - `favicon.ico` - Site favicon
- `public/` - Static assets served from root (SVG icons)
- `next.config.ts` - Next.js configuration (TypeScript)
- `tsconfig.json` - TypeScript config with path alias `@/*` pointing to project root

### Routing System
Uses **App Router** (not Pages Router):
- Routes defined by folder structure in `app/` directory
- `page.tsx` files define route components
- `layout.tsx` files define shared layouts
- Server Components by default (unless marked with 'use client')

### TypeScript Configuration
- Strict mode enabled
- Path alias: `@/*` maps to project root (e.g., `import x from '@/app/layout'`)
- Target: ES2017
- Module resolution: bundler

### Styling
- Tailwind CSS 4 configured via PostCSS (`@tailwindcss/postcss`)
- Global styles in `app/globals.css`
- Dark mode support using `dark:` variants
- Custom fonts: Geist Sans and Geist Mono loaded via `next/font/google`

## Development Notes

### When Adding New Routes
Create folders in `app/` with `page.tsx` files:
- `app/about/page.tsx` → `/about`
- `app/blog/[slug]/page.tsx` → `/blog/:slug` (dynamic route)

### When Adding Components
By default, components are Server Components. Add `'use client'` directive at top of file only when using:
- React hooks (useState, useEffect, etc.)
- Browser APIs
- Event handlers

### TypeScript Imports
Use the `@/*` path alias for cleaner imports:
```typescript
import Component from '@/app/components/Component'
```

### Build Output
- `.next/` - Build output directory (gitignored)
- Production builds optimized automatically by Next.js

### Environment Variables
- Use `.env.local` for local environment variables (gitignored)
- Prefix with `NEXT_PUBLIC_` to expose to browser

## Windows-Specific Notes
This project is developed on Windows with PowerShell. When running commands:
- Use PowerShell syntax (e.g., `Get-ChildItem` instead of `ls -la`)
- Path separators use backslashes in Windows filesystem
