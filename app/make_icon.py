"""生成应用图标：圆角渐变底 + 时钟表盘，输出 icon.png 与多尺寸 icon.ico"""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "src-tauri", "icons")
os.makedirs(OUT_DIR, exist_ok=True)

S = 1024
# --- 对角渐变 ---
g = Image.new("RGB", (2, 2))
g.putpixel((0, 0), (255, 214, 150))
g.putpixel((1, 0), (255, 178, 110))
g.putpixel((0, 1), (255, 178, 110))
g.putpixel((1, 1), (255, 128, 110))
grad = g.resize((S, S), Image.BICUBIC)

# --- 圆角遮罩 ---
mask = Image.new("L", (S, S), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, S - 1, S - 1], radius=228, fill=255)

icon = Image.new("RGBA", (S, S), (0, 0, 0, 0))
icon.paste(grad, (0, 0), mask)

d = ImageDraw.Draw(icon)
INK = (58, 26, 6, 255)
cx, cy = S // 2, S // 2

# 表盘外圈
d.ellipse([232, 232, S - 232, S - 232], outline=INK, width=46)
# 指针（12 点方向 + 右下方向）
d.line([cx, cy, cx, 336], fill=INK, width=46)
d.line([cx, cy, cx + 118, cy + 62], fill=INK, width=46)
# 圆头
for (x, y) in [(cx, 336), (cx + 118, cy + 62)]:
    d.ellipse([x - 23, y - 23, x + 23, y + 23], fill=INK)
# 中心轴
d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=INK)
# 顶部小按钮
d.rounded_rectangle([cx - 62, 150, cx + 62, 196], radius=23, fill=INK)

png_path = os.path.join(OUT_DIR, "icon.png")
ico_path = os.path.join(OUT_DIR, "icon.ico")
icon.save(png_path)
icon.save(ico_path, sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
print("ok:", png_path, os.path.getsize(png_path), "bytes")
print("ok:", ico_path, os.path.getsize(ico_path), "bytes")
