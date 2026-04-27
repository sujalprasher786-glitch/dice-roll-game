from roll import roll_dice
from display import show_result

print("===== Dice Roll Simulator =====")

while True:
    user = input("\nPress Enter to roll dice or type 'exit' to quit: ")

    if user.lower() == "exit":
        print("👋 Thanks for playing!")
        break

    print("🎲 Rolling intzaar karoo...")
    
    dice = roll_dice()   
    show_result(dice)   