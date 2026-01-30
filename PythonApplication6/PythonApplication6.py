users = {}

while True:
    print("\n--- PÕHIMENÜÜ ---")
    print("1. Registreerimine")
    print("2. Autoriseerimine")
    print("3. Nime/parooli muutmine")
    print("4. Parooli taastamine")
    print("5. Lõpetamine")

    choice = input("Vali tegevus (1-5): ")

    if choice == "1":
        username = input("Sisesta kasutajanimi: ")
        if username in users:
            print("Kasutajanimi on juba olemas.")
        else:
            password = input("Sisesta parool: ")
            users[username] = password
            print("Registreerimine õnnestus!")

    elif choice == "2":
        username = input("Kasutajanimi: ")
        password = input("Parool: ")
        if users.get(username) == password:
            print("Autoriseerimine õnnestus!")
        else:
            print("Vale kasutajanimi või parool.")

    elif choice == "3":
        username = input("Kasutajanimi: ")
        if username in users:
            new_password = input("Sisesta uus parool: ")
            users[username] = new_password
            print("Parool muudetud.")
        else:
            print("Kasutajat ei leitud.")

    elif choice == "4":
        username = input("Kasutajanimi: ")
        if username in users:
            print(f"Sinu parool on: {users[username]}")
        else:
            print("Kasutajat ei leitud.")

    elif choice == "5":
        print("Programm lõpetatakse.")
        break

    else:
        print("Vale valik, proovi uuesti.")

