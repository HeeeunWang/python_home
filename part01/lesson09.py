import json

student = {"name": "민수",
           "score": 80}
student["score"] += 5
print(student.get("name", "미입력"))
print(student.get("city", "미입력"))
print()
text = json.dumps(student, ensure_ascii=False)
print(json.loads(text)["score"])
print()
a = {"book", "pen", "book"}
b = {"pen", "bag"}
print(sorted(a & b))
print(sorted(a - b))
print(sorted(b - a))
print(sorted(a | b))