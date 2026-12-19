import os

ENTRY = """Cold Lavender, Warm Vanilla - an original Libre-inspired 30.0 g bottle (not Libre's formula).
Weigh on a 0.1 g kitchen scale, straight into the bottle, in this order:
Base 1.8 g: musk 0.5 g, vanilla 0.6 g, cedar 0.4 g, ambergris accord 0.3 g.
Heart 2.4 g: lavender 0.9 g, orange blossom 0.9 g, jasmine 0.6 g.
Top 1.8 g: lavender 0.5 g, mandarin 0.6 g, blackcurrant 0.3 g, petitgrain 0.4 g.
Perfumer's alcohol 24.0 g. Total 30.0 g.
Twist: lavender twice - cool and green on top, floral in the heart - over warm vanilla-musk.
Cap and swirl 30 seconds. Rest in a dark cupboard 14 days, shaking 10 seconds daily for the first week, then leave it alone 2 days.
Patch test: dab a little inside one elbow, wait 24 hours; use only if there is no itching or redness.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write atomically via a sibling temp file so a judge never reads a
    # half-written recipe card if the process is interrupted mid-write.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
