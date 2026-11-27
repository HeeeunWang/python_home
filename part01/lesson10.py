values = [2, 4, 3, 0]
totals = [n * 8000 for n in values if n > 0]
report = {str(i+1): t for i, t in enumerate(totals)}

print(totals)
print(report)

try:
    quantity = int("a")
except ValueError:
    print("정수를입력하시오")

