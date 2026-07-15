import os
import json


def search_chunks(query, chunks_dir="chunks"):
    """
    Search through every uploaded document and return
    the chunk with the highest keyword match.
    """

    if not os.path.exists(chunks_dir):
        return "No documents have been indexed."

    json_files = [
        f for f in os.listdir(chunks_dir)
        if f.endswith(".json")
    ]

    if not json_files:
        return "Please upload a factory manual first."

    keywords = [
        word.lower()
        for word in query.split()
        if len(word) > 2
    ]

    best_chunk = ""
    best_score = 0

    for filename in json_files:

        path = os.path.join(chunks_dir, filename)

        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)

        except Exception:
            continue

        chunks = data.get("chunks", [])

        for chunk in chunks:

            score = 0

            chunk_lower = chunk.lower()

            for keyword in keywords:

                if keyword in chunk_lower:
                    score += 1

            if score > best_score:
                best_score = score
                best_chunk = chunk

    if best_score == 0:
        return "No relevant information found in the uploaded factory documents."

    return best_chunk