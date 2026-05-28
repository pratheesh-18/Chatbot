from sqlalchemy import Column, Integer, String, ForeignKey, Date
from sqlalchemy.orm import relationship
from app.db.database import Base

class Student(Base):
    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), index=True)
    email = Column(String(100), unique=True, index=True)
    hashed_password = Column(String(255)) # For auth

    progress = relationship("Progress", back_populates="student")
    certificates = relationship("Certificate", back_populates="student")


class Course(Base):
    __tablename__ = "courses"

    course_id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), index=True)
    description = Column(String(255))

    progress = relationship("Progress", back_populates="course")
    certificates = relationship("Certificate", back_populates="course")


class Progress(Base):
    __tablename__ = "progress"

    progress_id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.student_id"))
    course_id = Column(Integer, ForeignKey("courses.course_id"))
    completion_percentage = Column(Integer, default=0)

    student = relationship("Student", back_populates="progress")
    course = relationship("Course", back_populates="progress")


class Certificate(Base):
    __tablename__ = "certificates"

    certificate_id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.student_id"))
    course_id = Column(Integer, ForeignKey("courses.course_id"))
    issue_date = Column(Date)

    student = relationship("Student", back_populates="certificates")
    course = relationship("Course", back_populates="certificates")
