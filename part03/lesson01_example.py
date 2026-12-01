from helpers import lexical_answer, sample_documents

documents = sample_documents()
question = "상담 시간"
result = lexical_answer(documents, question)
print("질문", question)
print("근거 문서:", [source["name"] for source in result["sources"]])
evidence = result["sources"][0]["text"].splitlines()[1]
prompt = f"다음 근거만 사용해 답하세요.\n근거:{evidence}\n질문:{question}"
print()
print(prompt)