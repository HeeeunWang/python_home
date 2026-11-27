print("------------------------")
print("1부터 10까지의 짝수합")
total = 0
for i in range(1, 11):
    if i % 2 == 1:
        continue
    total += i
print(total)

print("------------------------")
print("1부터 10까지의 홀수합")
total = 0
for i in range(1, 11):
    if i % 2 == 0:
        continue
    total += i
print(total)

print("------------------------")
print("1부터 10까지의 짝수만 출력")
i = 1
while i <= 10:
    if i % 2 == 0:
        print(i)
    i += 1

print("------------------------")
print("1부터 10까지의 홀수만 출력")
i = 1
while i <= 10:
    if i % 2 == 1:
        print(i)
    i += 1