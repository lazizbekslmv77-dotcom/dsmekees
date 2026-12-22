fayl = open("raqamlar.txt", "w", encoding="utf-8")
for son in range(1, 11):
    fayl.write(str(son))
    fayl.write("\n")
fayl.close()
print("raqamlar.txt fayliga saqlandi")