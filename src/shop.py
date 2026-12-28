def open_shop():
    print("Welcome to the shop")
    print("1: Sword: 10 gold")
    print("2: Apple: 5 gold")
    print("3: Lamp:  12 gold")

    choice = input("What do you want to buy?")

    product = None
    if(choice == "1"):
        print("You bought a sword")
        product = "sword"
    elif(choice == "2"):
        print("You bought an apple")
        product = "apple"
    elif(choice == "3"):
        print("You bought a lamp")
        product = "lamp"        
    else:
        print("You didn't by anything")

    return product
        # Tee lisäominaisuus, että miekan osto tallentuu muuttujaan
        ## Tee ominaisuus, että voi ostaa soihdun

print(open_shop())