import os

os.system("cls")
file = open("salom.txt","w")
n = int(input("nechta ="))
for i in range(n):
    text = input("malumot = ")
    text +='n'
    file +='\n'
    file.write(text)
file.close

try:
    file = open("salom.txt", "r", encoding="utf-8")
    text = file.readlines()
    for x in text:
        print(x.strip())
except FileExistsError as massage:
    print(f"file ochilmadi! \n massage: {massage}")
