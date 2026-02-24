import fruit_shop_module as fsm
from colorama import Fore, Style

def main():
    print(Fore.CYAN + "\n===== Welcome to Fruit Shop =====" + Style.RESET_ALL)
    print(Fore.YELLOW + "1. Manager\n2. Customer" + Style.RESET_ALL)
    choice = input(Fore.LIGHTMAGENTA_EX + "Choice: " + Style.RESET_ALL).strip()

    # ---------------- MANAGER ----------------
    if choice == "1":
        has_acc = input(Fore.YELLOW + "Have manager account? (y/n): " + Style.RESET_ALL).lower().strip()
        if has_acc == "n":
            fsm.create_manager_account()
            print(Fore.CYAN + "Please restart program to login." + Style.RESET_ALL)
            return

        u_in = input(Fore.GREEN + "Username: " + Style.RESET_ALL).strip()
        p_in = input(Fore.GREEN + "Password: " + Style.RESET_ALL).strip()

        authorized = False
        try:
            with open(fsm.MANAGER_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line: continue
                    parts = line.split()
                    if len(parts) != 2: continue
                    file_user, file_pass = parts[0].strip(), parts[1].strip()
                    if file_user.lower() == u_in.lower() and file_pass == p_in:
                        authorized = True
                        break
        except FileNotFoundError:
            print(Fore.RED + "Manager account file not found!" + Style.RESET_ALL)
            return

        if not authorized:
            print(Fore.RED + "Invalid Manager Login!" + Style.RESET_ALL)
            return
        else:
            print(Fore.GREEN + "Login Successful!" + Style.RESET_ALL)

        while True:
            print(Fore.CYAN + "\n--- Manager Menu ---" + Style.RESET_ALL)
            print(Fore.YELLOW + "1. Add / Stock Fruit\n2. View Stock\n3. Update Fruit\n4. View Daily Sales\n5. View Customer History\n6. Exit" + Style.RESET_ALL)
            ch = input(Fore.CYAN + "Enter choice: " + Style.RESET_ALL)

            if ch == "1": fsm.add_stock()
            elif ch == "2":
                fsm.load_fruits()
                print(Fore.CYAN + "\nCurrent Stock:" + Style.RESET_ALL)
                for k, v in fsm.fruits.items():
                    print(Fore.GREEN + k.capitalize() +
                          Fore.WHITE + " | Price: " + Fore.YELLOW + str(v[0]) +
                          Fore.WHITE + " | Qty: " + Fore.YELLOW + str(v[1]) + Style.RESET_ALL)
            elif ch == "3": fsm.update_fruit()
            elif ch == "4": fsm.view_daily_sales()
            elif ch == "5": fsm.view_customer_history(u_in)
            elif ch == "6":
                print(Fore.CYAN + "Exiting Manager Panel." + Style.RESET_ALL)
                break
            else: print(Fore.RED + "Invalid choice!" + Style.RESET_ALL)

    # ---------------- CUSTOMER ----------------
    elif choice == "2":
        has_acc = input(Fore.YELLOW + "Have customer account? (y/n): " + Style.RESET_ALL).lower().strip()
        if has_acc == "n":
            fsm.create_customer_account()

        u_in = input(Fore.LIGHTBLUE_EX + "Username: " + Style.RESET_ALL).strip()
        p_in = input(Fore.LIGHTBLUE_EX + "Password: " + Style.RESET_ALL).strip()

        found = False
        try:
            with open(fsm.CUSTOMER_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line: continue
                    parts = line.split()
                    if len(parts) != 2: continue
                    file_user, file_pass = parts[0].strip(), parts[1].strip()
                    if file_user.lower() == u_in.lower() and file_pass == p_in:
                        found = True
                        break
        except FileNotFoundError:
            pass

        if not found:
            print(Fore.RED + "Login Failed!" + Style.RESET_ALL)
            return
        else:
            print(Fore.GREEN + "\nLogin Successful!" + Style.RESET_ALL)

        total_bill = 0.0
        while True:
            fsm.load_fruits()
            if not fsm.fruits:
                print(Fore.RED + "Shop is empty!" + Style.RESET_ALL)
                break

            print(Fore.CYAN + "\n--- Available Fruits ---" + Style.RESET_ALL)
            for k, v in fsm.fruits.items():
                print(Fore.GREEN + k.capitalize() +
                      Fore.WHITE + " | Price: " + Fore.YELLOW + str(v[0]) +
                      Fore.WHITE + " | Stock: " + Fore.YELLOW + str(v[1]) +
                      Style.RESET_ALL)

            name = input(Fore.YELLOW + "Fruit name (or 'done'): " + Style.RESET_ALL).lower().strip()
            if name == "done": break

            if name in fsm.fruits:
                try:
                    qty = float(input(Fore.YELLOW + "Enter quantity (kg): " + Style.RESET_ALL))
                    if qty <= 0:
                        print(Fore.RED + "Quantity must be > 0!" + Style.RESET_ALL)
                        continue
                    if qty <= fsm.fruits[name][1]:
                        cost = qty * fsm.fruits[name][0]
                        total_bill += cost
                        fsm.fruits[name][1] -= qty
                        fsm.save_fruits()
                        fsm.save_sale(u_in, name, qty, fsm.fruits[name][0], cost)
                        print(Fore.GREEN + f"Added! Cost: {cost}" + Style.RESET_ALL)
                    else:
                        print(Fore.RED + "Not enough stock!" + Style.RESET_ALL)
                except ValueError:
                    print(Fore.RED + "Invalid quantity!" + Style.RESET_ALL)
            else:
                print(Fore.RED + "Fruit not found!" + Style.RESET_ALL)

        print(Fore.CYAN + f"\nTOTAL BILL: {total_bill}" + Style.RESET_ALL)
        fsm.view_customer_history(u_in)

    else:
        print(Fore.RED + "Invalid main choice!" + Style.RESET_ALL)


if __name__ == "__main__":
    main()
