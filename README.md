# Full Stack Registration & Login Application

A beginner-friendly full-stack authentication application built using **Python, FastAPI, PostgreSQL, HTML, CSS, and JavaScript**.

## Features

- User registration with name, email, and password
- User login with email and password
- Password hashing for secure password storage
- JWT-based authentication
- Protected user profile endpoint
- PostgreSQL database integration
- Input validation and duplicate email checking
- Responsive registration and login interface
- User dashboard with profile information
- Logout functionality

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| PostgreSQL | Database |
| SQLAlchemy | Database ORM |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality |
| JWT | Authentication |
| Argon2 | Password hashing |

## Project Structure

```text
fullstack-registration/
│
├── main.py
├── database.py
├── models.py
├── security.py
├── auth.py
│
├── index.html
├── dashboard.html
├── style.css
├── script.js
│
├── .env
└── .gitignore
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd fullstack-registration
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install fastapi uvicorn sqlalchemy "psycopg[binary]" python-dotenv "pwdlib[argon2]" email-validator PyJWT
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/registration_db
JWT_SECRET_KEY=YOUR_RANDOM_SECRET_KEY
```

Replace the database password and JWT secret with your own values.

### 5. Create the PostgreSQL database

Create a database named:

```text
registration_db
```

The application creates the required users table when the backend starts, using the SQLAlchemy model.

### 6. Start the backend

```bash
python -m uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Start the frontend

Open the project folder in VS Code.

Use the Live Server extension and open `index.html`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home endpoint |
| GET | `/test-db` | Test database connection |
| POST | `/register` | Register a new user |
| POST | `/login` | Authenticate a user |
| GET | `/me` | Get authenticated user profile |

## Authentication

The application uses JSON Web Tokens (JWT).

1. User logs in with email and password.
2. Backend verifies the password.
3. Backend generates an access token.
4. Frontend stores the token.
5. The token is sent to protected endpoints using the Bearer authentication scheme.

## Security Notes

- Passwords are hashed before database storage.
- JWT secret keys are stored in environment variables.
- `.env` is excluded from Git tracking.
- Protected endpoints require valid authentication.
- This project is intended for learning and demonstration. Additional security hardening is required before production deployment.

## Future Improvements

- Password reset functionality
- Email verification
- Refresh token support
- User profile editing
- Production deployment
- Automated testing

## Author

**Santhosh**

GitHub: https://github.com/Santhosh-git57

---

⭐ If you find this project useful, feel free to star the repository!
