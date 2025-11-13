import os
account_data_file = "bank_data.txt"
transaction_history_file = "bank_history.txt"
bank_accounts = {}
def setup_data():
    global bank_accounts
    bank_accounts = {}
    if not os.path.exists(account_data_file):
        return
    file_obj = open(account_data_file, "r")
    file_content = file_obj.readlines()
    for account_line in file_content:
        account_line = account_line.strip()
        if account_line:
            account_parts = account_line.split(",")
            if len(account_parts) == 3:
                bank_accounts[account_parts[0]] = {
                    "passcode": account_parts[1],
                    "money": float(account_parts[2])
                }
    file_obj.close()
def store_accounts():
    file_obj = open(account_data_file, "w")
    for account_name, account_details in bank_accounts.items():
        account_line = f"{account_name},{account_details['passcode']},{account_details['money']:.2f}\n"
        file_obj.write(account_line)
    file_obj.close()
def record_activity(account_name, activity_type, amount=0, target="", status="Completed"):
    file_obj = open(transaction_history_file, "a")
    activity_log = f"{account_name} | {activity_type}"
    if amount > 0:
        activity_log += f" | ${amount:.2f}"
    if target:
        activity_log += f" | To: {target}"
    activity_log += f" | {status}\n"
    file_obj.write(activity_log)
    file_obj.close()
def create_account():
    print("\n" + "=" * 30)
    print("Create New Account")
    print("=" * 30)
    new_username = input("Choose username: ")
    if new_username in bank_accounts:
        print("Username not available!")
        return
    new_password = input("Create password: ")
    bank_accounts[new_username] = {
        "passcode": new_password,
        "money": 0.0
    }
    store_accounts()
    record_activity(new_username, "Account Creation", status="Successful")
    print("Account created successfully!")
def user_signin():
    print("\n" + "=" * 30)
    print("Account Login")
    print("=" * 30)
    login_username = input("Username: ")
    login_password = input("Password: ")
    if login_username in bank_accounts:
        if bank_accounts[login_username]["passcode"] == login_password:
            print("Login approved!")
            record_activity(login_username, "User Login", status="Successful")
            return login_username
        else:
            print("Incorrect password!")
    else:
        print("Account not found!")
    record_activity(login_username, "Login Attempt", status="Failed")
    return None
def add_money(current_account):
    print("\n" + "=" * 30)
    print("Deposit Money")
    print("=" * 30)
    try:
        deposit_amount = float(input("Amount to deposit: $"))
        if deposit_amount <= 0:
            print("Must deposit positive amount!")
            return
        bank_accounts[current_account]["money"] += deposit_amount
        store_accounts()
        record_activity(current_account, "Money Deposit", deposit_amount, status="Successful")
        print("Deposit completed!")
        print(f"Available balance: ${bank_accounts[current_account]['money']:.2f}")
    except:
        print("Please enter valid amount!")
def take_money(current_account):
    print("\n" + "=" * 30)
    print("Withdraw Money")
    print("=" * 30)
    try:
        withdraw_amount = float(input("Amount to withdraw: $"))
        if withdraw_amount <= 0:
            print("Must withdraw positive amount!")
            return
        if withdraw_amount > bank_accounts[current_account]["money"]:
            print("Insufficient funds!")
            record_activity(current_account, "Money Withdrawal", withdraw_amount, status="Failed - Low Balance")
            return
        bank_accounts[current_account]["money"] -= withdraw_amount
        store_accounts()
        record_activity(current_account, "Money Withdrawal", withdraw_amount, status="Successful")
        print("Withdrawal completed!")
        print(f"Available balance: ${bank_accounts[current_account]['money']:.2f}")
    except:
        print("Please enter valid amount!")
def send_money(current_account):
    print("\n" + "=" * 30)
    print("Transfer Money")
    print("=" * 30)
    try:
        recipient_account = input("Recipient username: ")
        if recipient_account not in bank_accounts:
            print("Recipient account not found!")
            return
        transfer_amount = float(input("Transfer amount: $"))
        if transfer_amount <= 0:
            print("Must transfer positive amount!")
            return
        if transfer_amount > bank_accounts[current_account]["money"]:
            print("Insufficient funds!")
            record_activity(current_account, "Money Transfer", transfer_amount, recipient_account,
                            "Failed - Low Balance")
            return
        bank_accounts[current_account]["money"] -= transfer_amount
        bank_accounts[recipient_account]["money"] += transfer_amount
        store_accounts()
        record_activity(current_account, "Money Transfer", transfer_amount, recipient_account, "Successful")
        record_activity(recipient_account, "Money Received", transfer_amount, current_account, "Successful")
        print(f"Transfer successful! Sent ${transfer_amount:.2f} to {recipient_account}")
        print(f"Your balance: ${bank_accounts[current_account]['money']:.2f}")
    except:
        print("Please enter valid amount!")
def view_balance(current_account):
    print("\n" + "=" * 30)
    print("Account Balance")
    print("=" * 30)
    current_balance = bank_accounts[current_account]["money"]
    print(f"Current balance: ${current_balance:.2f}")
    record_activity(current_account, "Balance Check", status="Completed")
def show_welcome_screen():
    print("\n" + "=" * 40)
    print("Personal Banking System")
    print("=" * 40)
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")
    print("=" * 40)
def show_account_menu(account_name):
    print("\n" + "=" * 40)
    print(f"Welcome, {account_name}!")
    print("=" * 40)
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Transfer")
    print("4. Check Balance")
    print("5. Sign Out")
    print("=" * 40)
def run_banking_system():
    setup_data()
    print("Welcome to Personal Banking System!")
    active_user = None
    while True:
        if active_user is None:
            show_welcome_screen()
            user_choice = input("Select option (1-3): ")
            if user_choice == "1":
                create_account()
            elif user_choice == "2":
                active_user = user_signin()
            elif user_choice == "3":
                print("Thank you for banking with us!")
                break
            else:
                print("Please choose 1, 2, or 3!")
        else:
            show_account_menu(active_user)
            user_choice = input("Select operation (1-5): ")
            if user_choice == "1":
                add_money(active_user)
            elif user_choice == "2":
                take_money(active_user)
            elif user_choice == "3":
                send_money(active_user)
            elif user_choice == "4":
                view_balance(active_user)
            elif user_choice == "5":
                record_activity(active_user, "User Logout", status="Completed")
                print("Successfully signed out!")
                active_user = None
            else:
                print("Please choose 1-5!")
if __name__ == "__main__":
    run_banking_system()
    input("\nPress Enter to close...")