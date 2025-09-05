import random

money = 10000

for i in range(1, 21):
    num = random.randint(1, 10)
    if num < 5:
        print(f"stuff{i}, goal is {num}, lower than 5, can't got money. The next one!")
    else:
        money = money - 1000
        print(f"send 1000 money to the stuff{i}, the rest of the money is {money}.")
        if money == 0:
            print("all the money has been given, please wait for the next month.")
            break