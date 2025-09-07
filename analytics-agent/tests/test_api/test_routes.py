from fastapi import FastAPI
from fastapi.testclient import TestClient
import pytest

app = FastAPI()

@app.get("/analytics")
def read_analytics(prompt: str):
    # Simulate processing the prompt and returning a response
    return {"message": f"Processed prompt: {prompt}"}

client = TestClient(app)

def test_read_analytics():
    response = client.get("/analytics?prompt=test")
    assert response.status_code == 200
    assert response.json() == {"message": "Processed prompt: test"}