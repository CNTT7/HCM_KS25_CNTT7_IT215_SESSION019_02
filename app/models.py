from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Clinic(Base):
    __tablename__ = "clinics"

    id = Column(Integer, primary_key=True, index=True)
    clinic_name = Column(String(255), nullable=False)
    specialty = Column(String(255), nullable=False)

    # Quan hệ 1-N: Một phòng khám có nhiều bác sĩ công tác
    # cascade="all, delete-orphan" giúp xóa sạch liên kết khi phòng khám bị xóa (tùy chọn nghiệp vụ)
    doctors = relationship("Doctor", back_populates="clinic", cascade="all, delete-orphan")


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    doctor_code = Column(String(100), unique=True, nullable=False, index=True)
    salary = Column(Float, nullable=False)
    clinic_id = Column(Integer, ForeignKey("clinics.id"), nullable=False)

    # Quan hệ N-1 đối ứng về phía Clinic
    clinic = relationship("Clinic", back_populates="doctors")
    
    # Quan hệ 1-1 với License: uselist=False ép SQLAlchemy trả về một thực thể đơn thay vì mảng list
    license = relationship("License", back_populates="doctor", uselist=False, cascade="all, delete-orphan")


class License(Base):
    __tablename__ = "licenses"

    id = Column(Integer, primary_key=True, index=True)
    license_number = Column(String(100), unique=True, nullable=False, index=True)
    issue_by = Column(String(255), nullable=False)
    
    # Khóa ngoại 1-1: Phải chứa ràng buộc unique=True để bảo đảm một bác sĩ chỉ gán tối đa 1 chứng chỉ
    doctor_id = Column(Integer, ForeignKey("doctors.id"), unique=True, nullable=False)

    # Quan hệ đối ứng về phía Doctor
    doctor = relationship("Doctor", back_populates="license")