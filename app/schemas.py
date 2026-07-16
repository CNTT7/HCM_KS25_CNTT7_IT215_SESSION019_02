from pydantic import BaseModel, Field
from typing import List, Optional

# --- SCHEMAS CHO LICENSE ---
class LicenseResponse(BaseModel):
    id: int
    license_number: str
    issue_by: str
    doctor_id: int

    class Config:
        from_attributes = True


# --- SCHEMAS CHO DOCTOR ---
class DoctorMinResponse(BaseModel):
    id: int
    doctor_code: str
    salary: float

    class Config:
        from_attributes = True

class DoctorUpdate(BaseModel):
    doctor_code: Optional[str] = Field(None, min_length=1)
    salary: Optional[float] = Field(None, gt=0)
    clinic_id: Optional[int] = None


# --- SCHEMAS CHO CLINIC ---
class ClinicCreate(BaseModel):
    clinic_name: str = Field(..., min_length=1)
    specialty: str = Field(..., min_length=1)

class ClinicResponse(BaseModel):
    id: int
    clinic_name: str
    specialty: str

    class Config:
        from_attributes = True

# Response chi tiết lồng ghép danh sách Bác sĩ trực thuộc (Quan hệ 1-N)
class ClinicDetailResponse(ClinicResponse):
    doctors: List[DoctorMinResponse] = []