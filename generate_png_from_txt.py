"""Generate PNG screenshots from textual request/response snapshots.

Reads all .txt files in the screenshots/ folder and renders them into PNG images
using Pillow. This is a fast, offline way to produce visual evidence for the
report without a browser.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap
import os

IN_DIR = os.path.join(os.path.dirname(__file__), 'screenshots')
OUT_DIR = IN_DIR
os.makedirs(OUT_DIR, exist_ok=True)

FONT_PATH = None
# Try common fonts
for p in [
    r'C:\Windows\Fonts\seguiemj.ttf',
    r'C:\Windows\Fonts\arial.ttf',
    r'C:\Windows\Fonts\segoeui.ttf',
]:
    if os.path.exists(p):
        FONT_PATH = p
        break

if FONT_PATH is None:
    # fallback to default PIL font
    from PIL import ImageFont
    DEFAULT_FONT = ImageFont.load_default()
else:
    DEFAULT_FONT = ImageFont.truetype(FONT_PATH, 14)

MAX_WIDTH = 1200
PADDING = 16
BG = (255, 255, 255)
FG = (18, 18, 18)

def render_text_to_png(txt_path, out_path):
    with open(txt_path, 'r', encoding='utf-8', errors='ignore') as f:
        text = f.read()
    lines = []
    wrapper = textwrap.TextWrapper(width=120)
    for paragraph in text.split('\n'):
        if paragraph.strip() == '':
            lines.append('')
        else:
            wrapped = wrapper.wrap(paragraph)
            if not wrapped:
                lines.append('')
            else:
                lines.extend(wrapped)
    # estimate height
    font = DEFAULT_FONT
    line_height = getattr(font, 'getsize', lambda s: (8,16))('A')[1] + 4
    img_h = PADDING*2 + line_height * max(10, len(lines))
    img_w = MAX_WIDTH
    img = Image.new('RGB', (img_w, img_h), BG)
    draw = ImageDraw.Draw(img)
    y = PADDING
    x = PADDING
    for line in lines:
        draw.text((x, y), line, font=font, fill=FG)
        y += line_height
        if y > img_h - PADDING:
            break
    # crop to content
    bbox = img.getbbox()
    if bbox:
        img = img.crop(bbox)
    img.save(out_path)
    print('Wrote', out_path)


def main():
    files = [f for f in os.listdir(IN_DIR) if f.endswith('.txt')]
    if not files:
        print('No .txt files found in', IN_DIR)
        return
    for f in files:
        in_path = os.path.join(IN_DIR, f)
        out_name = os.path.splitext(f)[0] + '.png'
        out_path = os.path.join(OUT_DIR, out_name)
        try:
            render_text_to_png(in_path, out_path)
        except Exception as e:
            print('Failed for', in_path, e)

if __name__ == '__main__':
    main()
