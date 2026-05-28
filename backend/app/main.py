from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.upload import router as upload_router
from app.api.chat import router as chat_router
from app.api.externalMessage import router as external_message_router
from app.api.auth import router as auth_router
from app.api.db_chat import router as db_chat_router

from app.db.database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(external_message_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router)
app.include_router(chat_router)
app.include_router(auth_router, prefix="/api/auth", tags=["auth"])
app.include_router(db_chat_router, tags=["db_chat"])

@app.get('/')
def read_root():
    return {"Hello": "World"}
