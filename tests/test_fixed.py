import pytest

from chunkers.fixed import fixed_size_chunks


def test_count():
    assert len(fixed_size_chunks("a" * 1000, 300, 50)) == 4


def test_no_duplicate_tail():
    assert len(fixed_size_chunks("a" * 900, 500, 100)) == 2


def test_small_example():
    chunks = fixed_size_chunks("ABCDEFGHIJ", 4, 1)
    assert [c["text"] for c in chunks] == ["ABCD", "DEFG", "GHIJ"]


def test_offsets_match_text():
    text = "The quick brown fox jumps over the lazy dog. " * 20
    for c in fixed_size_chunks(text, 100, 20):
        assert text[c["start"]:c["end"]] == c["text"]


def test_empty():
    assert fixed_size_chunks("", 100, 10) == []


@pytest.mark.parametrize("size,overlap", [(0, 0), (100, 100), (100, 150), (100, -1)])
def test_invalid(size, overlap):
    with pytest.raises(ValueError):
        fixed_size_chunks("hello", size, overlap)
