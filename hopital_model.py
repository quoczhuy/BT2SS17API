from sqlalchemy import Column, Integer, String, Date, ForeignKey, Table
from sqlalchemy.orm import declarative_base, relationship

# Khởi tạo Base class của SQLAlchemy
Base = declarative_base()

# -----------------------------------------------------------------------------
# THỰC THỂ TRUNG GIAN (Association Table)
# Định nghĩa bằng đối tượng Table phục vụ quan hệ Nhiều - Nhiều (N-N)
# -----------------------------------------------------------------------------
patient_medication = Table(
    'patient_medication',
    Base.metadata,
    Column('patient_id', Integer, ForeignKey('patients.id'), primary_key=True),
    Column('medication_id', Integer, ForeignKey('medications.id'), primary_key=True)
)

# -----------------------------------------------------------------------------
# THỰC THỂ 1: DOCTOR (BÁC SĨ)
# -----------------------------------------------------------------------------
class Doctor(Base):
    __tablename__ = 'doctors'

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    specialty = Column(String(100))

    # Mối quan hệ 1-N: Một Bác sĩ quản lý Nhiều Bệnh nhân
    patients = relationship("Patient", back_populates="doctor")


# -----------------------------------------------------------------------------
# THỰC THỂ 2: PATIENT (BỆNH NHÂN)
# -----------------------------------------------------------------------------
class Patient(Base):
    __tablename__ = 'patients'

    id = Column(Integer, primary_key=True)
    patient_code = Column(String(50), unique=True, nullable=False)
    
    # Khóa ngoại của quan hệ 1-N (Nằm ở bảng phía "Nhiều")
    doctor_id = Column(Integer, ForeignKey('doctors.id'))

    # Mối quan hệ N-1: Trỏ ngược về bảng Bác sĩ
    doctor = relationship("Doctor", back_populates="patients")

    # Mối quan hệ 1-1: Một Bệnh nhân có Một Sổ bảo hiểm y tế (uselist=False)
    insurance = relationship("Insurance", back_populates="patient", uselist=False)

    # Mối quan hệ N-N: Bệnh nhân sử dụng Nhiều Loại thuốc (qua bảng trung gian)
    medications = relationship("Medication", secondary=patient_medication, back_populates="patients")


# -----------------------------------------------------------------------------
# THỰC THỂ 3: INSURANCE (SỔ BẢO HIỂM Y TẾ)
# -----------------------------------------------------------------------------
class Insurance(Base):
    __tablename__ = 'insurances'

    id = Column(Integer, primary_key=True)
    insurance_number = Column(String(50), nullable=False)
    expiry_date = Column(Date)
    
    # Khóa ngoại quan hệ 1-1: unique=True ở bảng phụ để đảm bảo tính độc bản
    patient_id = Column(Integer, ForeignKey('patients.id'), unique=True, nullable=False)

    # Mối quan hệ 1-1: Trỏ ngược về Bệnh nhân
    patient = relationship("Patient", back_populates="insurance")


# -----------------------------------------------------------------------------
# THỰC THỂ 4: MEDICATION (THUỐC ĐIỀU TRỊ)
# -----------------------------------------------------------------------------
class Medication(Base):
    __tablename__ = 'medications'

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

    # Mối quan hệ N-N: Một loại thuốc được kê cho Nhiều Bệnh nhân
    patients = relationship("Patient", secondary=patient_medication, back_populates="medications")