import sys
import numpy as np
from PIL import Image

path = sys.argv[1] if len(sys.argv) > 1 else "photo.jpg"
img = np.array(Image.open(path).convert("L")).astype(float)

def convolve(image, kernel):
    kernel = np.array(kernel, dtype=float)[::-1, ::-1]   # свёртка = ядро повёрнуто на 180°
    h, w = image.shape
    p = np.pad(image, 1, mode="edge")        # края: повторяем крайние пиксели
    out = np.zeros((h, w))
    # вместо цикла по пикселям - цикл по 9 числам ядра, так намного быстрее
    for i in range(3):
        for j in range(3):
            out += kernel[i, j] * p[i:i + h, j:j + w]
    return out

SOBEL_X = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
SOBEL_Y = [[-1, -2, -1], [0, 0, 0], [1, 2, 1]]

gx = convolve(img, SOBEL_X)               # перепады по горизонтали
gy = convolve(img, SOBEL_Y)               # перепады по вертикали
magnitude = np.sqrt(gx ** 2 + gy ** 2)    # сила границы

edges = magnitude / max(magnitude.max(), 1) * 255
Image.fromarray(edges.astype(np.uint8)).save("edges.png")

THRESHOLD = 60                            # порог: белое - граница
Image.fromarray(((edges > THRESHOLD) * 255).astype(np.uint8)).save("edges_binary.png")
print("Готово: edges.png и edges_binary.png")
