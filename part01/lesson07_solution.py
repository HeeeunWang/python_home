def basket_total(*prices):
    if not prices:
        return 0
    return sum(prices)

print(basket_total(1000, 2000, 3000))

boxes = {"basket", "ball", "hat", "shoes"}
print(sorted(boxes, key= lambda box: len(box)))

print()
def boxes_total(**boxes):
    total = sum(boxes.values())
    boxes = sorted(boxes.items(), key= lambda box: box[1])
    return total, dict(boxes)

total, boxes = boxes_total(basket= 1000, ball= 3000, hat= 2000, shoes= 4000)
print(total)
print(boxes)

boxes = {"basket": 1000, "ball": 3000, "hat": 2000, "shoes": 4000}
print(boxes.items())
print()
print(sorted(boxes.items(), key= lambda box: box[1]))

boxes = [("basket", 1000), ("ball", 2000), 
         ("hat", 3000), ("shoes", 4000)]
boxes = sorted(boxes, key= lambda box: len(box[0]))
print(boxes)
