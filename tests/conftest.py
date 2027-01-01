import httpx2
import pytest


@pytest.fixture(autouse=True)
def no_hugging_face(monkeypatch):
    """Tests do not ask Hugging Face what a name is."""
    monkeypatch.setattr("retriever_arena.llm.repo_files", lambda name: None)
    monkeypatch.setattr("retriever_arena.models.repo_files", lambda name: None)

    def no_server(*args, **kwargs):
        raise httpx2.ConnectError("no server here")

    monkeypatch.setattr(httpx2, "get", no_server)
