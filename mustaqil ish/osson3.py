fayl = open("ismlar.txt", "w", encoding="utf-8")
for i in range(3):
    ism = input("Ism kiriting: ")
    fayl.write(ism)
    fayl.write("\n")
fayl.close()
print("ismlar.txt fayliga saqlandi")