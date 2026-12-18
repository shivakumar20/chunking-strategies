"""Fixed-size character chunking with overlap."""


def fixed_size_chunks(text: str, size: int, overlap: int) -> list[dict]:
    """Split text into windows of `size` characters, each sharing `overlap`
    characters with the previous one.

    Returns a list of dicts: {"text", "start", "end"} where
    text == original[start:end].
    """
    if size <= 0:
        raise ValueError("size must be positive")
    if overlap < 0:
        raise ValueError("overlap must be non-negative")
    if overlap >= size:
        raise ValueError("overlap must be smaller than size")

    step = size - overlap
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + size, len(text))
        chunks.append({"text": text[start:end], "start": start, "end": end})
        if end == len(text):  # reached the end: stop, so no duplicate tail chunk
            break
        start += step
    return chunks
