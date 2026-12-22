fayl = open("grades.txt", "a", encoding="utf-8")
fayl.close()
while True:
    print("1 - Yangi baho qo'shish")
    print("2 - O'rtacha bahoni hisoblash")
    print("0 - Chiqish")
    tanlov = input("Tanlang: ")
    if tanlov == "1":
        ism = input("Talaba ismi: ")
        baho = input("Baho: ")
        fayl = open("grades.txt", "a", encoding="utf-8")
        fayl.write(ism)
        fayl.write("|")
        fayl.write(baho)
        fayl.write("\n")
        fayl.close()
        print("Baho saqlandi")
    elif tanlov == "2":
        fayl = open("grades.txt", "r", encoding="utf-8")
        qatorlar = fayl.readlines()
        fayl.close()
        if len(qatorlar) == 0:
            print("Baholar yo'q")
        else:
            jami = 0
            for qator in qatorlar:
                qism = qator.strip().split("|")
                jami = jami + float(qism[1])
            ortacha = jami / len(qatorlar)
            print("O'rtacha baho:", ortacha)
    elif tanlov == "0":
        print("Dastur tugadi")
        break
    else:
        print("Noto'g'ri tanlov")