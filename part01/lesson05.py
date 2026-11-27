total = 0
for quantity in [1, 0, 3]:
    if quantity == 0:
        continue
    total += quantity
print(total)

attempts = 0
while attempts < 3:
    attempts += 1
    if attempts == 2:
        break
print(attempts)

total = 0
for number in range(1, 11): # range(n, m) n부터 m미만까지 +1씩 증가
    # print(number)
    if number%2 != 0:
        continue
    total += number
print(total)

