from PIL import Image
img = Image.open('ot.jpg')
w, h = img.size
cropped = img.crop((w//2 - 100, h//2 - 100, w//2 + 100, h//2 + 100))
cropped.save('obr.png')
