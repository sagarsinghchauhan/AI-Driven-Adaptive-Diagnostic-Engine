from pydantic import BaseModel

class Question(BaseModel):
    topic : str
    text : str 
    options : list[str] 
    correct_answer : str
    difficulty : float
    tags : list[str]

class Answer(BaseModel):
    session_id : str
    question_id : str
    answer : str

class SessionResponse(BaseModel):
    session_id : str
    current_theta : float =0.0  # ability score, starts at 0.0  # ✅
    questions_asked: list[str]
    responses : list[dict]


