# HAWK Migration Guide: From Current Structure to Ideal Structure

This guide explains how to transform the current codebase into the ideal structure described in `README.md`. It includes a step-by-step plan, exact move/rename instructions, and notes about files that need to be split later.

## Scope and Goal

- Bring the repository layout in line with the ideal structure without changing runtime behavior.
- Defer large refactors (e.g., splitting monolithic files) but place stubs/targets so the next steps are obvious.

## Phased Plan

1) Immediate filesystem reorganization (safe moves/renames only)
2) Backend modularization (split monolithic files into `api/`, `services/`, `models/`, `utils/`)
3) Frontend modularization (split `App.jsx` into feature folders)
4) Consolidate AI assets into `ai_models/`
5) Add infrastructure/docs scaffolding as per ideal structure

## Top-Level Directory Targets

Target root layout after Phase 1 moves:

```
hawk/
├── README.md
├── MIGRATION_GUIDE.md
├── CURRENT_STRUCTURE.md
├── TWILIO_SETUP_GUIDE.md
├── start.sh
├── start.bat
│
├── backend/
├── frontend/
├── ai_models/
├── infrastructure/              (new)
├── scripts/                     (new)
└── legacy/
```

## File Mapping: Current → Ideal

The following tables list where each current file should go. Items marked [SPLIT LATER] keep behavior now but should be broken up in Phase 2/3.

### Backend (Flask)

Current path → Target path (action)

- `backend/app.py` → `backend/run.py` (rename) [SPLIT LATER into `backend/api/*`]
- `backend/config.py` → `backend/config.py` (no change)
- `backend/auth.py` → `backend/api/auth.py` (move; later keep only routing; business logic to `services/auth_service.py`)
- `backend/ai_interface.py` → `backend/services/ai_service.py` (move+rename)
- `backend/alert_system.py` → `backend/services/alert_service.py` (move+rename)
- `backend/data_ingestion.py` → `backend/services/data_ingestion.py` (move)
- `backend/check_data.py` → `backend/utils/validators.py` (move+rename)
- `backend/models.py` →
  - `backend/models/database.py` (extract Mongo connection)
  - `backend/models/user.py` (extract) [SPLIT LATER]
  - `backend/models/threat.py` (extract) [SPLIT LATER]
  - `backend/models/alert.py` (extract) [SPLIT LATER]
  (Phase 1: move file to `backend/models/database.py` and keep imports working via re-exports; Phase 2: actually split.)
- `backend/setup_twilio.py` → `scripts/setup_twilio.py` (move)
- `backend/test_twilio.py` → `backend/tests/integration/test_twilio.py` (move)
- `backend/test_setup.py` → `backend/tests/utils/test_setup.py` (move)
- `backend/env.example` → `backend/.env.example` (rename to dotfile)
- `backend/requirements.txt` → `backend/requirements.txt` (no change)

New backend folders to create now:

- `backend/api/` (routes: `auth.py`, `threats.py`, `users.py`, `alerts.py` in Phase 2)
- `backend/services/`
- `backend/models/`
- `backend/utils/`
- `backend/tests/` (with `integration/` and `utils/`)
- `backend/migrations/` (placeholder for future DB migrations)

### Frontend (React)

Current path → Target path (action)

- `frontend/public/index.html` → `frontend/public/index.html` (no change)
- `frontend/src/index.js` → `frontend/src/index.js` (no change)
- `frontend/src/index.css` → `frontend/src/styles/globals.css` (move+rename) [OPTIONAL now]
- `frontend/src/App.jsx` → `frontend/src/App.jsx` (no change) [SPLIT LATER into components/pages]
- `frontend/tailwind.config.js` → `frontend/tailwind.config.js` (no change)
- `frontend/package.json` + `package-lock.json` → no change

Create these folders for Phase 3 refactor:

- `frontend/src/components/{common,auth,threats,dashboard}`
- `frontend/src/pages/`
- `frontend/src/hooks/`
- `frontend/src/services/`
- `frontend/src/context/`
- `frontend/src/utils/`
- `frontend/src/styles/` (and move `index.css` → `styles/globals.css`)

### AI/ML Assets

Consolidate legacy AI files into `ai_models/bomb_threat_detection/`:

Current path → Target path (action)

- `hawk/bomb_threat_detection/models/bomb_detection_model.h5` → `ai_models/bomb_threat_detection/models/bomb_detection_model.h5` (move)
- `hawk/bomb_threat_detection/models/tokenizer.pkl` → `ai_models/bomb_threat_detection/models/tokenizer.pkl` (move)
- `hawk/bomb_threat_detection/src/experiments.ipynb` → `ai_models/bomb_threat_detection/notebooks/experiments.ipynb` (move)
- `hawk/bomb_threat_detection/src/prediction.ipynb` → `ai_models/bomb_threat_detection/notebooks/prediction.ipynb` (move)
- `hawk/bomb_threat_detection/src/synthetic_complex_bomb_threats.csv` → `ai_models/bomb_threat_detection/data/synthetic_complex_bomb_threats.csv` (move)
- `hawk/bomb_threat_detection/app/app.py` (legacy serving app) → `legacy/hawk/bomb_threat_detection/app/app.py` (move under legacy; optional retire)
- `hawk/bomb_threat_detection/requirements.txt` → `ai_models/bomb_threat_detection/requirements.txt` (move)
- `hawk/bomb_threat_detection/README.md` → `ai_models/bomb_threat_detection/README.md` (move)

Update backend `.env` references accordingly:

- `AI_MODEL_PATH=ai_models/bomb_threat_detection/models/bomb_detection_model.h5`
- `TOKENIZER_PATH=ai_models/bomb_threat_detection/models/tokenizer.pkl`

### Scripts and Ops

Create `scripts/` and move operational scripts there:

Current path → Target path (action)

- `backend/setup_twilio.py` → `scripts/setup_twilio.py` (move)
- Add new (optional): `scripts/setup.sh`, `scripts/deploy.sh`, `scripts/backup.sh`, `scripts/migrate.py`

### Infrastructure and Docs

Create scaffolding to match ideal structure (empty or placeholder files are fine initially):

- `infrastructure/docker/{Dockerfile.backend,Dockerfile.frontend,Dockerfile.nginx}`
- `infrastructure/kubernetes/{namespace.yaml,backend-deployment.yaml,frontend-deployment.yaml,ingress.yaml}`
- `infrastructure/terraform/{main.tf,variables.tf,outputs.tf}`
- `docs/{API.md,DEPLOYMENT.md,DEVELOPMENT.md,SECURITY.md,CONTRIBUTING.md}`

### Legacy

- Move the entire `hawk/` directory (ACM and legacy model app) under `legacy/` to avoid confusion with the project root name.

Current path → Target path (action)

- `hawk/` → `legacy/hawk/` (move directory)

Note: The ACM mini-site under `hawk/acm/` remains accessible in `legacy/hawk/acm/`.

## Suggested Git-Friendly Move Commands

Use these commands to preserve history (adjust for your shell and OS). Paths assume repository root.

### Bash (macOS/Linux/Git Bash)

```bash
# Create folders
mkdir -p backend/api backend/services backend/models backend/utils backend/tests/integration backend/tests/utils backend/migrations \
         frontend/src/{components/common,components/auth,components/threats,components/dashboard,pages,hooks,services,context,utils,styles} \
         ai_models/bomb_threat_detection/{models,data,notebooks,src} scripts infrastructure/{docker,kubernetes,terraform} docs legacy

# Backend moves/renames
git mv backend/app.py backend/run.py
git mv backend/auth.py backend/api/auth.py || mv backend/auth.py backend/api/auth.py
git mv backend/ai_interface.py backend/services/ai_service.py || mv backend/ai_interface.py backend/services/ai_service.py
git mv backend/alert_system.py backend/services/alert_service.py || mv backend/alert_system.py backend/services/alert_service.py
git mv backend/data_ingestion.py backend/services/data_ingestion.py || mv backend/data_ingestion.py backend/services/data_ingestion.py
git mv backend/check_data.py backend/utils/validators.py || mv backend/check_data.py backend/utils/validators.py
git mv backend/models.py backend/models/database.py || mv backend/models.py backend/models/database.py
git mv backend/test_twilio.py backend/tests/integration/test_twilio.py || mv backend/test_twilio.py backend/tests/integration/test_twilio.py
git mv backend/test_setup.py backend/tests/utils/test_setup.py || mv backend/test_setup.py backend/tests/utils/test_setup.py
git mv backend/env.example backend/.env.example || mv backend/env.example backend/.env.example

# Scripts
git mv backend/setup_twilio.py scripts/setup_twilio.py || mv backend/setup_twilio.py scripts/setup_twilio.py

# Frontend optional CSS move
[ -f frontend/src/index.css ] && git mv frontend/src/index.css frontend/src/styles/globals.css || true

# AI assets consolidation
git mv hawk/bomb_threat_detection/models/bomb_detection_model.h5 ai_models/bomb_threat_detection/models/bomb_detection_model.h5 || true
git mv hawk/bomb_threat_detection/models/tokenizer.pkl ai_models/bomb_threat_detection/models/tokenizer.pkl || true
git mv hawk/bomb_threat_detection/src/experiments.ipynb ai_models/bomb_threat_detection/notebooks/experiments.ipynb || true
git mv hawk/bomb_threat_detection/src/prediction.ipynb ai_models/bomb_threat_detection/notebooks/prediction.ipynb || true
git mv "hawk/bomb_threat_detection/src/synthetic_complex_bomb_threats.csv" ai_models/bomb_threat_detection/data/synthetic_complex_bomb_threats.csv || true
git mv hawk/bomb_threat_detection/requirements.txt ai_models/bomb_threat_detection/requirements.txt || true
git mv hawk/bomb_threat_detection/README.md ai_models/bomb_threat_detection/README.md || true

# Move the legacy folder
git mv hawk legacy/hawk || mv hawk legacy/hawk
```

### PowerShell (Windows)

```powershell
# Create folders
New-Item -ItemType Directory -Force -Path backend/api, backend/services, backend/models, backend/utils, backend/tests/integration, backend/tests/utils, backend/migrations | Out-Null
New-Item -ItemType Directory -Force -Path frontend/src/components/common, frontend/src/components/auth, frontend/src/components/threats, frontend/src/components/dashboard, frontend/src/pages, frontend/src/hooks, frontend/src/services, frontend/src/context, frontend/src/utils, frontend/src/styles | Out-Null
New-Item -ItemType Directory -Force -Path ai_models/bomb_threat_detection/models, ai_models/bomb_threat_detection/data, ai_models/bomb_threat_detection/notebooks, ai_models/bomb_threat_detection/src | Out-Null
New-Item -ItemType Directory -Force -Path scripts, infrastructure/docker, infrastructure/kubernetes, infrastructure/terraform, docs, legacy | Out-Null

# Backend moves/renames
git mv backend/app.py backend/run.py
git mv backend/auth.py backend/api/auth.py
git mv backend/ai_interface.py backend/services/ai_service.py
git mv backend/alert_system.py backend/services/alert_service.py
git mv backend/data_ingestion.py backend/services/data_ingestion.py
git mv backend/check_data.py backend/utils/validators.py
git mv backend/models.py backend/models/database.py
git mv backend/test_twilio.py backend/tests/integration/test_twilio.py
git mv backend/test_setup.py backend/tests/utils/test_setup.py
git mv backend/env.example backend/.env.example

# Scripts
git mv backend/setup_twilio.py scripts/setup_twilio.py

# Frontend optional CSS move
if (Test-Path frontend/src/index.css) { git mv frontend/src/index.css frontend/src/styles/globals.css }

# AI assets consolidation
if (Test-Path hawk/bomb_threat_detection/models/bomb_detection_model.h5) { git mv "hawk/bomb_threat_detection/models/bomb_detection_model.h5" "ai_models/bomb_threat_detection/models/bomb_detection_model.h5" }
if (Test-Path hawk/bomb_threat_detection/models/tokenizer.pkl) { git mv "hawk/bomb_threat_detection/models/tokenizer.pkl" "ai_models/bomb_threat_detection/models/tokenizer.pkl" }
if (Test-Path hawk/bomb_threat_detection/src/experiments.ipynb) { git mv "hawk/bomb_threat_detection/src/experiments.ipynb" "ai_models/bomb_threat_detection/notebooks/experiments.ipynb" }
if (Test-Path hawk/bomb_threat_detection/src/prediction.ipynb) { git mv "hawk/bomb_threat_detection/src/prediction.ipynb" "ai_models/bomb_threat_detection/notebooks/prediction.ipynb" }
if (Test-Path "hawk/bomb_threat_detection/src/synthetic_complex_bomb_threats.csv") { git mv "hawk/bomb_threat_detection/src/synthetic_complex_bomb_threats.csv" "ai_models/bomb_threat_detection/data/synthetic_complex_bomb_threats.csv" }
if (Test-Path hawk/bomb_threat_detection/requirements.txt) { git mv "hawk/bomb_threat_detection/requirements.txt" "ai_models/bomb_threat_detection/requirements.txt" }
if (Test-Path hawk/bomb_threat_detection/README.md) { git mv "hawk/bomb_threat_detection/README.md" "ai_models/bomb_threat_detection/README.md" }

# Move the legacy folder
if (Test-Path hawk) { git mv hawk legacy/hawk }
```

## Backend Refactor Tasks (Phase 2)

- Create `backend/api/{auth.py,threats.py,users.py,alerts.py}` and move only route handlers here.
- Move business logic from routes to `backend/services/{auth_service.py,ai_service.py,alert_service.py,data_ingestion.py}`.
- Split `backend/models/database.py` into `database.py` + entity models: `user.py`, `threat.py`, `alert.py`.
- Add `backend/utils/{helpers.py,decorators.py}` as needed; keep validations in `validators.py`.
- Keep `backend/run.py` as the Flask app entry point importing blueprints from `backend/api/`.

## Frontend Refactor Tasks (Phase 3)

- Move UI pieces from `App.jsx` into `src/components/*`.
- Add `src/pages/{HomePage.jsx,LoginPage.jsx,DashboardPage.jsx,NotFoundPage.jsx}` and route via React Router.
- Extract API calls into `src/services/{api.js,authService.js,threatService.js,alertService.js}`.
- Add `src/hooks/{useAuth.js,useThreats.js,useAlerts.js}`.
- Move global CSS into `src/styles/` and add component/theme styles as needed.

## Configuration Updates

- Backend `.env` keys remain the same, but update model paths as shown above.
- Frontend `.env` can remain: `REACT_APP_API_URL` and `REACT_APP_WS_URL`.

## Validation Checklist

- [ ] App still starts: `python backend/run.py` (or `python backend/app.py` until routes split)
- [ ] Frontend still starts: `npm start` in `frontend/`
- [ ] Threat prediction endpoint works with new AI paths
- [ ] Twilio test passes from `backend/tests/integration/test_twilio.py`
- [ ] Legacy code accessible only under `legacy/`

## Notes

- The moves above are file-organization changes; aim to avoid breaking imports by adding transitional re-exports where necessary during Phase 2.
- Commit after each logical batch of moves; run the app between batches.


