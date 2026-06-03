from PIL import Image
pr = {
    "новый год": "ng.jpg",
    "день рождения": "dr.jpg",
    "8 марта": "8m.jpg",
    "23 февраля": "23f.jpg"
}
v = input("К какому празднику нужна открытка? (новый год, день рождения, 8 марта, 23 февраля) ")
if v in pr:
    file = pr[v]
    img = Image.open(file)
    img.show()
else:
    print("Такого праздника нет в списке")