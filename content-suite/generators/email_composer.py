from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from utils.llm_setup import get_llm

def generate_email(sender: str, recipent: str, purpose: str, tone: str, key_points: str)->str:
    llm = get_llm(temperature=0.5)
    parser = StrOutputParser()
    prompt = ChatPromptTemplate.from_messages([
        ('system', 'You are a professional communication expert. Write clear, concise emails under 200 words. Match the requested tone perfectly.'),
        ('human', 'Write a {tone} email. \nFrom: {sender}\nTo: {recipent}\nPurpose: {purpose}\nKey Points: {key_points}')
    ])

    chain = prompt | llm | parser
    return chain.invoke({
        "sender": sender, "recipent": recipent, "purpose": purpose, "tone": tone, "key_points": key_points
    })