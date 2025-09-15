from fastapi import APIRouter, Body
from app.services.rag import setup_rag
from app.utils.lang_detect import detect_language

router = APIRouter()
qa_chain = setup_rag()

@router.post("/")
async def process_query(query: str = Body(...), language: str = Body(None)):
    # Auto-detect language if not provided
    detected_lang = detect_language(query) if not language else language
    result = qa_chain({"query": query, "language": detected_lang})
    return {"response": result["result"], "language": detected_lang}