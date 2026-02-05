import random as rd

secret_number = rd.randint(0, 99)
attempt = 0

while attempt < 5:
    try:
        guess = int(input("Enter a guess (0-99): "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue
    if guess < 0 or guess > 99:
        print("Guess must be between 0 and 99.")
        continue

    if guess < secret_number:
        if attempt == 4:
            print("YOU LOSE - THE CORRECT NUMBER WAS:", secret_number)
            break
        else:
            print("Put a greater number")
            print(4 - attempt, "attempts remaining.")

    elif guess > secret_number:
        if attempt == 4:
            print("YOU LOSE - THE CORRECT NUMBER WAS:", secret_number)
            break
        else:
            print("Put a smaller number")
            print(4 - attempt, "attempts remaining.")

    else:
        print("YOU WIN - THE CORRECT NUMBER WAS:", secret_number)
        break 

    attempt += 1
