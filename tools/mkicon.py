from PIL import Image, ImageDraw
S = 1024
img = Image.new("RGBA", (S, S), (0,0,0,0))
d = ImageDraw.Draw(img)
c = S//2
d.ellipse([0,0,S,S], fill=(255,255,255,255))
d.ellipse([S*0.07,S*0.07,S*0.93,S*0.93], fill=(66,133,244,255))
d.pieslice([S*0.07,S*0.07,S*0.93,S*0.93], 0, 120, fill=(234,67,53,255))
d.pieslice([S*0.07,S*0.07,S*0.93,S*0.93], 120, 240, fill=(251,188,5,255))
d.pieslice([S*0.07,S*0.07,S*0.93,S*0.93], 240, 360, fill=(52,168,83,255))
d.ellipse([S*0.33,S*0.33,S*0.67,S*0.67], fill=(255,255,255,255))
d.ellipse([S*0.37,S*0.37,S*0.63,S*0.63], fill=(66,133,244,255))
img.save("res/chrome.ico", sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
print("icon ok")