
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.api.auth import get_current_user
from app.models.user import User
from app.schemas.queue import (
    QueueCreate,
    QueueResponse,
    QueueJoinResponse,
    QueueEntryResponse
)
from app.services.queue import (
    create_queue,
    get_business_queues,
    get_queue_by_id,
    join_queue,
    get_queue_entries,
    call_next_customer,
    complete_customer,
    cancel_customer
)

router = APIRouter(
    prefix="/api/v1/queues",
    tags=["Queue Management"]
)


@router.post("/", response_model=QueueResponse)
def create_new_queue(
    queue_data: QueueCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "business":
        raise HTTPException(
            status_code=403,
            detail="Only business accounts can create queues"
        )

    queue = create_queue(
        db,
        current_user.id,
        queue_data.queue_name,
        queue_data.description,
        queue_data.average_service_time
    )

    if not queue:
        raise HTTPException(
            status_code=404,
            detail="Register your business profile first"
        )

    return queue


@router.get("/my", response_model=list[QueueResponse])
def list_my_queues(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "business":
        raise HTTPException(status_code=403, detail="Business account required")

    return get_business_queues(db, current_user.id)


@router.post("/{queue_id}/join", response_model=QueueJoinResponse)
def join_existing_queue(
    queue_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "customer":
        raise HTTPException(status_code=403, detail="Customer account required")

    entry = join_queue(db, queue_id, current_user.id)

    if not entry:
        raise HTTPException(status_code=404, detail="Queue not found")

    return entry


@router.get("/{queue_id}/entries", response_model=list[QueueEntryResponse])
def list_queue_entries(
    queue_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    queue = get_queue_by_id(db, queue_id)

    if not queue:
        raise HTTPException(status_code=404, detail="Queue not found")

    if current_user.role == "business":
        from app.models.business import Business

        business = db.query(Business).filter(
            Business.owner_id == current_user.id
        ).first()

        if not business or business.id != queue.business_id:
            raise HTTPException(status_code=403, detail="Access denied")

    elif current_user.role == "customer":
        return [
            entry for entry in get_queue_entries(db, queue_id)
            if entry.user_id == current_user.id
        ]

    else:
        raise HTTPException(status_code=403, detail="Access denied")

    return get_queue_entries(db, queue_id)


@router.post("/{queue_id}/call-next", response_model=QueueEntryResponse)
def call_next(
    queue_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    queue = get_queue_by_id(db, queue_id)

    if not queue:
        raise HTTPException(status_code=404, detail="Queue not found")

    from app.models.business import Business

    business = db.query(Business).filter(
        Business.owner_id == current_user.id
    ).first()

    if current_user.role != "business" or not business or business.id != queue.business_id:
        raise HTTPException(status_code=403, detail="Access denied")

    entry = call_next_customer(db, queue_id)

    if not entry:
        raise HTTPException(status_code=404, detail="No waiting customers")

    return entry


@router.post("/entries/{entry_id}/complete", response_model=QueueEntryResponse)
def complete_entry(
    entry_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    from app.models.business import Business
    from app.models.queue_entry import QueueEntry

    entry = db.query(QueueEntry).filter(
        QueueEntry.id == entry_id
    ).first()

    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")

    queue = get_queue_by_id(db, entry.queue_id)
    business = db.query(Business).filter(
        Business.owner_id == current_user.id
    ).first()

    if current_user.role != "business" or not business or not queue or business.id != queue.business_id:
        raise HTTPException(status_code=403, detail="Access denied")

    result = complete_customer(db, entry_id)

    if not result:
        raise HTTPException(status_code=400, detail="Customer is not currently called")

    return result


@router.post("/entries/{entry_id}/cancel", response_model=QueueEntryResponse)
def cancel_entry(
    entry_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    from app.models.business import Business
    from app.models.queue_entry import QueueEntry

    entry = db.query(QueueEntry).filter(
        QueueEntry.id == entry_id
    ).first()

    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")

    queue = get_queue_by_id(db, entry.queue_id)
    business = db.query(Business).filter(
        Business.owner_id == current_user.id
    ).first()

    if current_user.role != "business" or not business or not queue or business.id != queue.business_id:
        raise HTTPException(status_code=403, detail="Access denied")

    result = cancel_customer(db, entry_id)

    if not result:
        raise HTTPException(status_code=400, detail="Cannot cancel this entry")

    return result
