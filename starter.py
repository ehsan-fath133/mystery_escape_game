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
    hint_used = False
    score = 0

    while True:
        print()
        print("What do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")
        print("4. Get a hint")

        choice = input("Choose 1, 2, 3, or 4: ")

        if choice == "1":
            if has_key:
                print()
                print("You use the key.")
                print("The door opens!")
                print("Congratulations! You escaped!")

                score += 20

                print()
                print("Your final score:", score)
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
                print("You earned 10 points!")
                has_key = True
                score += 10

        elif choice == "3":
            print()
            print("The window is too high to reach.")

        elif choice == "4":
            if hint_used:
                print()
                print("You already used the hint!")
            else:
                print()
                print("Hint: Look carefully under the table.")
                hint_used = True

        else:
            print()
            print("Invalid choice. Please try again.")


def main():
    show_intro()
    play_room()


main()