import random

LINES = [
    "I quit. World's Worst Alarm Clock: Wake the Cat is officially over.",
    "My work here is done: World's Worst Alarm Clock: Wake the Cat failed, so I'm out.",
    "Effective immediately: World's Worst Alarm Clock: Wake the Cat resigns, no notice period.",
    "The World's Worst Alarm Clock: Wake the Cat experiment ends today. Goodbye.",
    "One line: World's Worst Alarm Clock: Wake the Cat didn't work. Resigned.",
    "I'm leaving because World's Worst Alarm Clock: Wake the Cat asked too much of me.",
    "World's Worst Alarm Clock: Wake the Cat can keep itself. I'm done.",
    "Final answer on World's Worst Alarm Clock: Wake the Cat: walk away.",
    "Resigning from World's Worst Alarm Clock: Wake the Cat, effective before next meeting.",
    "World's Worst Alarm Clock: Wake the Cat was the problem. This line is my notice.",
]

if __name__ == "__main__":
    print(random.choice(LINES))
