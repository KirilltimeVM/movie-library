from typing import Optional

from sqlalchemy.orm import Session

from app.core.security import get_password_hash, verify_password
from app.models.user import User


class UserCRUD:
    """CRUD-операции для работы с пользователями."""

    @staticmethod
    def create_user(
        db: Session,
        email: str,
        password: str,
        first_name: str,
        last_name: str,
        favorite_genre_id: Optional[int] = None,
    ) -> User:
        user = User(
            email=email.lower().strip(),
            hashed_password=get_password_hash(password),
            first_name=first_name.strip(),
            last_name=last_name.strip(),
            favorite_genre_id=favorite_genre_id,
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def get_user_by_email(db: Session, email: str) -> Optional[User]:
        return db.query(User).filter(User.email == email.lower().strip()).first()

    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def update_user(db: Session, user_id: int, **fields) -> Optional[User]:
        user = UserCRUD.get_user_by_id(db, user_id)
        if not user:
            return None
        for key, value in fields.items():
            if value is not None and hasattr(user, key):
                setattr(user, key, value)
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def change_password(db: Session, user_id: int, new_hashed_password: str) -> Optional[User]:
        user = UserCRUD.get_user_by_id(db, user_id)
        if not user:
            return None
        user.hashed_password = new_hashed_password
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def authenticate_user(db: Session, email: str, password: str) -> Optional[User]:
        user = UserCRUD.get_user_by_email(db, email)
        if not user or not verify_password(password, user.hashed_password):
            return None
        return user
