"""Split text into fixed-size character chunks, optionally with overlap."""


def fixed_size_chunks(text: str, size: int, overlap: int) -> list[dict]:
    """Return text windows with their IDs and positions in the original text.

    ``size`` is the maximum number of characters in a chunk. ``overlap`` is
    how many characters each chunk shares with the next one. The returned
    ``start`` and ``end`` offsets use Python's usual slice convention, so the
    chunk text is the original text from ``start`` up to (but not including)
    ``end``.
    """
    # Reject invalid settings before calculating the step or starting the loop.
    # A zero or negative step would prevent the loop from moving forward.
    if size <= 0:
        raise ValueError("size must be positive")
    if overlap < 0:
        raise ValueError("overlap must be non-negative")
    if overlap >= size:
        raise ValueError("overlap must be smaller than size")

    # Move forward by the part of a chunk that is not shared with its neighbor.
    # Example: size=4 and overlap=1 means each new chunk starts 3 chars later.
    step = size - overlap

    # Each dictionary will hold one chunk and where it came from in `text`.
    chunks: list[dict] = []

    # The first chunk begins at the first character.
    start = 0

    # Keep making chunks while `start` points to a character in the input.
    while start < len(text):
        # Cap the end at the text length so the final chunk can be shorter
        # than `size` when there are not enough characters left.
        end = min(start + size, len(text))

        # Save this slice plus its zero-based ID and source offsets.
        chunks.append({
            "chunk_id": len(chunks),
            "text": text[start:end],
            "start": start,
            "end": end,
        })

        # We have included the final character. Stop here so we don't create
        # another chunk that would only repeat characters from this one.
        if end == len(text):
            break

        # Advance to the next chunk's start. The overlap is retained because
        # `step` is smaller than `size` whenever overlap is greater than zero.
        start += step

    # For empty input, the loop never runs and this naturally returns [].
    return chunks
