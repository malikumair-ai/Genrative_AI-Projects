from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from utils.llm_setup import get_llm

def generate_blog(topic: str, tone: str, length: str, keywords: str) -> str:
    llm = get_llm(temperature=0.7)
    parser = StrOutputParser()
    prompt = ChatPromptTemplate.from_messages([
        ('system', 'You are an expert SEO content writer. Write engaging, well-structured blog posts with catchy headlines, H2/H3 subheadings, and natural keyword integration. Use markdown.'),
        ('human', 'Write a {length} blog post about: {topic}\nTone: {tone}\nTarget Keywords: {keywords}')
    ])

    chain = prompt | llm | parser
    return chain.invoke({'topic': topic, 'tone': tone, 'length': length, 'keywords': keywords})