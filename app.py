from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
import os

load_dotenv()

from utils.pdf_reader import extract_text
from utils.docx_reader import extract_text as extract_docx_text
from utils.vector_store import create_vector_store, hybrid_search
from utils.rag_chat import answer_question
from utils.quiz_generator import generate_quiz
from utils.flashcard_generator import generate_flashcards
from utils.summary_generator import generate_summary
from utils.study_plan import create_study_plan

from langchain_huggingface import HuggingFaceEndpointEmbeddings

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

embeddings = HuggingFaceEndpointEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2",
    huggingfacehub_api_token=os.getenv("HF_TOKEN")
)

@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""
    summary = ""
    quiz = ""
    flashcards = ""
    study_plan = ""
    error = ""

    if request.method == "POST":
        file = request.files.get("pdf")
        question = request.form.get("question", "").strip()

        if not file or file.filename == "":
            error = "Please upload a valid PDF or DOCX file."
        else:
            filename = secure_filename(file.filename)
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            file.save(filepath)

            if filename.lower().endswith(".pdf"):
                text = extract_text(filepath)
            elif filename.lower().endswith(".docx"):
                text = extract_docx_text(filepath)
            else:
                text = ""
                error = "Only .pdf and .docx files are supported."

            if text:
                db, all_docs = create_vector_store(text, embeddings)

                if question:
                    docs = hybrid_search(db, all_docs, question, k=5)
                    answer = answer_question(docs, question)

                summary = generate_summary(text)
                quiz = generate_quiz(text)
                flashcards = generate_flashcards(text)
                study_plan = create_study_plan(text)

    return render_template(
        "index.html",
        answer=answer,
        summary=summary,
        quiz=quiz,
        flashcards=flashcards,
        study_plan=study_plan,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)