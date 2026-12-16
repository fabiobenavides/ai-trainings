from pathlib import Path

from pypdf import PdfReader
from transformers import pipeline


# Extract text from all pages of the PDF.
reader = PdfReader(Path(__file__).with_name("US_Employee_Policy.pdf"))
document_text = "\n".join(page.extract_text() or "" for page in reader.pages)
print(document_text)

# Load the question-answering pipeline.
qa_pipeline = pipeline(
    task="question-answering",
    model="distilbert-base-cased-distilled-squad",
)

question = "What is the notice period for resignation?"
result = qa_pipeline(question=question, context=document_text)
print(f"Answer: {result['answer']}")
