"""Run the real embedding model through the Flask test client without a token."""
from io import BytesIO
from app import app

client = app.test_client()
for filename, clause in [("first.txt", "The fee is seven dollars."), ("second.txt", "The fee is ten dollars.")]:
    result = client.post("/api/rag", data={"query": "What is the fee?",
                                          "document": (BytesIO(clause.encode()), filename)})
    assert result.status_code == 200, result.json
    assert result.json["document"] == filename
    assert result.json["sources"] == [{"passage": 1, "text": clause}]
sample = client.post("/api/rag", json={"query": "What is the salary?"})
assert any("$150,000" in row["text"] for row in sample.json["sources"])
print("Upload isolation and return to sample passed")
