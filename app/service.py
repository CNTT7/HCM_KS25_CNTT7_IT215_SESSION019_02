from sqlalchemy.orm import Session
from app import models, schemas
from fastapi import HTTPException, status

# 1. Nghiệp vụ: Thêm mới phòng khám/chuyên khoa
def create_clinic(db: Session, clinic_in: schemas.ClinicCreate):
    db_clinic = models.Clinic(**clinic_in.model_dump())
    try:
        db.add(db_clinic)
        db.commit()
        db.refresh(db_clinic)
        return db_clinic
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi tạo phòng khám: {str(e)}"
        )

# 2. Nghiệp vụ: Lấy chi tiết phòng khám (Tự động nạp quan hệ 1-N chứa danh sách Doctor)
def get_clinic_by_id(db: Session, clinic_id: int):
    clinic = db.query(models.Clinic).filter(models.Clinic.id == clinic_id).first()
    if not clinic:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy phòng khám với ID {clinic_id}"
        )
    return clinic

# 3. Nghiệp vụ: Cập nhật động thông tin bác sĩ (PATCH)
def update_doctor(db: Session, doctor_id: int, doctor_in: schemas.DoctorUpdate):
    db_doctor = db.query(models.Doctor).filter(models.Doctor.id == doctor_id).first()
    if not db_doctor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy bác sĩ với ID {doctor_id}"
        )
    
    # Trích xuất các thuộc tính thực sự được gửi trong request body
    update_data = doctor_in.model_dump(exclude_unset=True)
    
    for key, value in update_data.items():
        setattr(db_doctor, key, value)
        
    try:
        db.commit()
        db.refresh(db_doctor)
        return db_doctor
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi cập nhật thông tin bác sĩ: {str(e)}"
        )

# 4. Nghiệp vụ: Xóa vật lý Chứng chỉ hành nghề (Hard Delete)
def delete_license(db: Session, license_id: int):
    db_license = db.query(models.License).filter(models.License.id == license_id).first()
    if not db_license:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy chứng chỉ hành nghề với ID {license_id}"
        )
    try:
        db.delete(db_license)
        db.commit()
        return {"message": f"Xóa vật lý thành công chứng chỉ có ID {license_id} khỏi hệ thống."}
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi xóa chứng chỉ hành nghề: {str(e)}"
        )