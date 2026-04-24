from PIL import Image, ImageDraw
import os, zipfile

# 출력 기본 폴더
base_dir = 'band9_set'
os.makedirs(base_dir, exist_ok=True)

# 색상 정의
bg = (0, 0, 0, 255)
accent = (0, 255, 200, 255)      # 민트 (시간)
secondary = (180, 180, 180, 255)  # 회색 (배터리/날짜/걸음)

# 두 해상도: Band 9, Band 9 Active
sizes = {
    'band9_192x490': (192, 490),
    'active_172x320': (172, 320)
}

def make_layout_previews():
    for name, (W, H) in sizes.items():
        img = Image.new('RGBA', (W, H), bg)
        d = ImageDraw.Draw(img)

        def center_text(y, text, color, size):
            w = len(text) * size * 0.6
            h = size
            x = int((W - w) / 2)
            d.text((x, y - h / 2), text, fill=color)

        battery_y = int(H * 0.06)
        date_y    = int(H * 0.16)
        hh_y      = int(H * 0.32)
        mm_y      = int(H * 0.46)
        ss_y      = int(H * 0.60)
        steps_y   = int(H * 0.86)

        center_text(battery_y, '85%', secondary, int(H * 0.05))
        center_text(date_y, '04/24 FRI', secondary, int(H * 0.055))
        center_text(hh_y, '12', accent, int(H * 0.12))
        center_text(mm_y, '34', accent, int(H * 0.12))
        center_text(ss_y, '56', accent, int(H * 0.12))
        center_text(steps_y, '12345', secondary, int(H * 0.065))

        out_path = os.path.join(base_dir, f'layout_preview_{name}.png')
        img.save(out_path)
        print('saved:', out_path)

def make_digits(folder, scale, color):
    path = os.path.join(base_dir, folder)
    os.makedirs(path, exist_ok=True)

    patterns = {
        '0': ['111','101','101','101','111'],
        '1': ['010','110','010','010','111'],
        '2': ['111','001','111','100','111'],
        '3': ['111','001','111','001','111'],
        '4': ['101','101','111','001','001'],
        '5': ['111','100','111','001','111'],
        '6': ['111','100','111','101','111'],
        '7': ['111','001','001','001','001'],
        '8': ['111','101','111','101','111'],
        '9': ['111','101','111','001','111'],
    }

    pad = scale // 2
    w = 3 * scale + 2 * pad
    h = 5 * scale + 2 * pad

    for ch, rows in patterns.items():
        img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        for yy, row in enumerate(rows):
            for xx, val in enumerate(row):
                if val == '1':
                    x0 = pad + xx * scale
                    y0 = pad + yy * scale
                    d.rounded_rectangle(
                        [x0, y0, x0 + scale - 2, y0 + scale - 2],
                        radius=scale // 3,
                        fill=color
                    )
        out_path = os.path.join(path, f'{ch}.png')
        img.save(out_path)
        print('saved:', out_path)

    # minus (-)
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(
        [pad, h // 2 - scale // 3, w - pad, h // 2 + scale // 3],
        radius=scale // 3,
        fill=color
    )
    img.save(os.path.join(path, 'minus.png'))

    # percent (%)
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([pad, pad, pad + scale * 2, pad + scale * 2], fill=color)
    d.ellipse([w - pad - scale * 2, h - pad - scale * 2, w - pad, h - pad], fill=color)
    d.line(
        [pad + scale * 2, h - pad - scale * 2, w - pad - scale * 2, pad + scale * 2],
        fill=color,
        width=max(2, scale // 2)
    )
    img.save(os.path.join(path, 'percent.png'))

def make_zip():
    zip_path = 'band9_full_set.zip'
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(base_dir):
            for f in files:
                full = os.path.join(root, f)
                arc = os.path.relpath(full, '.')
                z.write(full, arcname=arc)
    print('ZIP created:', zip_path)

if __name__ == '__main__':
    make_layout_previews()
    make_digits('digits_large_mint', scale=10, color=accent)
    make_digits('digits_small_gray', scale=7, color=secondary)
    make_zip()
    print('Done! Check band9_full_set.zip')
