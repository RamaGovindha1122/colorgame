import random

colors = ["red", "blue"," green", "yellow"]
word = random.choice(colors)
color = random.choice(colors)

print("Color shown:", word)
answer = input("what is the color? ")

if answer.lower() == color:
    print("correct!")
else:
    print("wrong! The correct color was", color)
