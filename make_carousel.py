from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
import math

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "carousel_output"
OUT.mkdir(exist_ok=True)

W, H = 1080, 1440
STORE_NAME = "暖爪宠物洗护"
STORE_SHORT = "暖爪洗护"
FULL_ADDRESS = "姑苏区十全街880号"
ADDRESS_DETAIL = "三元坊地铁站3号东北口步行约350米"

FONT = "/System/Library/Fonts/PingFang.ttc"
FONT_B = "/System/Library/Fonts/STHeiti Medium.ttc"

def font(size, bold=False):
    return ImageFont.truetype(FONT_B if bold else FONT, size)

COLORS = {
    "mint": (138, 210, 186),
    "mint_dark": (71, 145, 124),
    "mint_light": (219, 244, 235),
    "cream": (255, 250, 238),
    "paper": (255, 254, 248),
    "wood": (222, 178, 126),
    "wood_dark": (181, 130, 82),
    "peach": (255, 202, 181),
    "rose": (246, 137, 140),
    "ink": (65, 78, 73),
    "soft": (118, 129, 124),
    "line": (216, 226, 217),
    "blue": (150, 196, 230),
    "yellow": (255, 222, 139),
}

def rounded(draw, box, r, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def shadow(base, box, r=28, alpha=38, offset=(0, 12)):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x1, y1, x2, y2 = box
    d.rounded_rectangle((x1 + offset[0], y1 + offset[1], x2 + offset[0], y2 + offset[1]), r, fill=(64, 88, 74, alpha))
    layer = layer.filter(ImageFilter.GaussianBlur(14))
    base.alpha_composite(layer)

def text_center(draw, xy, txt, fnt, fill, anchor="mm"):
    draw.text(xy, txt, font=fnt, fill=fill, anchor=anchor)

def fit_text(draw, box, txt, max_size, min_size=24, bold=False, fill=None, anchor="mm"):
    x1, y1, x2, y2 = box
    for size in range(max_size, min_size - 1, -2):
        f = font(size, bold)
        bb = draw.textbbox((0, 0), txt, font=f)
        if bb[2] - bb[0] <= x2 - x1 and bb[3] - bb[1] <= y2 - y1:
            draw.text(((x1 + x2) / 2, (y1 + y2) / 2), txt, font=f, fill=fill or COLORS["ink"], anchor=anchor)
            return
    draw.text(((x1 + x2) / 2, (y1 + y2) / 2), txt, font=font(min_size, bold), fill=fill or COLORS["ink"], anchor=anchor)

def background():
    img = Image.new("RGBA", (W, H), COLORS["cream"] + (255,))
    d = ImageDraw.Draw(img)
    for y in range(0, H, 28):
        c = (255, 252, 242, 255) if (y // 28) % 2 == 0 else (250, 247, 235, 255)
        d.rectangle((0, y, W, y + 28), fill=c)
    for x, y, s, col in [
        (62, 154, 22, COLORS["mint_light"]),
        (944, 210, 28, COLORS["peach"]),
        (74, 1260, 24, COLORS["yellow"]),
        (935, 1270, 18, COLORS["mint_light"]),
        (900, 88, 10, COLORS["mint"]),
    ]:
        d.ellipse((x - s, y - s, x + s, y + s), fill=col + (150,))
    return img

def header(img, title, subtitle, page):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((56, 52, 228, 110), 29, fill=COLORS["mint_dark"] + (255,))
    d.text((142, 81), f"{page}/3", font=font(28, True), fill=(255, 255, 255), anchor="mm")
    d.text((60, 182), title, font=font(70, True), fill=COLORS["ink"], anchor="la")
    d.text((62, 260), subtitle, font=font(34), fill=COLORS["soft"], anchor="la")

def footer_note(img, text):
    d = ImageDraw.Draw(img)
    rounded(d, (68, 1322, 1012, 1390), 34, COLORS["mint_light"] + (255,), None)
    d.text((540, 1356), text, font=font(28), fill=COLORS["mint_dark"], anchor="mm")

def paw_icon(d, cx, cy, scale=1, color=(246, 137, 140)):
    r = 10 * scale
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color)
    for dx, dy in [(-16, -14), (-5, -24), (8, -24), (19, -14)]:
        rr = 6 * scale
        d.ellipse((cx + dx*scale - rr, cy + dy*scale - rr, cx + dx*scale + rr, cy + dy*scale + rr), fill=color)

def draw_storefront(d, x, y, w, h, label=STORE_SHORT):
    rounded(d, (x, y, x + w, y + h), 34, (255, 255, 255, 255), COLORS["line"], 3)
    d.rectangle((x + 36, y + 156, x + w - 36, y + h - 38), fill=(238, 247, 241))
    d.rounded_rectangle((x + 58, y + 70, x + w - 58, y + 140), 18, fill=COLORS["mint"] + (255,))
    d.text((x + w/2, y + 105), label, font=font(36, True), fill=(255, 255, 255), anchor="mm")
    for i in range(5):
        x0 = x + 72 + i * ((w - 144) / 5)
        d.line((x0, y + 156, x0 + 32, y + 196), fill=COLORS["wood_dark"], width=5)
    rounded(d, (x + 88, y + 212, x + w - 88, y + h - 74), 18, (255, 255, 255, 255), COLORS["mint_dark"], 3)
    d.line((x + w/2, y + 212, x + w/2, y + h - 74), fill=COLORS["mint_dark"], width=3)
    rounded(d, (x + 112, y + h - 126, x + w - 112, y + h - 82), 12, COLORS["wood"] + (255,))
    paw_icon(d, x + w - 118, y + 102, 1.1, COLORS["rose"])

def draw_counter_scene(d, x, y, w, h, big=False):
    rounded(d, (x, y, x + w, y + h), 32, (255, 255, 255, 255), COLORS["line"], 3)
    d.rectangle((x + 2, y + 2, x + w - 2, y + h - 2), fill=(246, 254, 249, 255))
    d.rounded_rectangle((x + 38, y + 34, x + w - 38, y + 96), 18, fill=COLORS["mint"] + (255,))
    d.text((x + w/2, y + 65), STORE_SHORT, font=font(30 if not big else 40, True), fill=(255, 255, 255), anchor="mm")
    shelf_y = y + 140
    for row in range(2):
        sy = shelf_y + row * 92
        d.rounded_rectangle((x + 56, sy, x + 330, sy + 54), 14, fill=(255, 251, 238), outline=COLORS["wood_dark"], width=2)
        for i in range(5):
            bx = x + 76 + i * 48
            d.rounded_rectangle((bx, sy - 32, bx + 28, sy + 42), 8, fill=[COLORS["peach"], COLORS["blue"], COLORS["yellow"], COLORS["mint"]][i % 4] + (255,))
    d.rounded_rectangle((x + w - 330, y + 128, x + w - 60, y + h - 88), 22, fill=(255, 255, 255), outline=COLORS["mint_dark"], width=3)
    d.text((x + w - 195, y + 172), "洗护区", font=font(24, True), fill=COLORS["mint_dark"], anchor="mm")
    d.rounded_rectangle((x + w - 296, y + 206, x + w - 94, y + h - 128), 18, fill=(231, 247, 255), outline=COLORS["blue"], width=3)
    for i in range(3):
        d.arc((x + w - 272 + i * 48, y + 235, x + w - 200 + i * 48, y + 306), 200, 340, fill=(255,255,255), width=5)
    d.rounded_rectangle((x + 230, y + h - 198, x + w - 250, y + h - 78), 24, fill=COLORS["wood"] + (255,), outline=COLORS["wood_dark"], width=3)
    d.text((x + w/2, y + h - 138), "收银咨询台", font=font(28, True), fill=(115, 74, 42), anchor="mm")
    d.rounded_rectangle((x + 266, y + h - 300, x + 420, y + h - 202), 18, fill=(255, 250, 238), outline=COLORS["mint_dark"], width=3)
    d.text((x + 343, y + h - 250), "零食", font=font(24, True), fill=COLORS["mint_dark"], anchor="mm")

def draw_pin(d, x, y, label, color):
    d.ellipse((x - 32, y - 54, x + 32, y + 10), fill=color + (255,))
    d.polygon([(x - 16, y - 2), (x + 16, y - 2), (x, y + 30)], fill=color + (255,))
    d.ellipse((x - 14, y - 36, x + 14, y - 8), fill=(255,255,255))
    rounded(d, (x + 42, y - 54, x + 208, y + 2), 24, (255,255,255,255), COLORS["line"], 2)
    d.text((x + 125, y - 27), label, font=font(24, True), fill=COLORS["ink"], anchor="mm")

def arrow_line(d, pts, color, width=22):
    d.line(pts, fill=color + (255,), width=width, joint="curve")
    for i in range(1, len(pts)):
        x1, y1 = pts[i-1]
        x2, y2 = pts[i]
        if abs(x2-x1) + abs(y2-y1) > 90:
            ang = math.atan2(y2-y1, x2-x1)
            ax, ay = x2, y2
            size = 34
            p1 = (ax, ay)
            p2 = (ax - size * math.cos(ang - .55), ay - size * math.sin(ang - .55))
            p3 = (ax - size * math.cos(ang + .55), ay - size * math.sin(ang + .55))
            d.polygon([p1, p2, p3], fill=color + (255,))

def slide1():
    img = background()
    d = ImageDraw.Draw(img)
    header(img, "十全街到店指引", "三元坊地铁站3号东北口 · 步行约350米", "1")
    shadow(img, (68, 350, 1012, 1192), 42, 36)
    rounded(d, (68, 350, 1012, 1192), 42, COLORS["paper"] + (255,), COLORS["line"], 3)
    map_box = (112, 390, 968, 950)
    rounded(d, map_box, 34, (243, 253, 248, 255), None)
    for x in [250, 440, 630, 820]:
        d.line((x, 420, x, 920), fill=(220, 235, 227), width=10)
    for y in [520, 660, 820]:
        d.line((130, y, 945, y), fill=(220, 235, 227), width=10)
    d.rounded_rectangle((146, 560, 390, 742), 28, fill=(255, 247, 220), outline=(238, 219, 163), width=3)
    d.text((268, 628), "十全街", font=font(36, True), fill=(153, 119, 45), anchor="mm")
    d.text((268, 682), "沿街步行", font=font(24), fill=(153, 119, 45), anchor="mm")
    d.rounded_rectangle((690, 448, 936, 610), 28, fill=(225, 242, 255), outline=COLORS["blue"], width=3)
    d.text((813, 506), "网盟科技", font=font(28, True), fill=(61, 111, 145), anchor="mm")
    d.text((813, 548), "苏州研发部", font=font(24), fill=(61, 111, 145), anchor="mm")
    d.rounded_rectangle((636, 744, 910, 890), 32, fill=COLORS["mint_light"] + (255,), outline=COLORS["mint_dark"], width=4)
    d.text((773, 784), "十全街880号", font=font(28, True), fill=COLORS["mint_dark"], anchor="mm")
    d.text((773, 830), STORE_SHORT, font=font(34, True), fill=COLORS["mint_dark"], anchor="mm")
    paw_icon(d, 772, 858, 1.0, COLORS["rose"])
    arrow_line(d, [(210, 830), (372, 830), (372, 660), (610, 660), (610, 812), (690, 812)], COLORS["rose"], 20)
    draw_pin(d, 184, 838, "3号东北口", COLORS["mint_dark"])
    draw_pin(d, 780, 716, "到店", COLORS["rose"])
    rounded(d, (112, 964, 968, 1180), 28, (255, 255, 255, 238), COLORS["line"], 2)
    d.text((152, 990), "到店小贴士", font=font(34, True), fill=COLORS["ink"], anchor="la")
    tips = [("1", "三元坊地铁站3号东北口出站"), ("2", "沿十全街步行约350米"), ("3", "看到十全街880号即可到店")]
    y = 1060
    for n, t in tips:
        d.ellipse((154, y - 16, 186, y + 16), fill=COLORS["mint"] + (255,))
        d.text((170, y), n, font=font(19, True), fill=(255, 255, 255), anchor="mm")
        d.text((210, y), t, font=font(24), fill=COLORS["ink"], anchor="lm")
        y += 44
    footer_note(img, f"{FULL_ADDRESS} · {ADDRESS_DETAIL}")
    img.convert("RGB").save(OUT / "01-map-guide.png", quality=95)

def slide2():
    img = background()
    d = ImageDraw.Draw(img)
    header(img, "跟着箭头走", "从三元坊地铁站到门店，路线清楚不迷路", "2")
    shadow(img, (68, 338, 1012, 724), 42, 36)
    rounded(d, (68, 338, 1012, 724), 42, COLORS["paper"] + (255,), COLORS["line"], 3)
    d.rounded_rectangle((112, 388, 362, 638), 34, fill=(235, 247, 255), outline=COLORS["blue"], width=3)
    d.text((237, 490), "三元坊", font=font(34, True), fill=(61, 111, 145), anchor="mm")
    d.text((237, 538), "3号东北口", font=font(28, True), fill=(61, 111, 145), anchor="mm")
    d.rounded_rectangle((420, 388, 660, 638), 34, fill=(255, 247, 220), outline=(238, 219, 163), width=3)
    d.text((540, 490), "十全街", font=font(36, True), fill=(153, 119, 45), anchor="mm")
    d.text((540, 538), "步行350米", font=font(26), fill=(153, 119, 45), anchor="mm")
    d.rounded_rectangle((718, 388, 968, 638), 34, fill=COLORS["mint_light"] + (255,), outline=COLORS["mint_dark"], width=4)
    d.text((843, 472), "880号", font=font(32, True), fill=COLORS["mint_dark"], anchor="mm")
    d.text((843, 518), STORE_SHORT, font=font(30, True), fill=COLORS["mint_dark"], anchor="mm")
    paw_icon(d, 842, 548, 1.4, COLORS["rose"])
    arrow_line(d, [(362, 512), (420, 512)], COLORS["rose"], 18)
    arrow_line(d, [(660, 512), (718, 512)], COLORS["rose"], 18)
    d.text((120, 786), "看见这些标志就快到啦", font=font(42, True), fill=COLORS["ink"], anchor="la")
    items = [
        ((92, 844, 320, 1118), "十全街门牌", "认准880号"),
        ((426, 844, 654, 1118), "沿街店铺", "到店前可电话确认"),
        ((760, 844, 988, 1118), "宠物洗护区", "右侧玻璃隔间"),
    ]
    for box, title, sub in items:
        shadow(img, box, 28, 22, (0, 8))
        rounded(d, box, 28, (255, 255, 255, 255), COLORS["line"], 3)
        x1, y1, x2, y2 = box
        if "招牌" in title:
            d.rounded_rectangle((x1 + 34, y1 + 34, x2 - 34, y1 + 118), 24, fill=COLORS["mint"] + (255,))
            d.text(((x1+x2)/2, y1 + 76), STORE_SHORT, font=font(24, True), fill=(255,255,255), anchor="mm")
            d.rounded_rectangle((x1 + 62, y1 + 130, x2 - 62, y1 + 166), 12, fill=(255,255,255), outline=COLORS["mint_dark"], width=2)
            paw_icon(d, (x1+x2)/2, y1 + 158, .7, COLORS["rose"])
        elif "收银" in title:
            d.rounded_rectangle((x1 + 32, y1 + 58, x2 - 32, y1 + 150), 22, fill=COLORS["wood"] + (255,), outline=COLORS["wood_dark"], width=3)
            d.rounded_rectangle((x1 + 62, y1 + 24, x2 - 62, y1 + 66), 14, fill=COLORS["mint"] + (255,))
            d.text(((x1+x2)/2, y1+45), "咨询", font=font(20, True), fill=(255,255,255), anchor="mm")
        else:
            d.rounded_rectangle((x1 + 44, y1 + 36, x2 - 44, y1 + 156), 22, fill=(231, 247, 255), outline=COLORS["blue"], width=3)
            d.arc((x1 + 72, y1 + 68, x2 - 72, y1 + 136), 200, 340, fill=(255,255,255), width=5)
        d.text(((x1+x2)/2, y2 - 82), title, font=font(26, True), fill=COLORS["ink"], anchor="mm")
        d.text(((x1+x2)/2, y2 - 38), sub, font=font(22), fill=COLORS["soft"], anchor="mm")
    shadow(img, (90, 1164, 990, 1278), 30, 22, (0, 8))
    rounded(d, (90, 1164, 990, 1278), 30, (255,255,255,255), COLORS["line"], 3)
    d.text((140, 1221), "导航搜索", font=font(28, True), fill=COLORS["soft"], anchor="lm")
    d.text((340, 1221), "十全街880号 · 三元坊地铁站", font=font(34, True), fill=COLORS["mint_dark"], anchor="lm")
    footer_note(img, f"{FULL_ADDRESS} · {ADDRESS_DETAIL}")
    img.convert("RGB").save(OUT / "02-route-steps.png", quality=95)

def slide3():
    img = background()
    d = ImageDraw.Draw(img)
    header(img, "到店信息一眼看", "十全街沿线门店，到店前可电话确认", "3")
    shadow(img, (68, 334, 1012, 910), 42, 36)
    draw_counter_scene(d, 68, 334, 944, 576, True)
    d.text((108, 972), "统一装修风格", font=font(42, True), fill=COLORS["ink"], anchor="la")
    chips = [("奶白墙面", COLORS["cream"]), ("浅木柜台", COLORS["wood"]), ("薄荷绿导视", COLORS["mint"]), ("通透洗护区", COLORS["blue"])]
    x = 108
    y = 1038
    for label, col in chips:
        tw = d.textbbox((0,0), label, font=font(28, True))[2] + 72
        rounded(d, (x, y, x + tw, y + 62), 31, (255,255,255,255), COLORS["line"], 3)
        d.ellipse((x + 22, y + 18, x + 48, y + 44), fill=col + (255,))
        d.text((x + 62, y + 31), label, font=font(28, True), fill=COLORS["ink"], anchor="lm")
        x += tw + 22
        if x > 820:
            x = 108
            y += 78
    shadow(img, (90, 1194, 990, 1294), 30, 22, (0, 8))
    rounded(d, (90, 1194, 990, 1294), 30, (255,255,255,255), COLORS["line"], 3)
    d.text((132, 1244), "营业时间", font=font(28, True), fill=COLORS["soft"], anchor="lm")
    d.text((332, 1244), "10:00 - 21:00", font=font(40, True), fill=COLORS["mint_dark"], anchor="lm")
    d.rounded_rectangle((760, 1215, 946, 1273), 29, fill=COLORS["rose"] + (255,))
    d.text((853, 1244), "欢迎到店", font=font(28, True), fill=(255,255,255), anchor="mm")
    footer_note(img, f"{FULL_ADDRESS} · {ADDRESS_DETAIL}")
    img.convert("RGB").save(OUT / "03-store-interior.png", quality=95)

def make_preview():
    html = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>门店地图指引轮播图</title>
<style>
body{margin:0;background:#f7f4e9;font-family:-apple-system,BlinkMacSystemFont,"PingFang SC",sans-serif;color:#414e49}
.wrap{max-width:1180px;margin:0 auto;padding:32px}
h1{font-size:28px;margin:0 0 20px}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
img{width:100%;border-radius:18px;box-shadow:0 14px 40px rgba(65,78,73,.16);background:white}
p{color:#76817c}
@media(max-width:900px){.grid{grid-template-columns:1fr}.wrap{padding:18px}}
</style>
</head>
<body>
<main class="wrap">
<h1>清新可爱门店地图指引轮播图</h1>
<p>三张图片尺寸均为 1080 x 1440，可直接用于小红书、朋友圈或门店社媒宣传。门店名、地址和地标可继续替换为真实信息。</p>
<section class="grid">
<img src="01-map-guide.png" alt="门店地图指引">
<img src="02-route-steps.png" alt="跟着箭头走">
<img src="03-store-interior.png" alt="店内环境">
</section>
</main>
</body>
</html>"""
    (OUT / "preview.html").write_text(html, encoding="utf-8")

def draw_map_background(d, box):
    x1, y1, x2, y2 = box
    rounded(d, box, 34, (236, 244, 255, 255), COLORS["line"], 3)
    d.rectangle((x1 + 2, y1 + 2, x2 - 2, y2 - 2), fill=(233, 241, 253, 255))
    # Waterway and streets, inspired by the provided map screenshot.
    canal = [(x1 + 730, y1 - 30), (x1 + 796, y1 + 174), (x1 + 774, y1 + 420), (x1 + 910, y2 + 36)]
    d.line(canal, fill=(122, 190, 232), width=46, joint="curve")
    d.line((x1 + 70, y1 + 540, x2 - 40, y1 + 150), fill=(179, 190, 212), width=76)
    d.line((x1 + 70, y1 + 540, x2 - 40, y1 + 150), fill=(218, 226, 241), width=56)
    d.line((x1 + 90, y1 + 642, x2 - 56, y1 + 250), fill=(111, 204, 168), width=10)
    d.line((x1 + 112, y1 + 680, x2 - 40, y1 + 292), fill=(246, 136, 133), width=7)
    for sx, sy, label in [
        (x1 + 120, y1 + 120, "26号"),
        (x1 + 750, y1 + 300, "1号楼"),
        (x1 + 834, y1 + 540, "8号楼"),
        (x1 + 214, y1 + 868, "7幢"),
        (x1 + 56, y1 + 980, "燕家巷"),
    ]:
        rounded(d, (sx - 58, sy - 26, sx + 58, sy + 26), 14, (255, 255, 255, 230), (198, 214, 236), 2)
        d.text((sx, sy), label, font=font(24, True), fill=(108, 130, 160), anchor="mm")
    labels = [
        (x1 + 200, y1 + 330, "嘉华计算机", COLORS["soft"]),
        (x1 + 270, y1 + 454, "玫瑰首饰", (150, 103, 190)),
        (x1 + 660, y1 + 110, "网盟科技集团", COLORS["soft"]),
        (x1 + 292, y1 + 650, "萌馋妞冰糖葫芦", (224, 143, 66)),
        (x1 + 300, y1 + 790, "原点食堂", (224, 143, 66)),
        (x1 + 704, y1 + 674, "挽苏旗袍", (164, 114, 196)),
    ]
    for lx, ly, txt, col in labels:
        d.text((lx, ly), txt, font=font(28, True), fill=col, anchor="mm")
    d.text((x1 + 170, y1 + 555), "十全街", font=font(42, True), fill=(84, 102, 132), anchor="mm")
    rounded(d, (x1 + 585, y1 + 408, x1 + 710, y1 + 462), 16, (255, 255, 255, 238), (198, 214, 236), 2)
    d.text((x1 + 648, y1 + 435), "880号", font=font(24, True), fill=(108, 130, 160), anchor="mm")

def draw_big_pin(d, x, y):
    d.ellipse((x - 64, y - 96, x + 64, y + 32), fill=(255, 82, 95, 255))
    d.polygon([(x - 34, y + 16), (x + 34, y + 16), (x, y + 90)], fill=(255, 82, 95, 255))
    d.ellipse((x - 28, y - 60, x + 28, y - 4), fill=(255, 255, 255, 255))

def slide1():
    img = background()
    d = ImageDraw.Draw(img)
    header(img, "十全街 880 号", "三元坊地铁站3号东北口 · 步行约350米", "1")
    shadow(img, (62, 330, 1018, 1112), 42, 42)
    draw_map_background(d, (62, 330, 1018, 1112))
    draw_big_pin(d, 664, 742)
    rounded(d, (168, 972, 912, 1102), 32, (255, 255, 255, 242), COLORS["line"], 3)
    d.text((218, 1020), "十全街", font=font(34, True), fill=COLORS["ink"], anchor="lm")
    d.text((218, 1068), "定位：姑苏区十全街880号", font=font(32, True), fill=(255, 82, 95), anchor="lm")
    shadow(img, (80, 1162, 1000, 1288), 34, 24)
    rounded(d, (80, 1162, 1000, 1288), 34, (255, 255, 255, 255), COLORS["line"], 3)
    d.text((132, 1212), "地址", font=font(30, True), fill=COLORS["soft"], anchor="lm")
    d.text((254, 1212), FULL_ADDRESS, font=font(40, True), fill=COLORS["ink"], anchor="lm")
    d.text((254, 1262), ADDRESS_DETAIL, font=font(28), fill=COLORS["soft"], anchor="lm")
    footer_note(img, "导航可搜索：十全街880号")
    img.convert("RGB").save(OUT / "01-map-guide.png", quality=95)
    img.convert("RGB").save(OUT / "shiquan-01-map-guide.png", quality=95)

def slide2():
    img = background()
    d = ImageDraw.Draw(img)
    header(img, "从地铁站这样走", "3号东北口出站后，沿十全街步行约350米", "2")
    steps = [
        ("01", "三元坊站", "从 3 号东北口出站", COLORS["blue"]),
        ("02", "沿十全街", "向十全街 880 号方向步行", COLORS["yellow"]),
        ("03", "到达门店", "看到 880 号后电话确认门头", COLORS["mint"]),
    ]
    y = 346
    for num, title, desc, col in steps:
        shadow(img, (70, y, 1010, y + 206), 34, 26)
        rounded(d, (70, y, 1010, y + 206), 34, (255, 255, 255, 255), COLORS["line"], 3)
        d.ellipse((118, y + 54, 214, y + 150), fill=col + (255,))
        d.text((166, y + 102), num, font=font(34, True), fill=(255, 255, 255), anchor="mm")
        d.text((258, y + 74), title, font=font(44, True), fill=COLORS["ink"], anchor="lm")
        d.text((258, y + 132), desc, font=font(30), fill=COLORS["soft"], anchor="lm")
        y += 244
    shadow(img, (70, 1096, 1010, 1278), 34, 24)
    rounded(d, (70, 1096, 1010, 1278), 34, (250, 255, 252, 255), COLORS["line"], 3)
    d.text((120, 1154), "导航搜索", font=font(30, True), fill=COLORS["soft"], anchor="lm")
    d.text((330, 1154), "十全街880号", font=font(48, True), fill=COLORS["mint_dark"], anchor="lm")
    d.text((120, 1224), "参考：姑苏区十全街880号（三元坊地铁站3号东北口步行350米）", font=font(28), fill=COLORS["ink"], anchor="lm")
    footer_note(img, "到店前可电话确认门头位置")
    img.convert("RGB").save(OUT / "02-route-steps.png", quality=95)
    img.convert("RGB").save(OUT / "shiquan-02-route-steps.png", quality=95)

def slide3():
    img = background()
    d = ImageDraw.Draw(img)
    header(img, "到店信息确认", "十全街沿线门店 · 建议先电话确认", "3")
    shadow(img, (70, 326, 1010, 570), 38, 34)
    rounded(d, (70, 326, 1010, 570), 38, (255, 255, 255, 255), COLORS["line"], 3)
    d.text((126, 404), "姑苏区十全街880号", font=font(50, True), fill=COLORS["ink"], anchor="la")
    d.text((126, 492), "三元坊地铁站3号东北口步行350米", font=font(34), fill=COLORS["soft"], anchor="la")
    actions = [("添加行程", COLORS["blue"]), ("地图", COLORS["mint_dark"]), ("电话", COLORS["soft"])]
    x = 126
    for label, col in actions:
        rounded(d, (x, 632, x + 250, 758), 30, (255, 255, 255, 255), COLORS["line"], 3)
        d.ellipse((x + 50, 662, x + 106, 718), fill=col + (255,))
        d.text((x + 154, 696), label, font=font(30, True), fill=COLORS["ink"], anchor="lm")
        x += 300
    shadow(img, (70, 844, 1010, 1160), 38, 30)
    rounded(d, (70, 844, 1010, 1160), 38, (250, 255, 252, 255), COLORS["line"], 3)
    d.text((126, 914), "预约提醒", font=font(42, True), fill=COLORS["ink"], anchor="la")
    notes = ["请携带牵引绳或航空箱", "皮肤病、术后恢复需提前告知", "周末建议提前 1 天预约"]
    y = 984
    for i, note in enumerate(notes, 1):
        d.ellipse((132, y - 19, 170, y + 19), fill=COLORS["mint"] + (255,))
        d.text((151, y), str(i), font=font(22, True), fill=(255, 255, 255), anchor="mm")
        d.text((200, y), note, font=font(30), fill=COLORS["ink"], anchor="lm")
        y += 58
    footer_note(img, "营业时间：10:00 - 21:00")
    img.convert("RGB").save(OUT / "03-store-interior.png", quality=95)
    img.convert("RGB").save(OUT / "shiquan-03-store-info.png", quality=95)

if __name__ == "__main__":
    slide1()
    slide2()
    slide3()
    make_preview()
    print("generated:")
    for p in sorted(OUT.iterdir()):
        print(p)
