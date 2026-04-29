import requests
import os

logo = """
 █████ █████   █████████   ███████████            ███████████                   ████                    █████   █████ ████ 
░░███ ░░███   ███░░░░░███ ░░███░░░░░███          ░█░░░███░░░█                  ░░███                   ░░███   ░░███ ░░███ 
 ░░███ ███   ░███    ░███  ░███    ░███          ░   ░███  ░   ██████   ██████  ░███   █████            ░███    ░███  ░███ 
  ░░█████    ░███████████  ░██████████               ░███     ███░░███ ███░░███ ░███  ███░░             ░███    ░███  ░███ 
   ███░███   ░███░░░░░███  ░███░░░░░░                ░███    ░███ ░███░███ ░███ ░███ ░░█████            ░░███   ███   ░███ 
  ███ ░░███  ░███    ░███  ░███                      ░███    ░███ ░███░███ ░███ ░███  ░░░░███            ░░░█████░    ░███ 
 █████ █████ █████   █████ █████        █████████    █████   ░░██████ ░░██████  █████ ██████  █████████    ░░███      █████
░░░░░ ░░░░░ ░░░░░   ░░░░░ ░░░░░        ░░░░░░░░░    ░░░░░     ░░░░░░   ░░░░░░  ░░░░░ ░░░░░░  ░░░░░░░░░      ░░░      ░░░░░ 
                                                                                                                           
                                                                                                                           
                                                                                                                           
"""

def clear():
    os.system("cls" if os.name == "nt" else "clear")

while True:
    clear()
    print(logo)
    print("[1] IP LookUp")
    print("[2] Webhook Sender")
    print("[3] Show HWID")
    print("[0] Quit")

    x = input("Option: ")

    # ================= IP LOOKUP =================
    if x == "1":
        clear()
        print("IP LookUP\n")

        ip = input("Enter IP: ")

        try:
            r = requests.get(f"http://ip-api.com/json/{ip}")
            data = r.json()

            clear()
            print("RESULTS\n")
            print(f"Country: {data['country']}")
            print(f"City: {data['city']}")
            print(f"Region: {data['regionName']}")
            print(f"TimeZone: {data['timezone']}")

        except:
            print("Error retrieving IP info")

        input("\nPress Enter to return...")

    # ================= WEBHOOK =================
    elif x == "2":
        clear()
        print("Webhook Sender\n")

        url = input("Webhook URL: ")
        message = input("Message: ")
        name = input("Webhook Name: ")

        data = {
            "content": message,
            "username": name
        }

        try:
            r = requests.post(url, json=data)
            print("Webhook sent!")
        except:
            print("Error sending webhook")

        input("\nPress Enter to return...")

    # ================= HWID =================
    elif x == "3":
        clear()
        print("HWID\n")

        import uuid
        print(f"HWID: {uuid.getnode()}")

        input("\nPress Enter to return...")

    elif x == "0":
        break

    else:
        print("Invalid choice")
        input("Press Enter...")