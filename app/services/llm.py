import os 
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_anthropic import ChatAnthropic 
from langchain_openai import ChatOpenAI

load_dotenv()

llm_provider = os.getenv("LLM_PROVIDER","anthropic")

def get_llm():
    if llm_provider == "anthropic":
        return ChatAnthropic(model = 'claude-sonnet-4-20250514')
    elif llm_provider =='openai':
        return ChatOpenAI(model = 'gpt-4o')
    else:
        raise ValueError(f"Unknown llm provider : {llm_provider}")
    

async def generate_study_plan(theta, weak_topics, responses):
    llm = get_llm()
    prompt = ChatPromptTemplate.from_template(
        """
        you are an adaptive learning assistant.
        student's ability score (theta): {theta},
        weak topics :{weak_topics},
        Response history : {responses}

        Generate a 3-step personalized study plan:
        step 1 : Foucs area (weakest topic)
        step 2 : Recommended resources
        step 3 : Pratice strategy
"""
    )
    chain = prompt|llm
    result = await chain.ainvoke({
        'theta': theta,
        'weak_topics':weak_topics,
        'responses': responses
    })
    return result.content