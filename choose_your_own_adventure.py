name = input("Type your name: ")

print(f"Welcome {name} to this adventure!")

answer = input(
    "You are on a dirt road, it has come to a dead end and you can go left or right. Which one do you chose? "
).lower()

if answer == "left":
    answer = input(
        "You come to a river and you can walk around it or swim across. Type 'walk' to walk around it or 'swim' to swim across. "
    ).lower()

    if answer == "swim":
        print("You swim across and are eaten by an aligator")
    elif answer == "walk":
        print("You walked for many miles, ran out of water and died.")
    else:
        print("No valid option. You lose.")

elif answer == "right":
    answer = input(
        "You come to a bridge, it looks wobbly. Do you want to cross it or head back? (cross/back) "
    ).lower()

    if answer == "cross":
        answer = input(
            "You cross the bridge and meet a stranger. Do you talk to them? (yes/no) "
        ).lower()

        if answer == "yes":
            print("You talk to the stranger and they give you gold. You win!")
        elif answer == "no":
            print("You ignore the stranger and they are affended. You lose!")
        else:
            print("No valid option. You lose.")

    elif answer == "back":
        print("You go back and lose.")
    else:
        print("No valid option. You lose.")

else:
    print("No valid option. You lose.")

print("Thank you for trying", name)
