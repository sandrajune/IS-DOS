# seed.py
from app.core.database import SessionLocal
from app.models.user import User, RoleEnum
from app.core.security import get_password_hash

db = SessionLocal()


admin = User(
    email="admin@example.com",
    name="Admin User",
    password_hash=get_password_hash("admin123"),
    role=RoleEnum.admin
)

db.add(admin)
db.commit()
db.close()

print("Admin user created: admin@example.com / admin123")