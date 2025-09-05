money = 0

def search():
    """
        tell the user with their money.
    Returns:
        How much they have.
    """
    print("---------- search ----------")
    print("Hello, lyh. You has %d yuan." % money)
    return None

def store(x):
    """_summary_

    Args:
        x (_type_): _description_

        _type_: _description_
    """
    global money
    money += x
    print("---------- store ----------")
    print("hello, lyh. You has stored %d yuan." % x)
    print("Now you are having %d yuan." % money)
    return None

def load(x):
    """_summary_

    Args:
        x (_type_): _description_

    Returns:
        _type_: _description_
    """
    global money
    money -= x
    print("---------- load ----------")
    print("hello, lyh. You has loaded %d yuan." % x)
    print("Now you are having %d yuan." % money)
    return None
    

running = True

while running:
    print("---------- main ----------\n"
          "Hello, lyh. Welcome to the ATM, please choose your option:\n"
          "search the money: [please enter 1]\n"
          "store money: [please enter 2]\n"
          "load money: [please enter 3]\n"
          "exit: [please enter 4]")
    option = int(input("please enter your option: "))
    if option == 1:
        search()
    elif option == 2:
        x = int(input("How much do you want to store ?"))
        store(x)
    elif option == 3:
        x = int(input("How much do you want to load ?"))
        load(x)
    elif option == 4:
        running = False
    else :
        print("It is illegal!")
        continue
