fayl = open("expenses.txt", "a", encoding="utf-8")
fayl.close()
while True:
    print("1 - Yangi xarajat qo'shish")
    print("2 - Umumiy xarajatni ko'rish")
    print("0 - Chiqish")
    tanlov = input("Tanlang: ")
    if tanlov == "1":
        sana = input("Sana (masalan, 2026-06-12): ")
        summa = input("Summa: ")
        fayl = open("expenses.txt", "a", encoding="utf-8")
        fayl.write(sana)
        fayl.write("|")
        fayl.write(summa)
        fayl.write("\n")
        fayl.close()
        print("Xarajat saqlandi")
    elif tanlov == "2":
        fayl = open("expenses.txt", "r", encoding="utf-8")
        qatorlar = fayl.readlines()
        fayl.close()
        jami = 0
        for qator in qatorlar:
            qism = qator.strip().split("|")
            jami = jami + int(qism[1])
        print("Umumiy xarajat:", jami, "so'm")
    elif tanlov == "0":
        print("Dastur tugadi")
        break
    else:
        print("Noto'g'ri tanlov")