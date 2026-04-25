from sqlalchemy import Column, Integer, String, Enum as SQLAlchemyEnum, Float, ForeignKey
from sqlalchemy.orm import relationship
import enum
from .database import Base

# Define an Enum for the user roles
class UserRole(str, enum.Enum):
    rider = "rider"
    driver = "driver"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(SQLAlchemyEnum(UserRole), nullable=False)

# NEW: Enum for the trip status
class TripStatus(str, enum.Enum):
    requested = "requested"
    in_progress = "in_progress"
    completed = "completed"
    cancelled = "cancelled"

# NEW: Trip model
class Trip(Base):
    __tablename__ = "trips"

    id = Column(Integer, primary_key=True, index=True)
    
    rider_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    driver_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    pickup_latitude = Column(Float, nullable=False)
    pickup_longitude = Column(Float, nullable=False)
    
    dropoff_latitude = Column(Float, nullable=False)
    dropoff_longitude = Column(Float, nullable=False)
    
    status = Column(SQLAlchemyEnum(TripStatus), nullable=False, default=TripStatus.requested)
    
    # Relationships to the User model
    rider = relationship("User", foreign_keys=[rider_id])
    driver = relationship("User", foreign_keys=[driver_id])
