secret=7
guess=0
while guess !=secret:
    guess=int(input("guess number:"))
    if guess < secret:
        print("too low")
    elif guess> secret:
      print("too high") 
    else:
      print("correct! you guessed it")
