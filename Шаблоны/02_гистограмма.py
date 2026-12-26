import sys
import numpy as np
from PIL import Image, ImageDraw

path = sys.argv[1] if len(sys.argv) > 1 else "photo.jpg"
img = np.array(Image.open(path).convert("RGB")).astype(float)

# 1. оттенки серого: глаз сильнее всего чувствует зелёный
gray = 0.299 * img[:, :, 0] + 0.587 * img[:, :, 1] + 0.114 * img[:, :, 2]
gray = np.round(gray).astype(np.uint8)

# 2. гистограмма: сколько пикселей каждой яркости 0..255
def histogram(g):
    hist = np.zeros(256, dtype=int)
    for value in range(256):
        hist[value] = np.sum(g == value)
    return hist

# 3. эквализация: накопленную сумму растягиваем на 0..255
def equalize(g):
    cdf = np.cumsum(histogram(g))
    cdf_min = cdf[cdf > 0][0]
    if cdf_min == g.size:          # вся картинка одного цвета
        return g.copy()
    table = (cdf - cdf_min) / (g.size - cdf_min) * 255
    table = np.clip(np.round(table), 0, 255).astype(np.uint8)
    return table[g]                # замена каждой яркости по таблице

# рисуем гистограмму столбиками
def draw_hist(hist, name):
    pic = Image.new("L", (512, 200), 255)
    d = ImageDraw.Draw(pic)
    for i in range(256):
        h = int(hist[i] / hist.max() * 190)
        d.rectangle([i * 2, 200 - h, i * 2 + 1, 200], fill=0)
    pic.save(name)

result = equalize(gray)
Image.fromarray(gray).save("gray.png")
Image.fromarray(result).save("equalized.png")
draw_hist(histogram(gray), "hist_before.png")
draw_hist(histogram(result), "hist_after.png")
print("Яркость до:", gray.min(), "-", gray.max(), " после:", result.min(), "-", result.max())
