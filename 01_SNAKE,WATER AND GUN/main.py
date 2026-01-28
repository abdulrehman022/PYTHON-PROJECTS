'''
snake 1 
water -1 
gun 0

'''
import random
computer = random.choice([-1,0,1])
youvalue = input("Enter your Choice: ")
youdict = {"s": 1, "w": -1, "g":0 }
revrsedict = {1: "Snake", -1: "water", 0: "Gun" }
if(youvalue == "s" or youvalue == "w" or youvalue == "g"):
    you = youdict[youvalue]
    print(f"You choose {revrsedict[you]}\nComputer Choose {revrsedict[computer]} ")
    if(computer == you):
        print("It's Draw")
    else:
        if(computer == 1 and you == 0):
            print("You win!")
        elif(computer == 1 and you == -1):
            print("You loose!")
        elif(computer ==-1 and you == 1):
            print("You Win!")
        elif(computer ==-1 and you == 0):
            print("You loose!")
        elif(computer ==0 and you == 1):
            print("You loose!")
        elif(computer ==0 and you == -1):
            print("You Win!")
else:
    print("Choose only S, W and G")
