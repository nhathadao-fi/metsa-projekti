def open_shop():
    print("  Welcome to the shop")
    print("  1: Sword: 10 gold")
    print("  2: Apple: 5 gold")
    print("  3: Tourch: 7 gold")

    choice = input("What do you want to buy?")

    weapon = ""
    if(choice == "1"):
        print("    You bought a sword")
        weapon ="sword"
    elif(choice == "2"):
        print("    You bought an apple")
        weapon ="apple"
    elif(choice == "3"):
        weapon = "torch"
        print("    You bought a torch")
    else:
        print("    You didn't by anything")

        # Tee lisäominaisuus, että miekan osto tallentuu muuttujaan
        ## Tee ominaisuus, että voi ostaa soihdun

    return weapon



