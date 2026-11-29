from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3
)


def create_study_plan(text):
    trimmed_text = text[:12000]

    messages = [
        (
            "system",
            "You are an expert academic coach. Create a practical, structured 5-day study plan "
            "based strictly on the uploaded syllabus or notes. Break each day into specific topics, "
            "hands-on practice tasks, and revision goals using clean bullet points."
        ),
        (
            "human",
            f"Create a 5-day study plan for the following material:\n\n{trimmed_text}"
        )
    ]

    response = llm.invoke(messages)
    return response.content