from fastapi import APIRouter
from bakcend.database import SessionLocal
from bakcend.models import Note

router = APIRouter(prefix="/notes", tags=["Notes"])

@router.post("/sync")
def sync_notes(notes: list[dict]):
    db = SessionLocal()

    for n in notes:
        existing = db.query(Note).filter(Note.id == n["id"]).first()

        if existing:
            if n["updated_at"] > existing.updated_at:
                existing.title = n["title"]
                existing.content = n["content"]
                existing.updated_at = n["updated_at"]
                existing.is_deleted = n["is_deleted"]
        else:
            db.add(Note(**n))

    db.commit()
    return {"status": "sync complete"}
