from PIL import Image, ImageDraw, ImageFont
img = Image.open("ot.jpg")
draw = ImageDraw.Draw(img)
name = input("Твоё имя: ")
text = name + ", поздравляю!"
try:
    font = ImageFont.truetype("Arial.ttf", 50)
except:
    font = ImageFont.load_default()

w = img.width
draw.text((w//2 - 221, 30), text, fill="blue", font=font)
draw.text((w//2 - 220, 30), text, fill="blue", font=font)
img.save("poz.png")
img.show()