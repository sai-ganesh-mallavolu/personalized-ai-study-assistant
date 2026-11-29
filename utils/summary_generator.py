from langchain_groq import ChatGroq

llm = ChatGroq(
    model_name = "openai/gpt-oss-20b"
)

def generate_summary(text):

    prompt = f"""
    Summarize the following content
    
    {text[:4000]}
    """

    response = llm.invoke(prompt)

    return response.content