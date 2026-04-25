from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session 
import redis

from core import schemas, models
from .auth import get_current_user, get_db

router = APIRouter(
    prefix="/driver",
    tags=["Driver"]
)

# Connect to our Redis container
redis_client = redis.Redis(host="redis", port=6379, db=0, decode_responses=True)

@router.post("/location", status_code=status.HTTP_200_OK)
def update_driver_location(
    location: schemas.Location,
    current_user: models.User = Depends(get_current_user)
):
    """
    Endpoint for a driver to update their live location.
    """
    # 1. Check if the authenticated user is a driver
    if current_user.role != models.UserRole.driver:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only drivers can update their location."
        )

    # 2. Use Redis GEOADD to store the location
    # The key is "driver_locations".
    # We store longitude first, then latitude, as required by Redis.
    # The "member" is the driver's ID.
    redis_client.geoadd(
        "driver_locations",
        (location.longitude, location.latitude, str(current_user.id))
    )

    return {"status": "success", "message": "Location updated"}

from .auth import get_db # Add get_db to imports

# ... router definition and existing endpoints ...

@router.post("/trips/{trip_id}/accept", response_model=schemas.Trip, status_code=status.HTTP_200_OK)
def accept_ride(
    trip_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Endpoint for a driver to accept a ride request.
    """
    # 1. Fetch the trip from the DB
    trip = db.query(models.Trip).filter(models.Trip.id == trip_id).first()

    if not trip:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Trip not found."
        )

    # 2. Security Check: Ensure the user is the assigned driver
    if trip.driver_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to accept this trip."
        )

    # 3. Check if the trip is in the correct state
    if trip.status != models.TripStatus.requested:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Trip is not in a 'requested' state."
        )

    # 4. Update the status
    trip.status = models.TripStatus.in_progress
    db.commit()
    db.refresh(trip)

    return trip

# In api/driver.py

@router.post("/trips/{trip_id}/complete", response_model=schemas.Trip, status_code=status.HTTP_200_OK)
def complete_ride(
    trip_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Endpoint for a driver to mark a trip as completed.
    """
    trip = db.query(models.Trip).filter(models.Trip.id == trip_id).first()

    # We must raise exceptions if any checks fail.
    if not trip:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Trip not found."
        )

    if trip.driver_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to complete this trip."
        )

    if trip.status != models.TripStatus.in_progress:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Trip is not currently in progress."
        )

    trip.status = models.TripStatus.completed
    db.commit()
    db.refresh(trip)

    return trip
