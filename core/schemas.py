from pydantic import BaseModel, EmailStr
from .models import UserRole

# Schema for the request body when creating a user
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: UserRole

# Schema for the response body when returning user data
# This prevents the hashed_password from being sent to the client
class User(BaseModel):
    id: int
    email: EmailStr
    role: UserRole

    class Config:
        from_attributes = True # Formerly orm_mode = True

# ... existing UserCreate and User schemas ...
from pydantic import BaseModel

class Token(BaseModel):
    access_token: str
    token_type: str

# Schema for location data
class Location(BaseModel):
    latitude: float
    longitude: float

class RideRequest(BaseModel):
    pickup_location: Location

class RideResponse(BaseModel):
    message: str
    driver_id: int
    driver_email: EmailStr
    distance_km: float

from .models import TripStatus # New import

# MODIFY the RideRequest schema to include a dropoff location
class RideRequest(BaseModel):
    pickup_location: Location
    dropoff_location: Location

# We can now REMOVE the old RideResponse schema as the Trip schema will replace it.

# NEW: Schema for Trip data in API responses
class Trip(BaseModel):
    id: int
    rider_id: int
    driver_id: int
    status: TripStatus
    
    class Config:
        from_attributes = True