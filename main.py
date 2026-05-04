from fastapi import FastAPI
from routes import chat, text, resume, image

app = FastAPI()

app.include_router(chat.router, prefix="/chat")
app.include_router(text.router, prefix="/text")
app.include_router(resume.router, prefix="/resume")
app.include_router(image.router, prefix="/image")