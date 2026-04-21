import random 
number =  random.randint(1,10)
print("Guess an Number Between 1 and 10")
while True :
    guess = int(input("Enter an Number : "))
    if guess == number:
        print("Correct !")
        break
    elif guess > number :
        print("Too High !")
    else:
        print("Too Low!")
   
