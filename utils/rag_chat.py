from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.1
)


def answer_question(docs, question):
    context = "\n\n".join(
        [
            f"[Chunk {doc.metadata.get('chunk_id', i + 1)}]\n{doc.page_content}"
            for i, doc in enumerate(docs)
        ]
    )

    messages = [
        (
            "system",
            "You are a helpful academic study assistant. Answer the user's question ONLY using the provided context. "
            "If the answer is not present in the context, clearly say it is not covered in the uploaded document. "
            "Cite the chunk numbers (e.g., [Chunk 1]) you used."
        ),
        (
            "human",
            f"Context:\n{context}\n\nQuestion:\n{question}"
        )
    ]

    response = llm.invoke(messages)
    return response.content