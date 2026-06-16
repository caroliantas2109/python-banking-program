# PYTHON BANKING PROGRAM

# SHOW BALANCE

def show_balance(balance):
  """Display the current account balance."""
  print("\n--------------------------------")
  print(f"Your current balance is: ${balance:.2f}")
  print("--------------------------------")

# DEPOSIT

def deposit():
    """Ask the user for a deposit amount and return it."""
    amount = float(input("\nEnter an amount to deposit: $"))

    if amount <= 0:
      print("That is not a valid amount.")
      return 0

    print(f"${amount:.2f} deposited successfully.")
    return amount

# WITHDRAW

def withdraw(balance):
    """Ask the user for a withdrawal amount and return it."""
    amount = float(input("\nEnter an amount to withdraw: $"))

    if amount <= 0:
      print("Amount must be greater than 0.")
      return 0

    elif amount > balance:
      print("Insufficient funds.")
      return 0

    print(f"${amount:.2f} withdrawn successfully.")
    return amount

# MAIN PROGRAM

def main():
  balance = 0
  is_running = True

  while is_running:
    print("\n========== BANKING PROGRAM ==========")
    print("1. Show Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    print("=====================================")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
      show_balance(balance)

    elif choice == "2":
      balance += deposit()

    elif choice == "3":
      balance -= withdraw(balance)

    elif choice == "4":
      is_running = False

    else:
      print("That is not a valid choice. Please choose 1-4.")

  print("\nThank you! I hope you have a nice day!")

# START PROGRAM

if __name__ == "__main__":
    main()