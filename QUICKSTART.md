# Quick Start Guide

## Intelligent Reskilling Pathfinder System

Complete setup guide to run the full-stack application.

---

## Prerequisites

- **Python 3.11+**
- **Node.js 18+**
- **4GB RAM** minimum

---

## Backend Setup (FastAPI + ML)

### 1. Install Python Dependencies

```bash
cd backend
pip install -r ../requirements.txt
```

### 2. Test Backend

```bash
# Run tests
python ../test_backend.py
```

Expected output:
```
✓ TEST 1: Sentence Embeddings PASSED
✓ TEST 2: Knowledge Graph PASSED
✓ TEST 3: Pathfinding PASSED
```

### 3. Start Backend Server

```bash
# From project root
python -m uvicorn backend.main:app --reload
```

Backend will be available at:
- **API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## Frontend Setup (Next.js)

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Start Development Server

```bash
npm run dev
```

Frontend will be available at:
- **App**: http://localhost:3000

---

## Full System Running

### Terminal 1: Backend
```bash
python -m uvicorn backend.main:app --reload
```

### Terminal 2: Frontend
```bash
cd frontend && npm run dev
```

### Access the Application

Open your browser to **http://localhost:3000**

---

## Usage Flow

1. **Select Current Profession** (e.g., "Manual QA Engineer")
2. **Select Target Profession** (e.g., "Automation QA Engineer")
3. **Click "Find Learning Path"**
4. **View Results:**
   - Interactive graph with highlighted path
   - Detailed learning steps in right panel
   - Skill distribution radar chart

---

## Demo Scenarios

### Scenario 1: QA Transformation
- **From**: Manual QA Engineer
- **To**: Automation QA Engineer
- **Expected**: Programming → Test Automation → CI/CD
- **Duration**: ~24-30 weeks

### Scenario 2: Cloud Migration
- **From**: Java Backend Developer
- **To**: Cloud Architect
- **Expected**: Docker → Kubernetes → AWS → Terraform
- **Duration**: ~35-40 weeks

### Scenario 3: Data Career Shift
- **From**: Accountant
- **To**: Data Analyst
- **Expected**: Excel → Python → SQL → Statistics → BI
- **Duration**: ~20-25 weeks

---

## Troubleshooting

### Backend Issues

**Issue**: `ModuleNotFoundError: No module named 'backend'`
```bash
# Run from project root, not backend folder
cd C:\Users\b.rybalka\Desktop\Private\AIReQualify
python -m uvicorn backend.main:app --reload
```

**Issue**: Model download fails
```bash
# Manually download model
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')"
```

### Frontend Issues

**Issue**: `Cannot find module '@/lib/api'`
```bash
# Ensure you're in frontend directory
cd frontend
npm install
```

**Issue**: Backend connection errors
- Verify backend is running on port 8000
- Check `next.config.mjs` proxy settings
- Ensure no CORS issues in browser console

### Common Problems

**Port Already in Use**
```bash
# Backend (8000)
lsof -ti:8000 | xargs kill -9  # macOS/Linux
netstat -ano | findstr :8000   # Windows

# Frontend (3000)
lsof -ti:3000 | xargs kill -9  # macOS/Linux
netstat -ano | findstr :3000   # Windows
```

---

## Performance Notes

- **First Request**: ~10-15s (model loading + graph building)
- **Subsequent Requests**: <100ms (cached)
- **Memory Usage**: ~2GB (backend + frontend)

---

## API Endpoints

### Skills
- `GET /api/v1/skills` - List all skills
- `GET /api/v1/skills/{id}` - Get skill details

### Professions
- `GET /api/v1/professions` - List all professions
- `GET /api/v1/professions/{id}` - Get profession details

### Pathfinding
- `POST /api/v1/pathfinding/find-path` - Find learning path
- `GET /api/v1/pathfinding/graph` - Get knowledge graph

---

## Development Tips

### Hot Reload

Both backend and frontend support hot reload:
- **Backend**: Auto-reloads on Python file changes
- **Frontend**: Auto-reloads on TypeScript/CSS changes

### API Testing

Use Swagger UI for interactive API testing:
http://localhost:8000/docs

### Debugging

**Backend Logs**: Terminal 1 output
**Frontend Logs**: Browser console + Terminal 2

---

## Production Build

### Backend
```bash
# Use production ASGI server
gunicorn backend.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Frontend
```bash
cd frontend
npm run build
npm start
```

---

## Next Steps

1. ✅ Verify both servers are running
2. ✅ Test with demo scenarios
3. ✅ Explore API documentation
4. ✅ Customize for your use case

---

## Support

For issues or questions:
- Check `/docs` folder for detailed documentation
- Review error logs in terminal
- Consult README.md files in each directory

---

**Enjoy exploring intelligent career pathfinding! 🚀**
