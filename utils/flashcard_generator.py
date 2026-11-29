from langchain_groq import ChatGroq

llm = ChatGroq(
    model_name = "openai/gpt-oss-20b"
)

def generate_flashcards(topic):

    prompt = f"""
    Generate 10 flashcards.
    Topic:
    {topic}
    
    Format:
    Question:
    Answer:
    """

    response = llm.invoke(prompt)

    return response.content