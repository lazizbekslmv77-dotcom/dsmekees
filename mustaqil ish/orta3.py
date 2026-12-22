fayl = open("ismlar.txt", "r", encoding="utf-8")
qatorlar = fayl.readlines()
fayl.close()
teskari = qatorlar[::-1]
yangi = open("teskari.txt", "w", encoding="utf-8")
for qator in teskari:
    yangi.write(qator)
yangi.close()
print("teskari.txt fayliga saqlandi")