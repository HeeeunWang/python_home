score = int(input("점수: ").strip())

if score < 0 or score > 100:
    message = "잘못된 점수입니다."
elif score >= 90:
    message = "A등급 입니다."
elif score >= 80:
    message = "B등급 입니다."
else:
    message = "C등급 입니다."

print(message)