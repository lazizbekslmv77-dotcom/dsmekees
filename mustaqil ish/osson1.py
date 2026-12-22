ism = "Ali"
yosh = 20
shahar = "Toshkent"
fayl = open("meningmalumotim.txt", "w", encoding="utf-8")
fayl.write("Ism = ")
fayl.write(ism)
fayl.write("\n")
fayl.write("Yosh = ")
fayl.write(str(yosh))
fayl.write("\n")
fayl.write("Shahar = ")
fayl.write(shahar)
fayl.close()
print("meningmalumotim.txt fayliga saqlandi")