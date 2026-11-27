scores = [70, 85, 90, 60, 95]
print(scores[1:4], scores[::2])

scores.append(88)
scores.sort()
print(scores)
print(scores[0], scores[-1], len(scores))

point = (3, 4)
x, y = point
print(x*y)
print(point[0])

# point[0] = 5 튜플은 수정 못 함