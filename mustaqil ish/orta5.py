fayl = open("orta.txt", "r", encoding="utf-8")
sozlar = fayl.read().split()
fayl.close()
yangi = open("uzun_sozlar.txt", "w", encoding="utf-8")
for soz in sozlar:
    if len(soz) > 5:
        yangi.write(soz + "\n")
yangi.close()