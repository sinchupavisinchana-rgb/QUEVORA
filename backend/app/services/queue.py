
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.business import Business
from app.models.queue import Queue
from app.models.queue_entry import QueueEntry


def create_queue(
    db: Session,
    owner_id: int,
    queue_name: str,
    description: str | None,
    average_service_time: int
):
    business = db.query(Business).filter(
        Business.owner_id == owner_id
    ).first()

    if not business:
        return None

    new_queue = Queue(
        business_id=business.id,
        queue_name=queue_name,
        description=description,
        average_service_time=average_service_time
    )

    db.add(new_queue)
    db.commit()
    db.refresh(new_queue)

    return new_queue


def get_business_queues(db: Session, owner_id: int):
    business = db.query(Business).filter(
        Business.owner_id == owner_id
    ).first()

    if not business:
        return []

    return db.query(Queue).filter(
        Queue.business_id == business.id
    ).all()


def get_queue_by_id(db: Session, queue_id: int):
    return db.query(Queue).filter(
        Queue.id == queue_id,
        Queue.is_active == True
    ).first()


def join_queue(db: Session, queue_id: int, user_id: int):
    queue = get_queue_by_id(db, queue_id)

    if not queue:
        return None

    existing = db.query(QueueEntry).filter(
        QueueEntry.queue_id == queue_id,
        QueueEntry.user_id == user_id,
        QueueEntry.status.in_(["waiting", "called"])
    ).first()

    if existing:
        return existing

    last_entry = db.query(QueueEntry).filter(
        QueueEntry.queue_id == queue_id
    ).order_by(QueueEntry.id.desc()).first()

    token_count = db.query(QueueEntry).filter(
        QueueEntry.queue_id == queue_id
    ).count()

    waiting_count = db.query(QueueEntry).filter(
        QueueEntry.queue_id == queue_id,
        QueueEntry.status == "waiting"
    ).count()

    token_number = f"Q{token_count + 1:03d}"

    new_entry = QueueEntry(
        queue_id=queue_id,
        user_id=user_id,
        token_number=token_number,
        position=waiting_count + 1,
        status="waiting"
    )

    db.add(new_entry)
    db.commit()
    db.refresh(new_entry)

    return new_entry


def get_queue_entries(db: Session, queue_id: int):
    return db.query(QueueEntry).filter(
        QueueEntry.queue_id == queue_id
    ).order_by(QueueEntry.position.asc()).all()


def call_next_customer(db: Session, queue_id: int):
    entry = db.query(QueueEntry).filter(
        QueueEntry.queue_id == queue_id,
        QueueEntry.status == "waiting"
    ).order_by(QueueEntry.position.asc()).first()

    if not entry:
        return None

    entry.status = "called"
    entry.called_at = datetime.now(timezone.utc)

    db.commit()
    db.refresh(entry)

    return entry


def complete_customer(db: Session, entry_id: int):
    entry = db.query(QueueEntry).filter(
        QueueEntry.id == entry_id,
        QueueEntry.status == "called"
    ).first()

    if not entry:
        return None

    entry.status = "completed"
    entry.completed_at = datetime.now(timezone.utc)

    db.commit()
    db.refresh(entry)

    return entry


def cancel_customer(db: Session, entry_id: int):
    entry = db.query(QueueEntry).filter(
        QueueEntry.id == entry_id,
        QueueEntry.status.in_(["waiting", "called"])
    ).first()

    if not entry:
        return None

    entry.status = "cancelled"

    db.commit()
    db.refresh(entry)

    return entry
