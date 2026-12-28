#Haetaan enter_forest metodi forest.py tiedostosta
from forest import enter_forest
from shop import open_shop

def print_info():
    print("Enter forest: 1")
    print("Go to shop: 2")
    print("Go to cave: 3")
    print("End the game: 0")

print("Welcome to play very very funny game")
print("this is new branch")

while True:
    print()
    print_info()
    choice = input("Choose: ")

    if(choice == "1"):
        enter_forest()
    elif(choice == "2"):
        object = open_shop()
        print(f"{object=}")
    elif(choice == "0"):
        print("\nGood by!!!")
        break    

        # Tee main.py:sta kylä, johon pääsee palaamaan kaupasta ja metsästä ja kylässä on mahdollisuus
        # tehdä uudestaan valinta seuraavasta toiminnosta
        # Tee lisäominaisuus, että voi mennä luolaan, mutta sinne mennäkseen tarvitsee kaupasta soihdun. 
