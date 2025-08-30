import random
'''
1 for snake
-1 for water 
0 for gun
'''
developer = random.choice([-1, 0, 1])
youstr = input("Enter your choice: ")
youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}
you = youDict[youstr]

# By now we have 2 numbers (variables), you and developer

print(f"You chose {reverseDict[you]}\ndeveloper chose {reverseDict[developer]}")

if(developer == you):
    print("Its a draw")

else:
    if(developer ==-1 and you == 1): 
        print("You win!")

    elif(developer ==-1 and you == 0):
        print(f"You Lose! devloper wins")

    elif(developer == 1 and you == -1):
        print(f"You lose! developer wins ")

    elif(developer ==1 and you == 0):
        print("You Win!")

    elif(developer ==0 and you == -1):
        print("You Win!")

    elif(developer == 0 and you == 1):
        print(f"You Lose! developer wins ")

    else:
        print("Something went wrong!")