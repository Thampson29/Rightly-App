from fastapi import APIRouter, Body
import sqlite3

router = APIRouter()

def get_db():
    return sqlite3.connect("quizzes.db")

@router.get("/questions")
async def get_questions():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, question, options, correct_answer FROM quizzes LIMIT 25")
    questions = cursor.fetchall()
    conn.close()
    return [{"id": q[0], "question": q[1], "options": q[2].split('|'), "correct_answer": q[3]} for q in questions]

@router.post("/validate")
async def validate_answer(question_id: int = Body(...), answer: str = Body(...)):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT correct_answer FROM quizzes WHERE id=?", (question_id,))
    correct = cursor.fetchone()[0]
    conn.close()
    return {"correct": answer == correct, "explanation": "Per CrPC Section 57, an arrested person must be produced before a magistrate within 24 hours."}