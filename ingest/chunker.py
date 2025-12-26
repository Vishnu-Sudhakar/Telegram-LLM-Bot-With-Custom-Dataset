import tiktoken

encoder = tiktoken.get_encoding("cl100k_base")

def chunk_paragraphs(paragraphs, file_name, max_tokens=900, overlap=150):
    chunks = []
    current_chunk = []
    current_tokens = 0
    start_para = 1

    for para in paragraphs:
        para_tokens = len(encoder.encode(para["text"]))

        if current_tokens + para_tokens > max_tokens:
            chunk_text = "\n".join(p["text"] for p in current_chunk)

            chunks.append({
                "text": chunk_text,
                "metadata": {
                    "file": file_name,
                    "para_start": start_para,
                    "para_end": current_chunk[-1]["para"]
                }
            })

            # overlap handling
            overlap_tokens = 0
            overlap_chunk = []

            for p in reversed(current_chunk):
                overlap_tokens += len(encoder.encode(p["text"]))
                overlap_chunk.insert(0, p)
                if overlap_tokens >= overlap:
                    break

            current_chunk = overlap_chunk
            current_tokens = overlap_tokens
            start_para = current_chunk[0]["para"]

        current_chunk.append(para)
        current_tokens += para_tokens

    if current_chunk:
        chunks.append({
            "text": "\n".join(p["text"] for p in current_chunk),
            "metadata": {
                "file": file_name,
                "para_start": start_para,
                "para_end": current_chunk[-1]["para"]
            }
        })

    return chunks
