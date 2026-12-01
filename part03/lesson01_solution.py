from pathlib import Path
import sys
from helpers import lexical_answer, sample_documents
docs = sample_documents()
for question in ["반품 기한", "배송 준비", "상담 시간", "화성 중력"]:
    result = lexical_answer(docs, question)
    print(question, [s["name"] for s in result["sources"]])
