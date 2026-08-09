numbers = [42, 17, 83, 5, 61, 29, 74, 8, 55, 93, 31, 66, 14, 47, 78, 3, 59, 22, 86, 40]

while True:
    print("\n=== Number Cruncher ===")
    print("1. Find minimum")
    print("2. Find maximum")
    print("3. Search for a number")
    print("4. Sort the list")
    print("5. Quit")

    user_option = input("Choose an option (1-5): ")

    if user_option == "1":
        
        min_num = numbers[0]
        for num in numbers:
            if num < min_num:
                min_num = num
        print(f"Minimum Value: {min_num}")

    elif user_option == "2":
        
        max_num = numbers[0]
        for num in numbers:
            if num > max_num:
                max_num = num
        print(f"Maximum Value: {max_num}")

    elif user_option == "3":
       
        try:
            search_num = int(input("Enter a number to search for: "))
            found_index = -1
            
            for i in range(len(numbers)):
                if numbers[i] == search_num:
                    found_index = i
                    break  # Stop searching once found
            
            if found_index != -1:
                print(f"Found {search_num} at index {found_index}")
            else:
                print(f"{search_num} is not in the list.")
        except ValueError:
            print("Please enter a valid integer.")

    elif user_option == "4":
        # In-place Bubble Sort
        swapped = True
        while swapped:
            swapped = False
            for i in range(len(numbers) - 1):
                if numbers[i] > numbers[i + 1]:
                    # Swap adjacent elements
                    numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
                    swapped = True

        print("Sorted List:", numbers)

    elif user_option == "5":
        print("Goodbye!")
        break
    else: 
        print("Invalid option. Please choose a number between 1 and 5.")