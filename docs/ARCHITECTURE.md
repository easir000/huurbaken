# Architecture overview


```markdown
# System Architecture Overview: Huurbaken

This document provides a technical overview of the Huurbaken web application. The system is designed as a lightweight, modular, and secure lead-generation platform built with Python and Flask.

## 1. High-Level Architecture

The application follows a traditional **MVC (Model-View-Controller)** pattern, adapted for Flask using **Blueprints** for routing and a dedicated **Services** layer for business logic. 

```text
[Client Browser] 
       │
       │ (HTTP/HTTPS)
       ▼
[WSGI Server: Gunicorn] 
       │
       ▼
[Flask Application Core]
       ├── [Routing Layer] (Blueprints: main, errors)
       ├── [Business Logic Layer] (Services: i18n, validation, leads)
       ├── [Data Access Layer] (Models: SQLAlchemy ORM)
       └── [Presentation Layer] (Jinja2 Templates + Tailwind CSS)
       │
       ▼
[SQLite Database] (instance/leads.db)
```

## 2. Directory Structure & Separation of Concerns

The project is structured to ensure modularity, testability, and clear separation of concerns:

*   **`huurbaken/blueprints/`**: Handles HTTP routing and request/response cycles. Kept thin; delegates logic to services.
*   **`huurbaken/services/`**: Contains pure business logic (e.g., form validation rules, translation resolution, lead processing). This makes the code highly testable without needing HTTP requests.
*   **`huurbaken/models/`**: Defines the database schema using SQLAlchemy ORM.
*   **`templates/`**: Jinja2 HTML files. Uses a base-template inheritance model with modular partials for maintainability.
*   **`static/`**: Frontend assets (CSS, JS, SVGs).
*   **`translations/`**: JSON-based language dictionaries for the i18n engine.

## 3. The Lead Capture Pipeline (Data Flow)

The core business goal of the application is capturing property owner leads. The data flow for a form submission is strictly controlled:

1.  **Client-Side Interception:** The frontend JavaScript intercepts the form `submit` event, preventing a default page reload.
2.  **Payload Construction:** Form data is serialized into a JSON object. The hidden "honeypot" field (`website`) is stripped out.
3.  **Secure Transmission:** A `POST` request is sent to `/api/submit` with the CSRF token in the headers and JSON in the body.
4.  **API Gateway (Flask Route):** 
    *   The route is protected by **Rate Limiting** (max 5 requests/minute per IP).
    *   It is exempt from standard CSRF checks because it relies on a custom token validation and the honeypot.
5.  **Bot Detection:** The system checks for the honeypot field. If a bot filled it, the system silently returns a `201 Created` without saving data.
6.  **Server-Side Validation:** The `validation` service checks all fields (regex for email/phone, length checks, allowed property types). If invalid, it returns a `422 Unprocessable Entity` with specific error messages.
7.  **Persistence:** If valid, the `lead_service` creates a SQLAlchemy `Lead` object, generates a unique reference ID, and commits it to the SQLite database.
8.  **Client Update:** The frontend receives the `201` response and dynamically replaces the form DOM with a success message and the reference ID.

## 4. Security Architecture

Given that this is a public-facing form, security is implemented via a **Defense-in-Depth** strategy:

*   **Rate Limiting:** `Flask-Limiter` prevents brute-force spam and Denial of Service (DoS) on the submission endpoint.
*   **Honeypot Trap:** A hidden CSS field catches automated bots without adding friction (like CAPTCHAs) for real users.
*   **Input Sanitization & Validation:** All inputs are validated server-side. SQLAlchemy ORM automatically parameterizes queries, preventing SQL Injection.
*   **CSRF Protection:** Global CSRF protection is enabled via `Flask-WTF`, with the API endpoint using a custom token exchange.
*   **Environment Isolation:** Secrets (like `SECRET_KEY`) are injected via Environment Variables, never hardcoded.

## 5. Internationalization (i18n) Engine

The bilingual (NL/EN) system is built for performance and user experience:

*   **Resolution Priority:** The system determines the user's language in this order:
    1. Explicit URL parameter (`?lang=en`)
    2. Active User Session
    3. Browser `Accept-Language` header
    4. Default fallback (Dutch)
*   **Caching:** Translation dictionaries are loaded from JSON files and cached in memory using Python's `@lru_cache`. This ensures zero disk I/O overhead during high-traffic page loads.
*   **Fallback Chain:** If a specific translation key is missing in the requested language, it gracefully falls back to the default language, and finally to the raw key string.

## 6. Deployment Architecture

The application is container-ready and configured for modern PaaS (Platform as a Service) deployment:

*   **WSGI Server:** Uses `Gunicorn` in production for handling concurrent requests efficiently, replacing Flask's single-threaded development server.
*   **Process Management:** Defined via a `Procfile` (`web: gunicorn wsgi:app`).
*   **State Management:** While SQLite is used for the MVP (due to low expected volume and zero-config), the architecture uses SQLAlchemy, meaning migrating to PostgreSQL or MySQL for enterprise scale requires only changing the `DATABASE_URL` environment variable.
```

