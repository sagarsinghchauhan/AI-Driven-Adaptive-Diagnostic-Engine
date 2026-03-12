from fastapi import APIRouter
from app.db import db 
from app.models.schema import Answer
from app.services.irt import update_theta, calculate_probability
from app.services.llm import generate_study_plan
import uuid

router = APIRouter()
# Route 1: Start a new session
@router.post("/session/start")
async def start_session():
    session = {
        "session_id":str(uuid.uuid4()),
        "current_theta":0.0,
        "question_asked" : [],
        "responses": []
    }

    await db['sessions'].insert_one(session)
    return {'session_id':session["session_id"],"current_theta":0.0}
# Route 2: Get next question based on current ability
@router.get("/next-question/{session_id}")
async def next_question(session_id:str):
    session = await db["sessions"].find_one({"session_id":session_id})
    theta = session['current_theta']

    # find a question close to student's ability , not already asked
    question = await db["questions"].find_one({
        "_id":{"$nin":session["question_asked"]},
        "difficulty": {"$gte":theta - 0.3 , "$lte" : theta + 0.3}
    })

    if not question:
        return {"message": "No more question available"}
    
    return{
        "question_id":str(question["_id"]),
        "text": question["text"],
        "options":question["options"],
        "topic":question['topic']
    }

# route 3: submit an answer
@router.post("/submit-answer")
async def submit_answer(answer:Answer):
    session = await db["sessions"].find_one({"session_id":answer.session_id})
    question = await db['questions'].find_one({"_id":answer.question_id})

    is_correct = answer.answer == question['correct_answer']
    new_theta = update_theta(session["current_theta"],question["difficulty"],is_correct)

    # save response and update session
    response_record = {
        "question_id":answer.question_id,
        "answer":answer.answer,
        "correct": is_correct,
        'topic':question['topic']
    }

    await db['sessions'].update_one(
        {"session_id":answer.session_id},
        {
            "$set":{"current_theta": new_theta},
            "$push":{
                "questions_asked":answer.question_id,
                "responses": response_record
            }
        }
    )

    return {"correct": is_correct,"new_theta":new_theta}

# route 4: get final report with study plan
@router.get("/session/report/{session_id}")
async def get_report(session_id : str):
    session = await db['sessions'].find_one({'session_id':session_id})

    # find weal topices ( topices where student got wrong ansers)
    weak_topics = [r["topic"] for r in session["responses"] if not r['correct']]

    study_plan = await generate_study_plan(
        theta = session['current_theta'],
        weak_topics = weak_topics,
        responses = session["responses"]
    )

    return {
        "session_id": session_id,
        "final_theta":session['current_theta'],
        "total_questions":len(session['responses']),
        "study_plan":study_plan
    }
