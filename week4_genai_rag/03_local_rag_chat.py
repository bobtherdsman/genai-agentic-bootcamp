import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from pathlib import Path

# NOTE: Plug in your preferred LLM client in the `call_llm` function.
def call_llm(prompt: str) -> str:
    """Replace this stub with a real LLM call (Bedrock, local, etc.)."""
    return f"[LLM would answer here based on:\n{prompt[:400]}...]"

def load_corpus(corpus_dir: Path):
    texts = []
    ids = []
    for p in corpus_dir.glob("*.md"):
        ids.append(p.name)
        texts.append(p.read_text(encoding="utf-8"))
    return ids, texts

def build_index(texts, model):
    embeddings = model.encode(texts)
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(np.array(embeddings).astype("float32"))
    return index, embeddings

def retrieve(query, model, index, ids, texts, k=3):
    q_emb = model.encode([query]).astype("float32")
    distances, indices = index.search(q_emb, k)
    results = []
    for idx in indices[0]:
        results.append((ids[idx], texts[idx]))
    return results

def main():
    corpus_dir = Path("week4_genai_rag") / "sample_corpus"
    print(f"Loading corpus from {corpus_dir}...")
    ids, texts = load_corpus(corpus_dir)
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    index, _ = build_index(texts, model)
    print("RAG index ready. Ask questions or type 'quit'.")

    while True:
        q = input("\nQuestion: ")
        if q.lower() in {"quit", "exit"}:
            break
        results = retrieve(q, model, index, ids, texts, k=3)
        context = "\n\n".join([f"Document: {doc_id}\n{snippet}" for doc_id, snippet in results])
        prompt = f"""You are a helpful assistant for manufacturing questions.

Context:
{context}

Question: {q}

Answer using only the context above when possible, and say if you are unsure.
"""
        answer = call_llm(prompt)
        print("\nAnswer:", answer)

if __name__ == "__main__":
    main()