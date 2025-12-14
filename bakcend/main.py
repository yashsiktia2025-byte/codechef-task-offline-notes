from fastapi import FastAPI
from bakcend.database import Base, engine
from bakcend.auth import router as auth_router
from bakcend.notes import router as notes_router


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Offline Notes Backend")

app.include_router(auth_router)
app.include_router(notes_router)

@app.get("/")
def root():
    return {"status": "Backend running"}
