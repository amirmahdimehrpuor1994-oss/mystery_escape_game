def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")
    print()


def play_room():
    has_key = False

    while True:
        print()
        print("What do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")
        print("4. Check your inventory")

        choice = input("Choose 1, 2, 3 or 4 : ")

        if choice == "1":
            if has_key:
                print()
                print("You use the key.")
                print("The door opens!")
                print("You escaped the room!")
                return
            else:
                print()
                print("The door is locked.")

        elif choice == "2":
            if has_key:
                print()
                print("There is nothing else under the table.")
            else:
                print()
                print("You found a small key!")
                has_key = True

        elif choice == "3":
            print()
            print("The window is too high to reach.")

        elif choice == "4":
            print()
            if has_key:
                print("Your inventory:")
                print("- Small Key")
            else:
                print("Your inventory is empty.")

        else:
            print()
            print("Game over!")
            return

    


def main():
    show_intro()
    play_room()


main()

print("you're winner! 😁")