from colorama import Fore, Style
from datetime import datetime

# ---------------- File Names ----------------
FRUIT_FILE = "fruit_stock.txt"
CUSTOMER_FILE = "customer_accounts.txt"
MANAGER_FILE = "manager_accounts.txt"
DAILY_SALES_FILE = "daily_sales.txt"
CUSTOMER_HISTORY_FILE = "customer_history.txt"

# ---------------- Global Data ----------------
fruits = {}


# ---------------- Load / Save Fruits ----------------
def load_fruits():
    global fruits
    fruits.clear()
    try:
        with open(FRUIT_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if ":" in line and "price=" in line:
                    name_part, data_part = line.split(":")
                    name = name_part.strip().lower()
                    parts = data_part.strip().split()
                    price = float(parts[0].split("=")[1])
                    qty = float(parts[1].split("=")[1])
                    fruits[name] = [price, qty]
    except FileNotFoundError:
        with open(FRUIT_FILE, "w", encoding="utf-8"):
            pass
    except Exception:
        print(Fore.RED + "Error reading fruit file!" + Style.RESET_ALL)


def save_fruits():
    with open(FRUIT_FILE, "w", encoding="utf-8") as f:
        for k, v in fruits.items():
            f.write(f"{k} : price={v[0]} quantity={v[1]}\n")


# ---------------- Account Creation ----------------
def create_customer_account():
    user_name = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()

    exists = False
    try:
        with open(CUSTOMER_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line: continue
                parts = line.split()
                if len(parts) != 2: continue
                if parts[0].strip().lower() == user_name.lower():
                    exists = True
                    break
    except FileNotFoundError:
        pass

    if exists:
        print(Fore.YELLOW + "Username already exists!" + Style.RESET_ALL)
    else:
        with open(CUSTOMER_FILE, "a", encoding="utf-8") as f:
            f.write(f"{user_name} {password}\n")
            print(Fore.GREEN + "Customer Account Created!" + Style.RESET_ALL)


def create_manager_account():
    try:
        with open(MANAGER_FILE, "r", encoding="utf-8") as f:
            lines = [l for l in f.readlines() if l.strip()]
            if len(lines) >= 2:
                print(Fore.RED + "Manager limit reached (Max 2)." + Style.RESET_ALL)
                return
    except FileNotFoundError:
        pass

    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()
    with open(MANAGER_FILE, "a", encoding="utf-8") as f:
        f.write(f"{username} {password}\n")
        print(Fore.GREEN + "Manager Account Created!" + Style.RESET_ALL)


# ---------------- Fruit Operations ----------------
def add_stock():
    load_fruits()
    name = input("Enter Fruit Name: ").lower().strip()
    try:
        qty = float(input("Quantity: "))
        price = float(input("Price: "))
        if qty <= 0 or price <= 0:
            print(Fore.RED + "Must be greater than 0" + Style.RESET_ALL)
            return
    except ValueError:
        print(Fore.RED + "Invalid input!" + Style.RESET_ALL)
        return

    if name in fruits:
        fruits[name][1] += qty
        fruits[name][0] = price
    else:
        fruits[name] = [price, qty]

    save_fruits()
    print(Fore.GREEN + f"{name.capitalize()} added/updated!" + Style.RESET_ALL)


def update_fruit():
    load_fruits()
    name = input("Fruit name to update: ").lower().strip()
    if name not in fruits:
        print(Fore.RED + "Fruit Not Found!" + Style.RESET_ALL)
        return
    try:
        fruits[name][0] = float(input("New Price: "))
        fruits[name][1] = float(input("New Quantity: "))
        save_fruits()
        print(Fore.GREEN + "Updated!" + Style.RESET_ALL)
    except ValueError:
        print(Fore.RED + "Invalid input!" + Style.RESET_ALL)


# ---------------- Sales & History ----------------
def save_sale(customer, fruit, qty, price, total):
    date = datetime.now().strftime("%Y-%m-%d")
    with open(DAILY_SALES_FILE, "a", encoding="utf-8") as f:
        f.write(f"{date} | {fruit} | qty={qty} | price={price} | total={total}\n")
    with open(CUSTOMER_HISTORY_FILE, "a", encoding="utf-8") as f:
        f.write(f"{customer} | {date} | {fruit} | qty={qty} | total={total}\n")


def view_daily_sales():
    print(Fore.CYAN + "\n===== DAILY SALES REPORT =====" + Style.RESET_ALL)
    try:
        with open(DAILY_SALES_FILE, "r", encoding="utf-8") as f:
            empty = True
            for line in f:
                print(Fore.GREEN + line.strip() + Style.RESET_ALL)
                empty = False
            if empty:
                print(Fore.YELLOW + "No sales recorded yet." + Style.RESET_ALL)
    except FileNotFoundError:
        print(Fore.RED + "No sales file found!" + Style.RESET_ALL)


def view_customer_history(user_name):
    print(Fore.CYAN + f"\n===== PURCHASE HISTORY ======" + Style.RESET_ALL)
    try:
        with open(CUSTOMER_HISTORY_FILE, "r", encoding="utf-8") as f:
            found = False
            for line in f:
                    print(Fore.GREEN + line.strip() + Style.RESET_ALL)
                    found = True
            if not found:
                print(Fore.YELLOW + "No purchase history found." + Style.RESET_ALL)
    except FileNotFoundError:
        print(Fore.RED + "History file not found!" + Style.RESET_ALL)
