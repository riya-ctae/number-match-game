import random
print("Excited to play Game? \nGet Ready")
while True:
    comp_ch = random.randint(1,9)
    user_ch = int(input("Enter a number from 1 to 9: "))
    if(user_ch == comp_ch):
        print(f"Congrats! You won. \nComputer choice is also {comp_ch}")
        print("----------------------------It's Quitting------------------")
        break
    else:
        print(f"Sorry. Computer choice is {comp_ch}. \nTry again")
        continue