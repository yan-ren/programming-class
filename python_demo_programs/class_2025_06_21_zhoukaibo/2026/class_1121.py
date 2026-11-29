# enumerate
words = ['hello', 'hi', 'welcome']

for word in words:
    print(word)

for i, word in enumerate(words):
    print(i, word)

names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]

index = 0
while index < len(names):
    print(names[index])
    print(scores[index])
    index += 1

for name, score in zip(names, scores):
    print(f"{name}: {score}")

temps = [18, 21, 35, 19]
# Check if at least one item meets a condition
has_heatwave = any(t > 30 for t in temps)  # True

# Check if every item meets a condition
all_above_freezing = all(t > 0 for t in temps)  # True

'''
exercise 1
You have two lists: products = ["Laptop", "Mouse", "Keyboard"] and prices = [999, 25, 75]. 
Write a loop that prints "Laptop costs $999" for each item without using index numbers.
'''
products = ["Laptop", "Mouse", "Keyboard"]
prices = [999, 25, 75]

for product, price in zip(products, prices):
    print(product, 'costs', price)