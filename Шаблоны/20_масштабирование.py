import sys, time
import numpy as np
from PIL import Image

path = sys.argv[1] if len(sys.argv) > 1 else "photo.jpg"
SCALE = float(sys.argv[2]) if len(sys.argv) > 2 else 3
img = np.array(Image.open(path).convert("RGB")).astype(float)
h, w = img.shape[:2]
new_h, new_w = int(h * SCALE), int(w * SCALE)

# для каждого нового пикселя: где он был на старой картинке
ys = np.clip((np.arange(new_h) + 0.5) / SCALE - 0.5, 0, h - 1)
xs = np.clip((np.arange(new_w) + 0.5) / SCALE - 0.5, 0, w - 1)

def nearest():
    yi = np.floor(ys + 0.5).astype(int)
    xi = np.floor(xs + 0.5).astype(int)
    return img[yi][:, xi]                  # берём один ближайший пиксель

def bilinear():
    y0 = np.floor(ys).astype(int); x0 = np.floor(xs).astype(int)
    y1 = np.minimum(y0 + 1, h - 1); x1 = np.minimum(x0 + 1, w - 1)
    fy = (ys - y0)[:, None, None]          # насколько далеко от верхнего пикселя
    fx = (xs - x0)[None, :, None]          # насколько далеко от левого
    top = img[y0][:, x0] * (1 - fx) + img[y0][:, x1] * fx
    bottom = img[y1][:, x0] * (1 - fx) + img[y1][:, x1] * fx
    return top * (1 - fy) + bottom * fy    # среднее 4 соседей с весами

for name, method in [("nearest", nearest), ("bilinear", bilinear)]:
    start = time.perf_counter()
    result = method()
    ms = (time.perf_counter() - start) * 1000
    Image.fromarray(np.round(result).astype(np.uint8)).save(name + ".png")
    print(name, round(ms, 1), "мс")
