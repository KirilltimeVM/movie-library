from app.core.security import get_password_hash
from app.crud.user import UserCRUD


def test_create_and_get_user(db_session):
    user = UserCRUD.create_user(
        db=db_session,
        email="crud@example.com",
        password="secret123",
        first_name="Анна",
        last_name="Петрова",
        favorite_genre_id=1,
    )
    assert user.id is not None
    assert user.hashed_password != "secret123"

    by_email = UserCRUD.get_user_by_email(db_session, "crud@example.com")
    by_id = UserCRUD.get_user_by_id(db_session, user.id)
    assert by_email is not None and by_email.id == user.id
    assert by_id is not None and by_id.email == "crud@example.com"


def test_authenticate_and_update_user(db_session):
    user = UserCRUD.create_user(
        db=db_session,
        email="auth@example.com",
        password="password123",
        first_name="Иван",
        last_name="Иванов",
    )
    assert UserCRUD.authenticate_user(db_session, "auth@example.com", "password123") is not None
    assert UserCRUD.authenticate_user(db_session, "auth@example.com", "wrong") is None

    updated = UserCRUD.update_user(db_session, user.id, first_name="Петр")
    assert updated.first_name == "Петр"

    UserCRUD.change_password(db_session, user.id, get_password_hash("newpass456"))
    assert UserCRUD.authenticate_user(db_session, "auth@example.com", "newpass456") is not None
