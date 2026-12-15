
from fastapi import (
    FastAPI,
    Depends,
    HTTPException
)
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from pydantic import BaseModel, EmailStr, Field
from database import engine, Base, SessionLocal
from models import User as UserModel
from security import hash_password, verify_password
from auth import create_access_token, verify_access_token


# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# JWT authentication
security = HTTPBearer()

# Frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Registration schema
class User(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8)


# Login schema
class LoginUser(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)

# Database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Verify JWT token
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials

    payload = verify_access_token(token)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    user_id = payload.get("sub")

    if not user_id:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    current_user = db.query(UserModel).filter(
        UserModel.id == int(user_id)
    ).first()

    if not current_user:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return current_user


# Home route
@app.get("/")
def home():
    return {
        "message": "Welcome to My Registration App"
    }


# Database test
@app.get("/test-db")
def test_db():
    try:
        with engine.connect():
            return {
                "message": "Database connected successfully!"
            }
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Database connection failed"
        )


# Registration API
@app.post("/register")
def register(
    user: User,
    db: Session = Depends(get_db)
):
    existing_user = db.query(UserModel).filter(
        UserModel.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    hashed_password = hash_password(user.password)

    new_user = UserModel(
        name=user.name,
        email=user.email,
        password=hashed_password
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return {
            "message": "Registration successful!",
            "user_id": new_user.id,
            "name": new_user.name,
            "email": new_user.email
        }

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )


# Login API with JWT
@app.post("/login")
def login(
    user: LoginUser,
    db: Session = Depends(get_db)
):
    existing_user = db.query(UserModel).filter(
        UserModel.email == user.email
    ).first()

    if not existing_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    password_correct = verify_password(
        user.password,
        existing_user.password
    )

    if not password_correct:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token({
        "sub": str(existing_user.id),
        "email": existing_user.email
    })

    return {
        "message": "Login successful!",
        "access_token": access_token,
        "token_type": "bearer",
        "name": existing_user.name,
        "email": existing_user.email
    }


# Protected user profile API
@app.get("/me")
def get_my_profile(
    current_user: UserModel = Depends(get_current_user)
):
    return {
        "message": "Authenticated successfully!",
        "user_id": current_user.id,
        "name": current_user.name,
        "email": current_user.email
    }
