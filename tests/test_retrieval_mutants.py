from pathlib import Path

from rag import load_documents, retrieve


# Kills rag.x_load_documents__mutmut_1.
def test_load_documents_decodes_utf8_with_ascii_default(tmp_path, monkeypatch):
    text = "Café appointments"
    (tmp_path / "policy.txt").write_text(text, encoding="utf-8")
    read_text = Path.read_text

    def read_text_with_ascii_default(path, encoding=None, **kwargs):
        return read_text(path, encoding=encoding or "ascii", **kwargs)

    monkeypatch.setattr(Path, "read_text", read_text_with_ascii_default)

    assert load_documents(tmp_path) == [("policy.txt", text)]


# Kills rag.x_retrieve__mutmut_1.
def test_retrieve_defaults_to_two_hits():
    documents = [
        ("a.txt", "appointment"),
        ("b.txt", "appointment"),
        ("c.txt", "appointment"),
    ]

    hits = retrieve("appointment", documents=documents)

    assert [name for name, _, _ in hits] == ["a.txt", "b.txt"]


# Kills rag.x_retrieve__mutmut_13, rag.x_retrieve__mutmut_14,
# rag.x_retrieve__mutmut_15, and rag.x_retrieve__mutmut_16.
def test_retrieve_returns_no_hits_for_empty_vocabulary():
    assert retrieve("!", documents=[("blank.txt", "...")]) == []


# Kills rag.x_retrieve__mutmut_35.
def test_retrieve_ranks_similarity_before_filename():
    documents = [
        ("a.txt", "appointment laboratory results"),
        ("z.txt", "appointment"),
    ]

    hits = retrieve("appointment", documents=documents)

    assert [name for name, _, _ in hits] == ["z.txt", "a.txt"]
