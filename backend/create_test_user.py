from app.db.database import SessionLocal, engine, Base
from app.db.models import Student
from app.auth.jwt_handler import get_password_hash


Base.metadata.create_all(bind=engine)

def create_test_user():
    db = SessionLocal()
    

    existing_user = db.query(Student).filter(Student.email == "pratheesh@gmail.com").first()
    
    if existing_user:
        print("Test user already exists!")
        print("Email: pratheesh@gmail.com")
        print("Password: 123456")
        return
        

    hashed_pw = get_password_hash("123456")
    test_student = Student(
        name="pratheesh",
        email="pratheesh@gmail.com",
        hashed_password=hashed_pw
    )
    
    db.add(test_student)
    db.commit()
    db.refresh(test_student)
    
    print("Test user created successfully!")
    print("Email: pratheesh@gmail.com")
    print("Password: 123456")
    
    db.close()

if __name__ == "__main__":
    create_test_user()
