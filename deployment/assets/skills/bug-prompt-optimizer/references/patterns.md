# Error Detection Patterns

Use these patterns to categorize raw error logs and tailor the prompt's "Step-by-Step" instructions.

## 1. Network / Routing Errors (404, 502, CORS)
- **Symptoms**: `404 Not Found`, `Failed to load resource`, `CORS header 'Access-Control-Allow-Origin' missing`, `ERR_CONNECTION_REFUSED`.
- **Focus**:
    - URL concatenation logic (e.g., duplicated `/api/api`).
    - Proxy/Rewrite configurations (`next.config.js`, Nginx, Cloud Gateway).
    - Environment variables (baseURL).
    - Backend router mount points.

## 2. React / Hydration Errors
- **Symptoms**: `Hydration failed because the initial UI does not match`, `Text content did not match`.
- **Focus**:
    - Browser-only globals (`window`, `localStorage`) used during SSR.
    - Non-deterministic data (Dates, Math.random).
    - Invalid HTML nesting (e.g., `<a>` inside `<a>`, `<p>` inside `<p>`).

## 3. Runtime Type Errors
- **Symptoms**: `Cannot read property 'X' of undefined`, `is not a function`, `TypeError`.
- **Focus**:
    - Optional chaining needs.
    - API response schema mismatches.
    - Initial state values in `useState`.

## 4. Build / Dependency Errors
- **Symptoms**: `Module not found`, `Could not resolve`, `SyntaxError: Unexpected token`.
- **Focus**:
    - `node_modules` corruption or missing `npm install`.
    - Case-sensitivity in file paths (Linux vs Mac).
    - Transpilation issues (ESM vs CJS).
