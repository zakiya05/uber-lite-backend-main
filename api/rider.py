from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import redis
from core import schemas, models
from .auth import get_current_user, get_db


router = APIRouter(
    prefix="/rider",
    tags=["Rider"]
)

# Connect to our Redis container
redis_client = redis.Redis(host="redis", port=6379, db=0, decode_responses=True)

@router.post("/request", response_model=schemas.Trip, status_code=status.HTTP_201_CREATED)
def request_ride(
    ride_request: schemas.RideRequest,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Endpoint for a rider to request a ride.
    Finds the nearest driver and creates a trip record in the database.
    """
    if current_user.role != models.UserRole.rider:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only riders can request a ride."
        )

    # Find the closest driver (same logic as before)
    closest_drivers = redis_client.geosearch(
        "driver_locations",
        longitude=ride_request.pickup_location.longitude,
        latitude=ride_request.pickup_location.latitude,
        radius=5, unit="km", sort="ASC", count=1
    )

    if not closest_drivers:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No drivers found nearby."
        )

    driver_id = int(closest_drivers[0])

    # NEW: Create the Trip in PostgreSQL
    new_trip = models.Trip(
        rider_id=current_user.id,
        driver_id=driver_id,
        pickup_latitude=ride_request.pickup_location.latitude,
        pickup_longitude=ride_request.pickup_location.longitude,
        dropoff_latitude=ride_request.dropoff_location.latitude,
        dropoff_longitude=ride_request.dropoff_location.longitude,
        status=models.TripStatus.requested,
    )

    db.add(new_trip)
    db.commit()
    db.refresh(new_trip)
    
    # The response will now be the created trip object
    return new_trip

@router.post("/trips/{trip_id}/cancel", response_model=schemas.Trip, status_code=status.HTTP_200_OK)
def cancel_ride(
    trip_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Endpoint for a rider to cancel a trip.
    """
    trip = db.query(models.Trip).filter(models.Trip.id == trip_id).first()

    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found.")

    if trip.rider_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to cancel this trip.")

    # Only allow cancellation if the trip is in the "requested" state.
    if trip.status != models.TripStatus.requested:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Trip cannot be cancelled once it is in progress."
        )

    trip.status = models.TripStatus.cancelled
    db.commit()
    db.refresh(trip)

    return trip
