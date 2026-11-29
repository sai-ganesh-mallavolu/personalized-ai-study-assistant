from langchain_groq import ChatGroq

llm = ChatGroq(
    model_name = "openai/gpt-oss-20b"
)

def generate_quiz(topic):

    prompt = f"""
    Generate 10 MCQs about:

    {topic}

    Include answers
    """

    response = llm.invoke(prompt)

    return response.content