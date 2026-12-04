from helpers import lexical_answer, sample_documents

documents = sample_documents()
result = lexical_answer(documents, "반품 기한")
print('1. '+result["answer"])
print('2. ')
print(','.join([source["name"] for source in result["sources"]]))
unknown = lexical_answer(documents, "화성 중력")
print('3. '+unknown["answer"])