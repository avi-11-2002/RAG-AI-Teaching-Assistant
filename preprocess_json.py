import os
import json
import chromadb
from ollama import embed

chroma_client = chromadb.PersistentClient(
    path="./chroma_db"
)
collection = chroma_client.get_or_create_collection(
    name="my_collection",
    metadata={"hnsw:space": "cosine"}
)

def create_embedding(text_list):
    batch_size = 32
    all_embeddings = []
    for i in range(0, len(text_list), batch_size):
        batch = text_list[i : i + batch_size]
        response = embed(
            model="bge-m3",
            input=batch
        )
        all_embeddings.extend(response["embeddings"])
    return all_embeddings

jsons = sorted(
    file for file in os.listdir("newjsons")
    if file.endswith(".json")
)

for json_file in jsons:
    with open(f"newjsons/{json_file}", "r", encoding="utf-8") as f:
        content = json.load(f)

    chunks = content["chunks"]
    if not chunks:
        print(f"No chunks found in {json_file}; skipping.")
        continue

    print(f"Creating Embeddings for {json_file}")
    embeddings = create_embedding([chunk["text"] for chunk in chunks])

    if len(embeddings) != len(chunks):
        raise ValueError(
            f"Embedding count mismatch for {json_file}: "
            f"expected {len(chunks)}, received {len(embeddings)}"
        )

    # Replace previously stored chunks from this source file.
    collection.delete(where={"source": json_file})

    ids = []
    documents = []
    metadatas = []

    for i, chunk in enumerate(chunks):
        ids.append(f"{json_file}_{i}")
        documents.append(chunk["text"])
        metadatas.append({
            "source": json_file,
            "title": chunk["title"],
            "number": chunk["number"],
            "start": chunk["start"],
            "end": chunk["end"]
        })

    # Send records to ChromaDB in batches instead of one request per chunk.
    batch_size = 32
    for i in range(0, len(chunks), batch_size):
        end = i + batch_size
        collection.upsert(
            ids=ids[i:end],
            embeddings=embeddings[i:end],
            documents=documents[i:end],
            metadatas=metadatas[i:end]
        )

print("All embeddings successfully stored in ChromaDB")
print("Total chunks: ", collection.count())
