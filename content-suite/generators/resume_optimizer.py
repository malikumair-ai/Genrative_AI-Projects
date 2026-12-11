from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from utils.llm_setup import get_llm

def optimize_resume(job_title: str, industry: str, raw_bullet: str) -> str:
    llm = get_llm(temperature=0.3) # Low temp for precise, factual output
    parser = StrOutputParser()
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a professional resume writer. Transform basic duties into powerful, achievement-driven bullet points using action verbs, quantifiable metrics [in brackets], and the STAR method."),
        ("human", "Job Title: {job_title}\nIndustry: {industry}\nCurrent Bullets:\n{raw_bullet}\n\nRewrite into 3-5 powerful bullets.")
    ])
    
    chain = prompt | llm | parser
    return chain.invoke({"job_title": job_title, "industry": industry, "raw_bullet": raw_bullet})