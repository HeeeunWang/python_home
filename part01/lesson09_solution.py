import json

class01 = {"국어", "영어", "수학"}
class02 = {"국어", "한국사"}

print("class01와 class02 두반에 있는 과목: ", class01 & class02)
print("class01반에만 있는 과목: ", class01 - class02)
print("class02반에만 있는 과목: ", class02 - class01)
print("전체 과목: ", class01|class02)

student = {"name": "김철수",
           "subject": sorted(class01|class02)}

student_json = json.dumps(student, ensure_ascii=False)
print(student_json)
print(type(student_json).__name__)
student_dict = json.loads(student_json)
print(student_dict)
print(type(student_dict).__name__)