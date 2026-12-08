"""Turn a Dezgo pencil image into a transparent PNG cropped to the drawing.
Usage: python3 make_transparent.py in.png out.png [margin_left margin_right margin_top margin_bottom]
Graphite lines become the alpha channel (dark grey ink), so the paper disappears and the image sits on a white page.
Raise a margin to chop off stray edge marks (vignette, a second pencil, a signature near the border).
"""
import sys
import numpy as np
from PIL import Image, ImageFilter

def make(src, out, ml=70, mr=70, mt=70, mb=70, gain=1.5, floor=0.10, blank=()):
    im = Image.open(src).convert("L"); a = np.array(im).astype(float)
    bg = np.array(im.resize((24, 24), Image.BILINEAR).resize(im.size, Image.BICUBIC)).astype(float)
    bg = np.maximum(bg, np.percentile(a, 75))            # flatten paper tone
    al = np.clip((1 - np.clip(a / bg, 0, 1) - floor) * gain, 0, 1)
    al[:, :ml] = 0; al[:, -mr:] = 0; al[:mt, :] = 0; al[-mb:, :] = 0
    for (x0, y0, x1, y1) in blank: al[y0:y1, x0:x1] = 0   # boxes to erase, e.g. a signature
    al = np.where(al < 0.10, 0, al); A = (al * 255).astype("uint8")
    rgba = np.zeros(a.shape + (4,), dtype="uint8"); rgba[..., 0] = 28; rgba[..., 1] = 26; rgba[..., 2] = 24; rgba[..., 3] = A
    img = Image.fromarray(rgba, "RGBA")
    bb = Image.fromarray(A).point(lambda v: 255 if v > 60 else 0).filter(ImageFilter.MaxFilter(11)).getbbox()
    p = 20; bb = (max(0, bb[0]-p), max(0, bb[1]-p), min(img.width, bb[2]+p), min(img.height, bb[3]+p))
    img.crop(bb).save(out); return img.crop(bb).size

if __name__ == "__main__":
    m = [int(x) for x in sys.argv[3:7]] if len(sys.argv) >= 7 else [70, 70, 70, 70]
    print(make(sys.argv[1], sys.argv[2], *m))
