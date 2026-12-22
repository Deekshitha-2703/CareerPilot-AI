import secrets
from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session

from database.models import User
from auth.password import hash_password


def generate_reset_token(db: Session, email: str):

    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if not user:
        return None

    token = secrets.token_urlsafe(32)

    user.reset_token = token
    user.reset_token_expiry = datetime.now(timezone.utc) + timedelta(minutes=15)

    db.commit()

    return token
def reset_password(db: Session, token: str, new_password: str):

    user = (
        db.query(User)
        .filter(User.reset_token == token)
        .first()
    )

    if not user:
        return False, "Invalid reset token."

    if (
        user.reset_token_expiry is None
        or user.reset_token_expiry < datetime.now(timezone.utc)
    ):
        return False, "Reset token has expired."

    user.password_hash = hash_password(new_password)

    # Invalidate the token after successful reset
    user.reset_token = None
    user.reset_token_expiry = None

    db.commit()

    return True, "Password reset successfully."
