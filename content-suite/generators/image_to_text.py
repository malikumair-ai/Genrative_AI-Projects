import base64
from langchain_core.messages import HumanMessage
from utils.llm_setup import get_llm

def analyze_image(image_path: str, task: str) -> str:
    llm = get_llm(temperature=0.4, model="qwen/qwen3.8-27b")
    
    task_prompts = {
        "1": "Provide a detailed, vivid description of this image.",
        "2": "Extract ALL text visible in this image. Preserve formatting.",
        "3": "Analyze this image deeply. Context, emotions, technical elements?",
        "4": "Create an engaging social media caption with emojis and hashtags."
    }
    
    # Read and encode image
    with open(image_path, "rb") as image_file:
        image_base64 = base64.b64encode(image_file.read()).decode()
    
    message = HumanMessage(content=[
        {"type": "text", "text": task_prompts.get(task, "Describe this image.")},
        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_base64}"}}
    ])
    
    response = llm.invoke([message])
    return response.content