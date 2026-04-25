from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from core import schemas, models
from .auth import get_current_user, get_db

router = APIRouter(
    prefix="/trips",
    tags=["Trips"]
)

@router.get("/{trip_id}", response_model=schemas.Trip)
def get_trip_status(
    trip_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Endpoint for either a rider or driver to get the status of a trip.
    """
    trip = db.query(models.Trip).filter(models.Trip.id == trip_id).first()

    if not trip:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Trip not found."
        )

    # Security Check: Ensure the user is part of the trip
    if current_user.id not in [trip.rider_id, trip.driver_id]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to view this trip."
        )

    return trip