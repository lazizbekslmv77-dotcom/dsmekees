qidiruv = input("ismn kirirting = ")
fayl = open("ismlar.txt", "r", encoding="utf-8")
matn = fayl.read()
fayl.close()
if qidiruv in matn:
    print("bor")
else:
    print("yoq")