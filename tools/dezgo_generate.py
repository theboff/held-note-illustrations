"""Generate one chapter illustration with Dezgo (SDXL, pencil style).
Usage: DZ=<api key> python3 dezgo_generate.py <name> "<subject>" <seed>
The API key is NOT stored in this repo. Output: <name>.png (1024x1024, paper background).
"""
import json, os, sys, subprocess

STYLE = ("Monochrome graphite pencil sketch of a single object, grey pencil only, loose visible pencil strokes, "
         "light construction lines, sketchy hatching, varying pencil pressure, technical sketchbook drawing, "
         "the object alone in the middle of an empty white page, plain white background")
NEG = ("colour, gold, yellow, orange, text, letters, numbers, border, frame, grid, graph paper, ruled lines, paper edge, "
       "people, hands, face, landscape, sky, background scene, multiple objects, signature, watermark, logo, photograph, "
       "3d render, painting, engraving, blur")
MODEL = "sdxl_1024px"          # endpoint: https://api.dezgo.com/text2image_sdxl  (about $0.0075 per image)

def gen(name, subject, seed, w=1024, h=1024):
    body = json.dumps({"prompt": f"{STYLE}, {subject}", "negative_prompt": NEG,
                       "model": MODEL, "width": w, "height": h, "seed": seed})
    r = subprocess.run(["curl", "-sS", "-H", "X-Dezgo-Key: " + os.environ["DZ"], "-H", "Content-Type: application/json",
                        "-d", body, "https://api.dezgo.com/text2image_sdxl", "-o", f"{name}.tmp", "-w", "%{http_code}"],
                       capture_output=True, text=True)
    if r.stdout.strip() == "200":
        os.rename(f"{name}.tmp", f"{name}.png")
    else:
        print(open(f"{name}.tmp").read())   # e.g. HTTP 499 happens occasionally: just try another seed
    print(name, r.stdout.strip())

if __name__ == "__main__":
    gen(sys.argv[1], sys.argv[2], int(sys.argv[3]))
