from database.db import SessionLocal
from auth.login import authenticate_user


db = SessionLocal()

try:
    user = authenticate_user(
        db=db,
        email="deekshitha1148@gmail.com",
        password="2703"
    )

    if user:
        print("Login successful!")
        print("User ID:", user.id)
        print("Name:", user.full_name)
    else:
        print("Invalid email or password.")

finally:
    db.close()