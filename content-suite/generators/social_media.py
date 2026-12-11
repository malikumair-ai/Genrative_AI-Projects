from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from utils.llm_setup import get_llm

def generate_social_caption(platform: str, description: str, vibe: str) -> str:
    llm = get_llm(temperature=0.9)
    parser = StrOutputParser()
    rules = {
        "Instagram": "Use emojis, line breaks, and 15-20 hashtags.",
        "Linkdin": "Professional, storytelling, 3-5 hashtags, end with a question.",
        "Twitter/X": "Max 280 chars, punchy, 2-3 hashtags.",
        "TikTok": "Trendy, short, relateable, 5-8 trending hashtags."
    }

    prompt = ChatPromptTemplate.from_messages([
        ("system", f"You are a viral social media expert. \nPlatform: {platform}\nRule: {rules.get(platform, 'Be engaging')}"),
        ('human', "Create 3 captionoptions for: \nDescription: {description}\nVibe: {vibe}")
    ])

    chain = prompt | llm | parser
    return chain.invoke({"description": description, "vibe": vibe})