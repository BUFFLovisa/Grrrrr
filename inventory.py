run = True
bag = []

while run:
    print("visa; innehållet [V]")
    print("avsluta programmet [Q]")
    print("visa innehållet i inventory [s]")
    choice = input("vad vill du göra?")
    if choice.lower() == "v":
        print(bag)
    elif choice.lower() == "s":
        bag.append(input("inventory"))
    elif choice.lower() == "q":
        run = False
    else:
        print("felaktigt kommando, försök igen")