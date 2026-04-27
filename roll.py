import time

def roll_dice():
    # Generate dice number using time (no random)
    dice = int(time.time() * 1000) % 6 + 1
    return dice