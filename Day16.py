# To Track the daily activities
def track_activities():
    total_calories = 0
    total_expenses = 0
    total_screen_time = 0
    daily_expenses = []
    daily_screen_time = []
    categories = ["Food", "Travel", "Shopping"]
    category_expenses = {
        "Food": 0,
        "Travel": 0,
        "Shopping": 0
    }
    days = int(input("Enter number of days to track: "))
    if days <= 0:
        print("Please enter a valid number of days.")
        return
    # activity details
    for day in range(1, days + 1):
        print("\nDay:", day)
        calories = int(input("Enter calorie intake: "))
        total_calories += calories

        # Category-wise expenses
        day_expense = 0
        for category in categories:
            amount = float(input(f"Enter {category} expense: Rs. "))
            category_expenses[category] += amount
            day_expense += amount

        
        daily_expenses.append(day_expense)
        total_expenses += day_expense

        # Screen Time
        screen_time = float(input("Enter screen time (hours): "))
        daily_screen_time.append(screen_time)
        total_screen_time += screen_time

        if screen_time >= 8:
            print("WARNING: Screen time exceeded 8 hours!")

    # Calculate averages
    avg_calories = total_calories / days
    avg_expenses = total_expenses / days
    avg_screen_time = total_screen_time / days

    # Find highest expense day
    highest_expense = max(daily_expenses)
    expense_day = daily_expenses.index(highest_expense) + 1
    # Find maximum screen time day
    max_screen = max(daily_screen_time)
    screen_day = daily_screen_time.index(max_screen) + 1

    # Display summary
    print("\n----- ACTIVITY SUMMARY -----")
    print("Total Tracking Days:", days)
    print("\nTotal Calories:", total_calories, "kcal")
    print("Average Daily Calories:", round(avg_calories, 2), "kcal")
    print("\nTotal Expenses:", total_expenses)
    print("Average Daily Expenses:", round(avg_expenses, 2))
    print("\nTotal Screen Time:", total_screen_time, "hours")
    print("Average Daily Screen Time:", round(avg_screen_time, 2), "hours")

    print("\n----- EXPENSE BREAKDOWN -----")
    for category in categories:
        print(category, "Rs.", category_expenses[category])

    print("\nHighest Expense Day:", expense_day)
    print("Highest Expense:", highest_expense)
    print("\nMaximum Screen Time Day:", screen_day)
    print("Maximum Screen Time:", max_screen, "hours")

    print("\n----- ACTIVITY ANALYSIS -----")
    if max_screen >= 8:
        print("Warning: Screen time exceeded 8 hours on at least one day.")
    else:
        print("Screen time did not exceed 8 hours on any day.")

# Function call
track_activities()