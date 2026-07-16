from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Kết nối cơ sở dữ liệu MySQL (Thay đổi user, password, host và db_name cho phù hợp)
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:password@localhost:3306/healthcare_db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    pool_pre_ping=True  # Tự động kết nối lại nếu DB bị ngắt giữa chừng
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency cung cấp DB Session cho từng HTTP Request và tự động đóng an toàn
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()