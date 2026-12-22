from database.db import SessionLocal
from auth.password_reset import generate_reset_token


db = SessionLocal()

try:
    token = generate_reset_token(
        db=db,
        email="test@example.com"
    )
       

    if token:
        print("Reset token generated successfully!")
        print("Token:", token)
    else:
        print("No user found with that email.")

finally:
    db.close()
    
