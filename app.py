from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from classifier import EmailClassifier

app = FastAPI(
    title="Email Classification System",
    description="Classifies incoming emails into Inquiry, Complaint, Feedback, or Spam.",
    version="1.0.0",
)

classifier = EmailClassifier()


class EmailRequest(BaseModel):
    subject: str = ""
    body: str


class EmailResponse(BaseModel):
    category: str
    confidence: float
    method: str


@app.get("/")
def root():
    return {"status": "ok", "categories": classifier.categories}


@app.post("/classify", response_model=EmailResponse)
def classify_email(request: EmailRequest):
    if not request.body.strip():
        raise HTTPException(status_code=400, detail="Email body cannot be empty.")
    return classifier.classify(request.subject, request.body)
