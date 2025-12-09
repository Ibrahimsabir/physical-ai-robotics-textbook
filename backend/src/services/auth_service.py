import uuid
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from passlib.context import CryptContext
from jose import JWTError, jwt
from ..models.user import User
from ..models.profile import UserProfile
from sqlalchemy.orm import Session
import os
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

logger = logging.getLogger(__name__)

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT configuration
SECRET_KEY = os.getenv("JWT_SECRET", "your-default-secret-key-change-in-production")
ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

class AuthService:
    def __init__(self, db_session: Session):
        self.db = db_session

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verify a plain password against its hash"""
        return pwd_context.verify(plain_password, hashed_password)

    def get_password_hash(self, password: str) -> str:
        """Hash a password"""
        return pwd_context.hash(password)

    def authenticate_user(self, email: str, password: str) -> Optional[User]:
        """Authenticate a user by email and password"""
        try:
            user = self.db.query(User).filter(User.email == email).first()
            if not user or not self.verify_password(password, user.hashed_password):
                return None
            return user
        except Exception as e:
            logger.error(f"Error authenticating user {email}: {e}", exc_info=True)
            return None

    def create_access_token(self, data: dict, expires_delta: Optional[timedelta] = None):
        """Create a JWT access token"""
        to_encode = data.copy()
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=15)
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        return encoded_jwt

    def register_user(self, email: str, password: str, name: str, profile_data: Dict[str, Any]) -> Dict[str, Any]:
        """Register a new user with profile information"""
        try:
            # Check if user already exists
            existing_user = self.db.query(User).filter(User.email == email).first()
            if existing_user:
                raise ValueError("User with this email already exists")

            # Hash the password
            hashed_password = self.get_password_hash(password)

            # Create user
            user_id = str(uuid.uuid4())
            user = User(
                id=user_id,
                email=email,
                name=name,
                hashed_password=hashed_password  # Note: we need to add this field to the User model
            )
            self.db.add(user)

            # Create user profile
            profile_id = str(uuid.uuid4())
            profile = UserProfile(
                id=profile_id,
                user_id=user_id,
                hardware_availability=profile_data.get("hardware_availability", "none"),
                programming_skill_level=profile_data.get("programming_skill_level", "beginner"),
                gpu_ownership=profile_data.get("gpu_ownership", "none"),
                robotics_familiarity=profile_data.get("robotics_familiarity", "none"),
                learning_pace=profile_data.get("learning_pace", "normal")
            )
            self.db.add(profile)

            self.db.commit()

            # Create access token
            access_token = self.create_access_token(data={"sub": user_id, "email": email})
            refresh_token = str(uuid.uuid4())  # In a real implementation, store this in DB

            return {
                "user_id": user_id,
                "email": email,
                "name": name,
                "access_token": access_token,
                "refresh_token": refresh_token
            }
        except Exception as e:
            logger.error(f"Error registering user {email}: {e}", exc_info=True)
            self.db.rollback()
            raise e

    def get_user_by_email(self, email: str) -> Optional[User]:
        """Get a user by email"""
        try:
            return self.db.query(User).filter(User.email == email).first()
        except Exception as e:
            logger.error(f"Error fetching user by email {email}: {e}", exc_info=True)
            return None

    def get_user_profile(self, user_id: str) -> Optional[UserProfile]:
        """Get a user's profile"""
        try:
            return self.db.query(UserProfile).filter(UserProfile.user_id == user_id).first()
        except Exception as e:
            logger.error(f"Error fetching profile for user {user_id}: {e}", exc_info=True)
            return None