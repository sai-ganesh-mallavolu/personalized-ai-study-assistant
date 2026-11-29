import re
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from rank_bm25 import BM25Okapi


def _tokenize(text):
    return re.findall(r"\w+", text.lower())


def create_vector_store(text, embeddings):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=150
    )
    raw_chunks = splitter.split_text(text)

    docs = [
        Document(page_content=chunk, metadata={"chunk_id": i + 1})
        for i, chunk in enumerate(raw_chunks)
    ]

    db = FAISS.from_documents(docs, embeddings)
    db.save_local("faiss_index")
    return db, docs


def hybrid_search(db, docs, query, k=5):
    # 1. Semantic Search (FAISS) - meaning artham chesukuntundi
    vector_results = db.similarity_search(query, k=k)

    # 2. Keyword Search (BM25) - "UNIT I", "CO3", "JDBC" lanti exact terms pattukuntundi
    tokenized_corpus = [_tokenize(d.page_content) for d in docs]
    bm25 = BM25Okapi(tokenized_corpus)
    scores = bm25.get_scores(_tokenize(query))

    top_bm25_indices = sorted(
        range(len(scores)), key=lambda i: scores[i], reverse=True
    )[:k]
    bm25_results = [docs[i] for i in top_bm25_indices if scores[i] > 0]

    # 3. Reciprocal Rank Fusion (RRF) - rendu results ni smart ga merge chestundi
    rrf_scores = {}
    doc_map = {}

    for rank, doc in enumerate(vector_results):
        cid = doc.metadata["chunk_id"]
        doc_map[cid] = doc
        rrf_scores[cid] = rrf_scores.get(cid, 0) + 1 / (60 + rank + 1)

    for rank, doc in enumerate(bm25_results):
        cid = doc.metadata["chunk_id"]
        doc_map[cid] = doc
        rrf_scores[cid] = rrf_scores.get(cid, 0) + 1 / (60 + rank + 1)

    ranked_ids = sorted(rrf_scores, key=rrf_scores.get, reverse=True)[:k]
    return [doc_map[cid] for cid in ranked_ids]