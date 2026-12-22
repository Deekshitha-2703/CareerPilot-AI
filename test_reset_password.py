from database.db import SessionLocal
from auth.password_reset import reset_password


db = SessionLocal()

try:
    token = input("Enter the reset token: ")
    new_password = input("Enter the new password: ")

    success, message = reset_password(
        db=db,
        token=token,
        new_password=new_password
    )

    print(message)

finally:
    db.close()