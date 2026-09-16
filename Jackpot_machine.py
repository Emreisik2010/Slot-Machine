import random

mynumber = list(range(0,10))

count=0

while count<10:

    count+=1

    nb1=random.choice(mynumber)
    nb2=random.choice(mynumber)
    nb3=random.choice(mynumber)

    if (nb1==nb2==nb3==1):
        print(f"Big Jackpot {nb1}    {nb2}    {nb3}")
        print(f"{count}")
        break

    if (nb1==nb2 and nb2==nb3):
        print(f"Number: {nb1}, {nb2}, {nb3} jackpot")
        print(f"Try Count\t{count}")
        break

    else:
        print(f"Try Again , your try count is {count} and here is your number of jackpot: {nb1} {nb2} {nb3} - You Lose")