# Intelligent Reskilling Pathfinder - Frontend

Next.js frontend application for the Intelligent Reskilling Pathfinding system.

## Features

### 🎯 Interactive Components

1. **Profession Selector**
   - Dropdown selection for current and target professions
   - Real-time profession details display
   - Skill count indicators

2. **Knowledge Graph Visualization** (React Flow)
   - Interactive, zoomable skill graph
   - Color-coded skills by category
   - Highlighted learning path
   - Animated transitions
   - Mini-map for navigation

3. **Path Details Panel**
   - Duration estimates
   - Semantic coherence metrics
   - Step-by-step learning progression
   - Milestones tracking

4. **Skills Radar Chart** (Recharts)
   - Category distribution visualization
   - Skill gap analysis
   - Statistical breakdown

## Tech Stack

- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS + shadcn/ui
- **Graph Visualization**: React Flow
- **Charts**: Recharts
- **API Client**: Axios
- **Icons**: Lucide React

## Getting Started

### Prerequisites

- Node.js 18+
- Backend API running on http://localhost:8000

### Installation

```bash
# Install dependencies
npm install

# Start development server
npm run dev
```

The application will be available at **http://localhost:3000**

### Build for Production

```bash
npm run build
npm start
```

## Project Structure

```
frontend/
├── app/
│   ├── globals.css          # Global styles + Tailwind
│   ├── layout.tsx           # Root layout
│   └── page.tsx             # Main page
├── components/
│   ├── ui/                  # shadcn/ui base components
│   │   ├── button.tsx
│   │   ├── card.tsx
│   │   ├── select.tsx
│   │   └── badge.tsx
│   ├── ProfessionSelector.tsx    # Profession picker
│   ├── GraphVisualization.tsx    # React Flow graph
│   ├── PathDetails.tsx           # Path info panel
│   └── SkillRadarChart.tsx       # Recharts radar
├── lib/
│   ├── api.ts               # API client
│   ├── types.ts             # TypeScript types
│   └── utils.ts             # Utility functions
├── package.json
├── tsconfig.json
├── tailwind.config.ts
└── next.config.mjs
```

## API Integration

The frontend communicates with the FastAPI backend through a proxy:

```
/api/backend/* → http://localhost:8000/api/v1/*
```

This is configured in `next.config.mjs` to avoid CORS issues.

## Design System

### Colors (Tailwind CSS)

- **Primary**: Blue (#3b82f6) - Actions, paths
- **Secondary**: Slate - UI elements
- **Success**: Green - Start nodes
- **Warning**: Amber - Goal nodes
- **Muted**: Gray - Inactive states

### Skill Category Colors

- Programming: Blue
- Testing: Green
- Data Science: Purple
- Cloud Infrastructure: Orange
- Databases: Cyan
- DevOps: Red
- Tools: Yellow
- Domain Knowledge: Pink
- Soft Skills: Indigo

## Key Features for Demo

### 1. Graph Highlighting
- Path nodes are highlighted in blue
- Start node in green
- Goal node in amber
- Animated edges along the path

### 2. Responsive Layout
- Grid layout adapts to screen size
- Mobile-friendly sidebar collapse
- Touch-friendly controls

### 3. Real-time Updates
- Instant graph updates when path changes
- Loading states for async operations
- Error handling with user feedback

## Performance

- **Initial Load**: ~1-2s (graph building)
- **Path Query**: <100ms (cached graph)
- **Rendering**: 60fps with React Flow

## Troubleshooting

### Backend Connection Issues

If you see "Failed to load" errors:

1. Ensure backend is running: `python -m uvicorn backend.main:app --reload`
2. Check backend URL in `next.config.mjs`
3. Verify CORS settings in backend

### Graph Not Displaying

1. Check browser console for errors
2. Ensure React Flow styles are loaded
3. Verify graph data format from API

### Build Errors

```bash
# Clear Next.js cache
rm -rf .next

# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install
```

## Future Enhancements

- [ ] Dark mode toggle
- [ ] Export learning path as PDF
- [ ] Save/Load user progress
- [ ] Multi-path comparison
- [ ] Interactive skill filtering
- [ ] 3D graph visualization option

## License

Academic use only - Master's Thesis Project
