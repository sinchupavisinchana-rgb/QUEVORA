
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.user import User
from app.models.business import Business
from app.schemas.business import BusinessCreate, BusinessResponse
from app.services.business import (
    create_business,
    get_business_by_owner,
    get_all_businesses
)
from app.api.auth import get_current_user


router = APIRouter(
    prefix="/api/v1/businesses",
    tags=["Business Management"]
)


def get_business_owner(
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "business":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only business accounts can manage businesses"
        )

    return current_user


@router.post(
    "/",
    response_model=BusinessResponse,
    status_code=status.HTTP_201_CREATED
)
def register_business(
    data: BusinessCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_business_owner)
):
    business = create_business(db, current_user.id, data)

    if business is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="You already have a registered business"
        )

    return business


@router.get("/me", response_model=BusinessResponse)
def my_business(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_business_owner)
):
    business = get_business_by_owner(db, current_user.id)

    if business is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Business profile not found"
        )

    return business


@router.get("/", response_model=list[BusinessResponse])
def list_businesses(
    db: Session = Depends(get_db)
):
    return get_all_businesses(db)
