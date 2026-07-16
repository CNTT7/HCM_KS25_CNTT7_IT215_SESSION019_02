from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from app import schemas, service, database

app = FastAPI(
    title="Hệ thống Quản lý Y tế (Healthcare API)",
    version="1.0.0",
    description="Ứng dụng FastAPI & SQLAlchemy quản lý Clinic, Doctor, License"
)

# API 1: POST /clinics (Tạo mới phòng khám)
@app.post(
    "/clinics", 
    response_model=schemas.ClinicResponse, 
    status_code=status.HTTP_201_CREATED,
    summary="Tạo mới một phòng khám/chuyên khoa"
)
def create_clinic_endpoint(clinic_in: schemas.ClinicCreate, db: Session = Depends(database.get_db)):
    return service.create_clinic(db=db, clinic_in=clinic_in)


# API 2: GET /clinics/{clinic_id} (Truy vấn chi tiết lồng ghép quan hệ)
@app.get(
    "/clinics/{clinic_id}", 
    response_model=schemas.ClinicDetailResponse,
    summary="Lấy chi tiết phòng khám kèm danh sách các bác sĩ trực thuộc"
)
def read_clinic_endpoint(clinic_id: int, db: Session = Depends(database.get_db)):
    return service.get_clinic_by_id(db=db, clinic_id=clinic_id)


# API 3: PATCH /doctors/{doctor_id} (Cập nhật động thông tin bác sĩ)
@app.patch(
    "/doctors/{doctor_id}", 
    summary="Cập nhật động (PATCH) thông tin bác sĩ"
)
def update_doctor_endpoint(doctor_id: int, doctor_in: schemas.DoctorUpdate, db: Session = Depends(database.get_db)):
    return service.update_doctor(db=db, doctor_id=doctor_id, doctor_in=doctor_in)


# API 4: DELETE /licenses/{license_id} (Xóa vật lý chứng chỉ hành nghề)
@app.delete(
    "/licenses/{license_id}", 
    summary="Xóa vĩnh viễn (Hard Delete) một chứng chỉ hành nghề"
)
def delete_license_endpoint(license_id: int, db: Session = Depends(database.get_db)):
    return service.delete_license(db=db, license_id=license_id)