import os
import json
import re


def chunk_text(text):
    """
    Split the document into paragraph-based chunks.
    If paragraphs are very large, split them into groups of sentences.
    """

    text = text.replace("\r", "")

    paragraphs = re.split(r"\n\s*\n", text)

    chunks = []

    for paragraph in paragraphs:

        paragraph = paragraph.strip()

        if not paragraph:
            continue

        # Small paragraph
        if len(paragraph) < 500:
            chunks.append(paragraph)
            continue

        # Large paragraph -> split by sentence
        sentences = re.split(r'(?<=[.!?])\s+', paragraph)

        current = ""

        for sentence in sentences:

            if len(current) + len(sentence) < 450:
                current += " " + sentence

            else:
                chunks.append(current.strip())
                current = sentence

        if current:
            chunks.append(current.strip())

    return chunks


def save_chunks(chunks, filename, chunks_dir="chunks"):

    os.makedirs(chunks_dir, exist_ok=True)

    chunk_filename = filename.replace(".pdf", "_chunks.json")

    path = os.path.join(chunks_dir, chunk_filename)

    data = {
        "filename": filename,
        "chunks": chunks
    }

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print(f"Saved {len(chunks)} chunks")