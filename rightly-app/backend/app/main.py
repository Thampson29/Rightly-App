from fastapi import FastAPI
   from fastapi.middleware.cors import CORSMiddleware
   from fastapi.staticfiles import StaticFiles
   from dotenv import load_dotenv
   from app.routers import chat, quiz

   load_dotenv()
   app = FastAPI(title="Rightly Backend", version="1.0")

   # Mount static files
   app.mount("/static", StaticFiles(directory="static"), name="static")

   app.add_middleware(
       CORSMiddleware,
       allow_origins=["*"],  # Allow all for simplicity; restrict in production
       allow_credentials=True,
       allow_methods=["*"],
       allow_headers=["*"],
   )

   app.include_router(chat.router, prefix="/api/chat")
   app.include_router(quiz.router, prefix="/api/quiz")

   @app.get("/")
   async def root():
       return {"message": "Rightly Backend API"}