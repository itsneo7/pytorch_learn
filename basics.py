#rock-paper-sceizor

print("you just have 3 choice: rock,paper and sceizor")
print("the computer always win lol ")

def choice(n):
    if n == 1:
        print("sceizor")
    elif n == 2:
        print("rock")
    elif n == 3:
        print("paper")
    else:
        print("enter valid choice")

#1-2-3
while(1):
    user_choice = int(input("enter your choice :"))
    if user_choice == 1:
        print("sceizor")
        choice(2)
    elif user_choice == 2:
        print("rock")
        choice(3)
    elif user_choice == 3:
        print("paper")
        choice(1)
    elif user_choice == 4:
        break
    else:
        print("lund enter the right input")

    print("damn!! i told you i  always win")

