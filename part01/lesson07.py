def sum_values(*args):
    return sum(args)

def profile(**kwargs):
    return kwargs

print(sum_values(3, 5, 7))
print(profile(name = "민수", level= "basic"))
items = [("pen", 1500), ("book", 12000)]
print(sorted(items, key=lambda item: item[1], reverse = True))

def basket_total(*prices):
    return sum(prices)

names = ["notebook", "pen", "book"]
print(basket_total(1000, 2000))
print(sorted(names, key=lambda name: len(name)))