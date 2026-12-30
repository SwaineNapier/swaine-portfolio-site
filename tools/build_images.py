"""Render the original drawings/photos into web images.

Run from the portfolio-site folder:
    tools/.venv/bin/python tools/build_images.py

Sources are the original files in this folder (PDF/AI/PSD/PNG).
Entries marked FALLBACK use images from current-site/portfolio.html
(cut from the PDF) because the original file is not in the folder yet.
Swap the path when you find the original and re-run.
"""
import json, os, sys, warnings
import pymupdf
from PIL import Image, ImageChops

warnings.filterwarnings("ignore")
Image.MAX_IMAGE_PIXELS = None
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "img")

PAV = "Editable Flies (Paviion)/"
LIB = "Editable Files(Library)/"
FEN = "Final Board Folder/"
CHE = "Chelsea Project/"
USB = "USB originals/Arch 2140/"   # copied from the USB drive (Arch 2140)
REV = "USB originals/Revit/"       # copied from the USB drive
OLD = "tools/old/"  # FALLBACK images extracted from current-site/portfolio.html

# id: (source, page, kind)   kind: "photo" (renders/photos) or "drawing"
M = {
    # Sloped Pavilion
    "pav-render":   (PAV + "Assignment 2.2 Final Product-2.pdf", 0, "photo"),
    "pav-plan":     (PAV + "Assignment 2.2 Final Plan.pdf", 0, "drawing"),
    "pav-sections": (PAV + "Assignment 2.2 Sectiond.pdf", 0, "drawing"),
    "pav-ground":   (PAV + "Pavil Ground.png", 0, "photo"),
    "pav-balcony":  (PAV + "Pavil Balcony.png", 0, "photo"),
    "pav-study-1":  (OLD + "p4m1.jpg", 0, "photo"),   # green study model, from the InDesign PDF (approved)
    "pav-study-2":  (OLD + "p4m2.jpg", 0, "photo"),   # green study model, from the InDesign PDF (approved)
    # Chinatown Library
    "lib-ground":   (LIB + "BottomFloorPlan.pdf", 0, "drawing"),
    "lib-shadows":  (LIB + "Shadows Site Plan.png", 0, "drawing"),
    "lib-context":  (LIB + "3.5 Final Product.ai", 1, "drawing"),
    "lib-section":  (LIB + "3.5 Final Product.ai", 0, "drawing"),
    "lib-plans-1":  (LIB + "3.5 Final Plans.pdf", 0, "drawing"),
    "lib-plans-2":  (LIB + "3.5 Final Plans.pdf", 1, "drawing"),
    "lib-view-1":   (LIB + "Library View 1.psd", 0, "photo"),
    "lib-view-2":   (LIB + "Library View 2.psd", 0, "photo"),
    # Fenway housing
    "fen-site":     (FEN + "2140 Site Plan .pdf", 0, "drawing"),
    "fen-axon":     (FEN + "2140 Axon.pdf", 0, "drawing"),
    "fen-dia-1":    (FEN + "2140 Diagram 1.pdf", 0, "drawing"),
    "fen-dia-2":    (FEN + "2140 Diagram 2.pdf", 0, "drawing"),
    "fen-dia-3":    (FEN + "2140 Diagram 3.pdf", 0, "drawing"),
    "fen-ground":   (FEN + "2140 Ground Plan.pdf", 0, "drawing"),
    "fen-floor":    (FEN + "2140 FloorPlan.pdf", 0, "drawing"),
    "fen-sec-aa":   (FEN + "2140 Section AA.pdf", 0, "drawing"),
    "fen-sec-bb":   (FEN + "2140 Section BB.pdf", 0, "drawing"),
    "fen-unit-1":   (FEN + "2140 Room1 .pdf", 0, "drawing"),
    "fen-unit-2":   (FEN + "2140 Room 2.pdf", 0, "drawing"),
    "fen-unit-3":   (FEN + "2140 Room 3.pdf", 0, "drawing"),
    "fen-unit-4":   (FEN + "2140 Room 4.pdf", 0, "drawing"),
    "fen-hall":     (FEN + "2140 Hallway Render .pdf", 0, "photo"),
    "fen-court":    (USB + "2140 UrbanColubnGrid.pdf", 0, "photo"),   # Out Door Render
    "fen-elev":     (USB + "2140 Elevation.pdf", 0, "photo"),         # Front Elevation Render
    "fen-pubpriv":  (USB + "2140 Public Private.pdf", 0, "drawing"),
    "fen-types":    (USB + "types of housing (1).ai", 0, "drawing"),
    "fen-typology": (USB + "FenwayTypologyAxon [Converted].ai", 0, "drawing"),
    "fen-secmodel": (USB + "2140 Section Model.psd", 0, "photo"),
    "fen-secmodel-2": (USB + "2140 Section Model 2.psd", 0, "photo"),
    "fen-massmodel": (USB + "2140 Small Model.psd", 0, "photo"),
    # Chelsea Street Bridge Park
    "che-stake":    (CHE + "Stakeholder_Network.pdf", 0, "drawing"),
    "che-barriers": (CHE + "Barriers_to_Access_revised_v2.pdf", 0, "drawing"),
    "che-context":  (CHE + "CHELSEA_Plan_1in-100ft_11x17_styled_updated.pdf", 0, "drawing"),
    "che-bubble":   (CHE + "Chelsea_Bridge_Park_Bubble_Diagram.pdf", 0, "drawing"),
    "che-plan":     (CHE + "CHELSEA_Plan_1in-40ft_11x17_styled.pdf", 0, "drawing"),
    "che-section":  (CHE + "CHELSEA_Section-AA_projected_1in-10ft_24x36 [Converted].pdf", 0, "drawing"),
    "che-family":   (CHE + "CHELSEA_Diagram3A-Family-Journey_1in-50ft.pdf", 0, "drawing"),
    "che-show":     (CHE + "CHELSEA_Diagram3B-Performance-Journey_1in-50ft.pdf", 0, "drawing"),
    "che-axon":     (CHE + "CHELSEA_Axon_Styled_1in-40ft_11x17 [Converted].pdf", 0, "drawing"),
    "che-model-1":  (CHE + "IMG_7471.psd", 0, "photo"),
    "che-model-2":  (CHE + "IMG_7473.psd", 0, "photo"),
    "che-model-3":  (CHE + "IMG_7470.psd", 0, "photo"),
    # Revit
    "rev-a101":     (REV + "Townhouse plans - Sheet - A101 - Unnamed.pdf", 0, "drawing"),
    "rev-a102":     (REV + "Townhouse plans - Sheet - A102 - Unnamed.pdf", 0, "drawing"),
}

MAX_LONG = {"drawing": 3000, "photo": 2400}
WIDTHS = [800, 1600]


def trim_box(im, pad=0.025):
    """Bounding box of non-white content, padded. Only page margins are removed."""
    g = im.convert("L").point(lambda v: 255 if v > 246 else 0)
    bbox = ImageChops.invert(g).getbbox()
    if not bbox:
        return (0, 0, im.width, im.height)
    w, h = im.size
    p = int(max(bbox[2] - bbox[0], bbox[3] - bbox[1]) * pad)
    return (max(0, bbox[0] - p), max(0, bbox[1] - p), min(w, bbox[2] + p), min(h, bbox[3] + p))


def load(src, page, kind):
    path = os.path.join(ROOT, src)
    ext = path.lower().rsplit(".", 1)[-1]
    if ext in ("pdf", "ai"):
        doc = pymupdf.open(path)
        pg = doc[page]
        r = pg.rect
        z = 1200 / max(r.width, r.height)
        lo = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False)
        lo = Image.frombytes("RGB", (lo.width, lo.height), lo.samples)
        x0, y0, x1, y1 = trim_box(lo) if kind == "drawing" else (0, 0, lo.width, lo.height)
        clip = pymupdf.Rect(r.x0 + x0 / z, r.y0 + y0 / z, r.x0 + x1 / z, r.y0 + y1 / z)
        zz = MAX_LONG[kind] / max(clip.width, clip.height)
        pix = pg.get_pixmap(matrix=pymupdf.Matrix(zz, zz), clip=clip, alpha=False)
        return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    if ext == "psd":
        from psd_tools import PSDImage
        im = PSDImage.open(path).composite()
    else:
        im = Image.open(path)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, "white")
        bg.paste(im, mask=im.split()[-1])
        im = bg
    im = im.convert("RGB")
    if kind == "drawing":
        im = im.crop(trim_box(im))
    return im


def save(im, name, kind):
    q = 86 if kind == "drawing" else 80
    im.save(os.path.join(OUT, name), "WEBP", quality=q, method=6)


def main(only=None):
    os.makedirs(OUT, exist_ok=True)
    meta_path = os.path.join(ROOT, "tools", "images.json")
    meta = json.load(open(meta_path)) if os.path.exists(meta_path) else {}
    for key, (src, page, kind) in M.items():
        if only and key not in only:
            continue
        im = load(src, page, kind)
        long_side = max(im.size)
        if long_side > MAX_LONG[kind]:
            im.thumbnail((MAX_LONG[kind], MAX_LONG[kind]), Image.LANCZOS)
        full = f"{key}-full.webp"
        save(im, full, kind)
        sizes = {}
        for w in WIDTHS:
            if im.width <= w * 1.1 and w != WIDTHS[0]:
                break
            s = im.copy()
            if s.width > w:
                s = s.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            save(s, f"{key}-{w}.webp", kind)
            sizes[w] = s.width
        meta[key] = {"w": im.width, "h": im.height, "kind": kind, "sizes": sizes,
                     "fallback": src.startswith(OLD)}
        kb = os.path.getsize(os.path.join(OUT, full)) // 1024
        print(f"{key:14} {im.width}x{im.height} full={kb}KB sizes={list(sizes)}")
    json.dump(meta, open(meta_path, "w"), indent=1)


if __name__ == "__main__":
    main(set(sys.argv[1:]) or None)
