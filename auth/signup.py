from sqlalchemy.orm import Session

from database.models import User
from auth.password import hash_password


def create_user(
    db: Session,
    full_name: str,
    email: str,
    password: str
):
    # Check whether the email already exists
    existing_user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if existing_user:
        return None

    # Hash the password before storing it
    password_hash = hash_password(password)

    # Create the user
    new_user = User(
        full_name=full_name,
        email=email,
        password_hash=password_hash
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user