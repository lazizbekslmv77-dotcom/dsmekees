fayl = open("raqamlar.txt", "r", encoding="utf-8")
qatorlar = fayl.readlines()
fayl.close()
baholar = []
for qator in qatorlar:
    if qator.strip() != "":
        baholar.append(float(qator))
ortacha = sum(baholar) / len(baholar)
print("O'rtacha baho:", ortacha)