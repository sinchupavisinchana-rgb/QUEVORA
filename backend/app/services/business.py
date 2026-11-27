
from sqlalchemy.orm import Session

from app.models.business import Business
from app.schemas.business import BusinessCreate


def create_business(
    db: Session,
    owner_id: int,
    business_data: BusinessCreate
):
    existing_business = db.query(Business).filter(
        Business.owner_id == owner_id
    ).first()

    if existing_business:
        return None

    new_business = Business(
        owner_id=owner_id,
        business_name=business_data.business_name,
        description=business_data.description,
        category=business_data.category,
        email=str(business_data.email),
        phone_number=business_data.phone_number,
        address=business_data.address,
        city=business_data.city
    )

    db.add(new_business)
    db.commit()
    db.refresh(new_business)

    return new_business


def get_business_by_owner(db: Session, owner_id: int):
    return db.query(Business).filter(
        Business.owner_id == owner_id
    ).first()


def get_all_businesses(db: Session):
    return db.query(Business).filter(
        Business.is_active == True
    ).all()
