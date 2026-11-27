def area(len, hght):
    area = len * hght
    return area

sqarea = area(5, 6)
print("넓이는? ", sqarea)

eqularea = area(5, 6) == 30
print("정답인가요? ", eqularea)

sqarea = area(7, 3)
print("넓이는? ", sqarea)

assert area(3, 4) == 12
assert area(3, 4) == 10, "계산오류"