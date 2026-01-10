# Project Rules & Guidelines

## 1. Coding Standards
- **Frontend**: Functional React components, Hooks, arrow functions.
- **Styling**: Tailwind CSS utility classes. Avoid custom CSS files unless necessary.
               I want the UI not to break easily and there should be a global file for css so that it could be managed easily. 
               The website UI should support light mode and dark mode.

- **Backend**: Type-hinted Python (FastAPI). FLAKE8 compliant.
               I want to make proper folder structure 
               Route: backend/routes/..
               Controller: backend/app/controllers/..
               Model: backend/app/models/..
               Service: backend/app/services/..
               Middleware: backend/app/middleware/..
               Helper Function: backend app/helpers/..
               config: backend/config/..
               database: connection regarding the databased should be configured in config with file name database.py
               

## 2. Naming Conventions
- **Folders**: lowercase-kebab-case (e.g., `components/auth-form`).
- **Files**: camelCase for JS/TS logic, PascalCase for React Components (e.g., `Button.js`, `utils.js`).
- **Python**: snake_case for functions/variables, PascalCase for Classes.

## 3. Architecture
- **Separation**: Keep Frontend logic in `frontend/` and Backend in `backend/`.
- **API**: Frontend calls Backend via `/api/` proxy or direct URL.

## 4. User Preferences
-  Do not create unncessary files or variables
-  Function name should be in pascal case
-  Database name should be in snake case e.g. table_name, same goes for column namre,table name as well.
- [e.g., "Prefer 'axios' over 'fetch'"]
