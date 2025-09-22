import random 

def check(comp, user):
    if comp == user:
        return 0
    if (comp == 0 and user == 1) or (comp == 1 and user == 2) or (comp == 2 and user == 0):
        return -1
    return 1

while True:
    try:
        user = int(input("\nEnter 0 for Snake, 1 for Water and 2 for Gun: "))
        if user not in [0, 1, 2]:
            print("❌ Invalid input! Please enter only 0, 1, or 2.")
            continue  # Ask again without playing
    except ValueError:
        print("❌ Invalid input! Please enter a number (0, 1, or 2).")
        continue

    comp = random.randint(0, 2)

    names = ["Snake", "Water", "Gun"]
    print(f"Computer chose: {names[comp]}")
    print(f"You chose: {names[user]}")

    result = check(comp, user)

    if result == 0:
        print("It's a draw!")
    elif result == 1:
        print("🎉 You Win!")
    else:
        print("😔 You Lose!")
