fayl = open("contacts.txt", "a", encoding="utf-8")
fayl.close()
while True:
    print("1 - Yangi kontakt qo'shish")
    print("2 - Barcha kontaktlarni ko'rish")
    print("0 - Dasturdan chiqish")
    tanlov = input("Tanlang: ")
    if tanlov == "1":
        ism = input("Ism = ")
        telefon = input("Telefon raqami = ")
        fayl = open("contacts.txt", "a", encoding="utf-8")
        fayl.write(ism)
        fayl.write("|")
        fayl.write(telefon)
        fayl.write("\n")
        fayl.close()
        print("Kontakt saqlandi")
    elif tanlov == "2":
        fayl = open("contacts.txt", "r", encoding="utf-8")
        qatorlar = fayl.readlines()
        fayl.close()
        for qator in qatorlar:
            print(qator.strip())

    elif tanlov == "0":
        print("Dastur tugadi")
        break