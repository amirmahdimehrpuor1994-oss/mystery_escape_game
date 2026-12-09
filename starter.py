def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")
    print()


def show_inventory(inventory):
    print("\nYour inventory:")

    if inventory:
        for item in inventory:
            print("-", item)
    else:
        print("Your inventory is empty.")


def show_hints(hints_remaining):
    print("Hints remaining:", hints_remaining)


def show_ending(score, hints_remaining):
    print("\n========== FINAL RESULTS ==========")

    print("Final score:", score)
    print("Hints remaining:", hints_remaining)

    if score >= 1220 and hints_remaining == 3:
        print("\n🏆 SECRET ENDING!")
        print("You escaped without using any hints!")
        print("You are a true mystery solver!")

    elif score >= 1220:
        print("\n⭐ GOOD ENDING!")
        print("You successfully escaped the building!")
        print("You solved almost everything!")

    else:
        print("\n🚪 NORMAL ENDING!")
        print("You managed to escape the building.")
        print("But there are still mysteries left to discover!")


def play_room_1(inventory, score, hints_remaining):
    print("\n========== ROOM 1 ==========")
    print("You are in the first room.")

    door_checked = False
    window_checked = False
    hint_used = False

    while True:
        print("\nWhat do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")
        print("4. Check your inventory")
        print("5. Look inside the drawer")
        print("6. Check the bookshelf")
        print("7. Get a hint")

        choice = input("Choose 1-7: ")

        if choice == "1":
            if "Small Key" in inventory:

                required_items = [
                    "Small Key",
                    "Secret Note",
                    "Flashlight"
                ]

                if all(item in inventory for item in required_items):
                    print("You use the key.")
                    print("The door opens!")
                    print("You entered Room 2!")
                    score += 200
                    return inventory, score, hints_remaining

                else:
                    print("You found the key, but you are missing")
                    print("some important items.")
                    print("Explore the room before leaving!")

            else:
                print("The door is locked.")

                if not door_checked:
                    score += 10
                    door_checked = True

        elif choice == "2":
            if "Small Key" not in inventory:
                print("You found a small key!")
                inventory.append("Small Key")
                score += 100
            else:
                print("There is nothing else under the table.")

        elif choice == "3":
            print("The window is too high to reach.")

            if not window_checked:
                score += 20
                window_checked = True

        elif choice == "4":
            show_inventory(inventory)

        elif choice == "5":
            if "Secret Note" not in inventory:
                print("You found a secret note!")
                inventory.append("Secret Note")
                score += 50
            else:
                print("The drawer is empty.")


        elif choice == "6":
            if "Flashlight" not in inventory:
                print("You found a flashlight!")
                inventory.append("Flashlight")
                score += 50
            else:
                print("There is nothing else on the bookshelf.")

        elif choice == "7":
            if hint_used:
                print("You have already received this room's hint.")

            elif hints_remaining > 0:
                print("\nHINT:")
                print("Search under the table, inside the drawer,")
                print("and on the bookshelf.")

                hints_remaining -= 1
                hint_used = True
                show_hints(hints_remaining)

            else:
                print("You have no hints remaining!")

        else:
            print("Invalid choice!")


def play_room_2(inventory, score, hints_remaining):
    print("\n========== ROOM 2 ==========")
    print("You entered the second room.")
    print("There is a locked security door.")

    code_solved = False
    hint_used = False

    while True:
        print("\nWhat do you want to do?")
        print("1. Examine the computer")
        print("2. Check the security door")
        print("3. Check your inventory")
        print("4. Get a hint")

        choice = input("Choose 1-4: ")

        if choice == "1":

            if "Secret Note" in inventory:
                print("You read the secret note.")
                print("The password is 2468.")

                answer = input("Enter the password: ")

                if answer == "2468":
                    print("Correct password!")

                    if "Access Card" not in inventory:
                        print("You found an Access Card!")
                        inventory.append("Access Card")
                        score += 150

                    code_solved = True

                else:
                    print("Wrong password!")

            else:
                print("You need the Secret Note to discover")
                print("the computer password.")

        elif choice == "2":
            if code_solved and "Access Card" in inventory:
                print("You use the Access Card.")
                print("The security door opens!")
                print("You entered Room 3!")
                score += 200
                return inventory, score, hints_remaining

            else:
                print("The security door is locked.")

        elif choice == "3":
            show_inventory(inventory)

        elif choice == "4":
            if hint_used:
                print("You have already received this room's hint.")

            elif hints_remaining > 0:
                print("\nHINT:")
                print("Look at the Secret Note from Room 1.")
                print("It contains the computer password.")

                hints_remaining -= 1
                hint_used = True
                show_hints(hints_remaining)

            else:
                print("You have no hints remaining!")

        else:
            print("Invalid choice!")


def play_room_3(inventory, score, hints_remaining):
    print("\n========== ROOM 3 ==========")
    print("You entered the final room.")
    print("Find a way to escape the building!")

    final_solved = False
    hint_used = False

    while True:
        print("\nWhat do you want to do?")
        print("1. Examine the control panel")
        print("2. Check the exit")
        print("3. Check your inventory")
        print("4. Get a hint")

        choice = input("Choose 1-4: ")

        if choice == "1":

            if "Flashlight" in inventory:
                print("You use the flashlight.")
                print("You discover a hidden button!")

                if not final_solved:
                    score += 150
                    final_solved = True

            else:
                print("It is too dark to examine the panel.")
                print("You need a flashlight.")

        elif choice == "2":
            if final_solved:
                print("You press the hidden button.")
                print("The exit opens!")

                print("\nCONGRATULATIONS!")
                print("You escaped the building!")

                score += 300

                show_ending(score, hints_remaining)

                return inventory, score, hints_remaining

            else:
                print("The exit is locked.")

        elif choice == "3":
            show_inventory(inventory)

        elif choice == "4":
            if hint_used:
                print("You have already received this room's hint.")

            elif hints_remaining > 0:
                print("\nHINT:")
                print("You need a flashlight to examine")
                print("the control panel.")

                hints_remaining -= 1
                hint_used = True
                show_hints(hints_remaining)

            else:
                print("You have no hints remaining!")

        else:
            print("Invalid choice!")


def main():
    show_intro()

    inventory = []
    score = 0
    hints_remaining = 3

    print("You have", hints_remaining, "hints for the entire game.")

    inventory, score, hints_remaining = play_room_1(
        inventory, score, hints_remaining
    )

    inventory, score, hints_remaining = play_room_2(
        inventory, score, hints_remaining
    )

    inventory, score, hints_remaining = play_room_3(
        inventory, score, hints_remaining
    )


main()

