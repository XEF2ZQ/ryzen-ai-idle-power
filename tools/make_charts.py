#!/usr/bin/env python3
"""Regenerates every SVG in docs/charts/ from the numbers in the report.

Run:  python tools/make_charts.py
No third-party packages. Every value below is copied from docs/original-report.md;
nothing here is measured by this script. Shapes marked "unmeasured" are drawn
to show structure only.
"""
import os
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "charts")
os.makedirs(OUT, exist_ok=True)

FONT = "Segoe UI, Helvetica Neue, Arial, sans-serif"
G16, PX13 = "#C0504D", "#4F81BD"          # laptop colours used in every chart
SAME, DIFF, OFF = "#5aa469", "#C0504D", "#e4e6ea"
INK, MUTE, GRID = "#262626", "#6b6b6b", "#dcdcdc"


class Svg:
    def __init__(self, w, h, white=True):
        self.w, self.h, self.p = w, h, []
        if white:
            self.p.append(f'<rect width="{w}" height="{h}" fill="#ffffff"/>')
            self.p.append(f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" fill="none" stroke="#c8c8c8"/>')

    def rect(self, x, y, w, h, fill="none", stroke=None, rx=0, op=None, sw=1, dash=None, extra=""):
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"'
        if stroke: s += f' stroke="{stroke}" stroke-width="{sw}"'
        if op is not None: s += f' fill-opacity="{op}"'
        if dash: s += f' stroke-dasharray="{dash}"'
        self.p.append(s + f" {extra}/>")

    def line(self, x1, y1, x2, y2, stroke=GRID, sw=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.p.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def text(self, x, y, s, size=12.5, fill=INK, anchor="start", weight="normal", ls=None):
        l = f' letter-spacing="{ls}"' if ls else ""
        self.p.append(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{fill}" '
                      f'text-anchor="{anchor}" font-weight="{weight}"{l}>{escape(str(s))}</text>')

    def raw(self, s): self.p.append(s)

    def title(self, t, sub):
        self.text(self.w / 2, 36, t, 21, INK, "middle")
        self.text(self.w / 2, 60, sub, 12.5, MUTE, "middle")

    def save(self, name):
        body = "\n".join(self.p)
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                    f'viewBox="0 0 {self.w} {self.h}">\n{body}\n</svg>\n')
        print("wrote", name)


def hatch_defs(s):
    s.raw('<defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
          '<rect width="6" height="6" fill="#ffffff"/><line x1="0" y1="0" x2="0" y2="6" stroke="#b9bec9" stroke-width="3"/>'
          '</pattern></defs>')


# --------------------------------------------------------------------------- 0 hero
def hero():
    s = Svg(1200, 430, white=False)
    s.raw('<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b0f17"/>'
          '<stop offset="0.62" stop-color="#161b2e"/><stop offset="1" stop-color="#4a1414"/></linearGradient>'
          '<linearGradient id="bar" x1="0" x2="1"><stop offset="0" stop-color="#C0504D"/>'
          '<stop offset="1" stop-color="#ff9a5c"/></linearGradient></defs>')
    s.raw('<rect width="1200" height="430" rx="18" fill="url(#bg)"/>')
    s.rect(56, 58, 6, 96, "url(#bar)", rx=3)
    s.text(80, 74, "ZEPHYRUS G16 GA605WI.316  ·  PROART PX13 HN7306WU.318  ·  STATIC FIRMWARE ANALYSIS", 13, "#8b98b5", weight="600", ls=1.5)
    s.raw(f'<text x="78" y="124" font-family="{FONT}" font-size="50"><tspan fill="#ffffff" font-weight="800">1.57 W</tspan>'
          f'<tspan fill="#c9d1e3" font-weight="300" dx="14">that will not go away</tspan></text>')
    s.text(80, 154, "Why a Ryzen AI 9 HX 370 laptop idles at 4.67 W package power while a Ryzen AI 9 365 laptop idles at 3.10 W", 17, "#c9d1e3")
    cards = [
        ("4.67 W", "#ff9a5c", "G16 idle package floor", "vs 3.10 W on the PX13", "owner-recalled HWiNFO minima"),
        ("+50.6%", "#ff9a5c", "G16 over PX13", "same gap reported at", "browsing and 1080p video"),
        ("7 / 7", "#5ee08a", "fabric power fields", "identical in both firmwares", "weakens the DF power-gating lead"),
        ("3 bytes", "#7fb2ff", "differ in the GPU path", "x8 D3Cold, dGPU _DSM A/B", "PX13 = 1, G16 = 0"),
    ]
    for i, (big, col, l1, l2, l3) in enumerate(cards):
        x = 56 + i * 276
        s.rect(x, 190, 256, 150, "#ffffff", "#ffffff", 12, op=0.06, extra='stroke-opacity="0.12"')
        s.text(x + 20, 248, big, 38 if len(big) > 7 else 44, col, weight="800")
        s.text(x + 20, 276, l1, 15, "#ffffff", weight="600")
        s.text(x + 20, 297, l2, 14, "#c9d1e3")
        s.text(x + 20, 323, l3, 12, "#8b98b5")
    s.text(56, 380, "No change is proven to recover any fraction of the gap. The PX13 was sold; its BIOS and logs are unavailable.", 13, "#8b98b5")
    s.text(56, 402, "Nothing was written to firmware, EC, drivers or power plans.", 13, "#8b98b5")
    s.save("0-hero.svg")


# --------------------------------------------------------------------------- 1 gap model
def gap_model():
    s = Svg(960, 560)
    hatch_defs(s)
    s.title("The gap, and what a persistent floor would predict",
            "Solid bars are the only two numeric observations. Hatched bars are unmeasured: drawn to show structure, not size")
    x0, scale = 250, 100  # px per watt
    for w in range(0, 6):
        x = x0 + w * scale
        s.line(x, 84, x, 360)
        s.text(x, 378, f"{w} W", 11, MUTE, "middle")
    # idle (measured)
    s.text(238, 112, "Screen-on idle", 12.5, INK, "end", "600")
    s.text(238, 127, "measured (recalled)", 10.5, MUTE, "end")
    s.rect(x0, 96, 3.10 * scale, 17, PX13)
    s.text(x0 + 3.10 * scale + 6, 109, "PX13  3.10 W", 11.5, INK, weight="600")
    s.rect(x0, 117, 3.10 * scale, 17, G16)
    s.rect(x0 + 3.10 * scale, 117, 1.57 * scale, 17, "#ff9a5c")
    s.text(x0 + 4.67 * scale + 6, 130, "G16  4.67 W", 11.5, INK, weight="600")
    s.text(x0 + 3.885 * scale, 129, "+1.57", 11, "#ffffff", "middle", "700")
    # predicted rows
    rows = [("Light browsing", 0.55), ("YouTube 1080p", 1.0)]
    y = 168
    for name, dw in rows:
        s.text(238, y + 16, name, 12.5, INK, "end", "600")
        s.text(238, y + 31, "unmeasured", 10.5, MUTE, "end")
        for k, (col, floor, lab) in enumerate([(PX13, 3.10, "PX13"), (G16, 4.67, "G16")]):
            yy = y + k * 21
            s.rect(x0, yy, floor * scale, 17, col)
            s.rect(x0 + floor * scale, yy, dw * scale, 17, "url(#h)", "#8b98b5", extra='stroke-dasharray="3 2"')
            s.text(x0 + (floor + dw) * scale + 6, yy + 13, f"{lab}: floor + Δ", 11, MUTE)
        s.line(x0 + 3.10 * scale, y + 17 + 2, x0 + 3.10 * scale, y + 21 - 1, "#ff9a5c", 2)
        y += 74
    s.text(x0, 336, "Prediction if the 1.57 W is a constant floor:  (G16 workload − G16 idle) − (PX13 workload − PX13 idle) = 0",
           11.5, MUTE)
    # equation panel
    s.rect(60, 400, 840, 134, "#f6f7f9", "#dfe2e8", 8)
    s.text(80, 428, "How to read a matched pair", 13, INK, weight="700")
    s.text(80, 452, "Δ(workload gap)   =  (G16_work − PX13_work)  −  (G16_idle − PX13_idle)", 13, INK)
    s.text(80, 474, "If both gaps are 1.57 W the difference is exactly 0.   A comparison of an idle minimum with a playback average cannot test this.", 12, MUTE)
    s.text(80, 494, "A constant sensor offset would mimic the same pattern, so a persistent gap supports a shared floor only after the offset is excluded.", 12, MUTE)
    s.text(80, 516, "A gap that grows with load points at rendering, memory traffic or scheduling instead.", 12, MUTE)
    s.save("1-gap-model.svg")


# --------------------------------------------------------------------------- 2 fabric matrix
def fabric():
    s = Svg(960, 650)
    s.title("Fabric power policy: identical in both firmwares",
            "Strix Point init path · the seven version-21 SMU table bytes and the initial feature bits")
    fields = [("0x104", "DfCstateConfigOverride", 0, 1, 1), ("0x105", "DfCstateMmStutterOptEn", 0, 1, 1),
              ("0x106", "DfCstateDceElptModeEn", 0, 0, 0), ("0x107", "DfCstatePwrGateEn", 0, 0, 0),
              ("0x108", "DfCstateFclkPwrDnEn", 0, 1, 1), ("0x109", "DfCstateSelfRefrEn", 0, 1, 1),
              ("0x10A", "DfCstateUclkPwrDnEn", 0, 1, 1)]
    cx = [420, 520, 620, 720]
    heads = ["template", "PX13 fixup", "G16 fixup", "match"]
    s.text(60, 100, "TABLE BYTE", 10.5, MUTE, weight="700", ls=1)
    s.text(150, 100, "FIRMWARE NAME", 10.5, MUTE, weight="700", ls=1)
    for x, h in zip(cx, heads):
        s.text(x + 36, 100, h, 11, INK, "middle", "600")
    for i, (off, name, t, p, g) in enumerate(fields):
        y = 112 + i * 34
        s.text(60, y + 21, off, 12, MUTE)
        s.text(150, y + 21, name, 12.5, INK)
        for x, v in zip(cx[:3], (t, p, g)):
            on = v == 1
            s.rect(x, y, 72, 28, "#e9f4ec" if on else OFF, "#5aa469" if on else "#cfd3da", 5, extra='')
            s.text(x + 36, y + 19, v, 14, "#2c6e3c" if on else "#7b8190", "middle", "700")
        s.rect(cx[3], y, 72, 28, "#e9f4ec", "#5aa469", 5)
        s.text(cx[3] + 36, y + 19, "=", 15, "#2c6e3c", "middle", "700")
    s.raw(f'<rect x="{cx[1]-4}" y="{112+3*34-3}" width="{cx[2]-cx[1]+80}" height="34" rx="7" fill="none" stroke="#C0504D" stroke-width="2"/>')
    s.text(cx[3] + 90, 112 + 3 * 34 + 20, "◂ gate stays 0", 11.5, "#C0504D", weight="600")
    # feature bits
    s.text(60, 392, "Initial SMU feature requests (bit index)", 14, INK, weight="700")
    bits = [(12, "FCLK DPM"), (13, "SOCCLK DPM"), (17, "DISP clk DPM"), (20, "GFX DPM"), (21, "DS GFXCLK"), (22, "DS SOCCLK"),
            (24, "LP disp clk"), (29, "DS FCLK"), (41, "Light DF"), (48, "DF C-states"), (53, "CC6"), (54, "DS UMC clk")]
    gx, gy, pitch = 150, 432, 64
    for k, (b, n) in enumerate(bits):
        x = gx + k * pitch
        s.text(x + 28, 424, b, 11.5, INK, "middle", "700")
        for r, lab in enumerate(("PX13", "G16")):
            on = b != 41
            s.rect(x, gy + r * 36, 56, 30, "#e9f4ec" if on else OFF, "#5aa469" if on else "#cfd3da", 5)
            s.text(x + 28, gy + r * 36 + 20, "set" if on else "clear", 11.5, "#2c6e3c" if on else "#7b8190", "middle", "600")
        s.raw(f'<text transform="translate({x+22},{gy+112}) rotate(-35)" font-family="{FONT}" font-size="10.5" fill="{MUTE}">{escape(n)}</text>')
    s.text(60, gy + 20, "PX13", 12, PX13, weight="700")
    s.text(60, gy + 56, "G16", 12, G16, weight="700")
    s.text(60, 610, "Bitmaps 0xEBFFF7FD / 0x1EF5F1F2 / 0x00000000 are the same on both. DS = deep sleep, DISP = display, LP = low power.", 11.5, MUTE)
    s.text(60, 630, "A set bit is a request, not residency. No dwell-time measurement exists for either machine.", 11.5, MUTE)
    s.save("2-fabric-matrix.svg")


# --------------------------------------------------------------------------- 3 config byte map
def config_map():
    s = Svg(960, 494)
    s.title("Setup stores: 2,373 bytes compared, 32 differ",
            "Each cell is 16 bytes · only offsets named in the report are placed · the other differing bytes are counted but not located here")
    stores = [("PmfSetupVar", 341, 0, {}, {}),
              ("AmdSetup", 1648, 17, {0x1A2: "Auto vs 30W"}, {0x25: "", 0x50: "", 0x134: ""}),
              ("AMD_PBS_SETUP", 384, 15, {0x32: "D3Cold x8", 0x51: "dGPU _DSM A", 0x52: "dGPU _DSM B"}, {})]
    cell, pitch, per = 9, 11, 56
    ys = {"PmfSetupVar": 92, "AmdSetup": 160, "AMD_PBS_SETUP": 272}
    for name, n, nd, diffs, same in stores:
        y = ys[name]
        s.text(60, y + 14, name, 13, INK, weight="700")
        s.text(60, y + 32, f"{n:,} bytes", 11, MUTE)
        s.text(60, y + 48, f"{nd} differ", 11.5, G16 if nd else "#2c6e3c", weight="700")
        cells = (n + 15) // 16
        hot = {o // 16 for o in diffs}
        cool = {o // 16 for o in same}
        for c in range(cells):
            x, yy = 190 + (c % per) * pitch, y + (c // per) * pitch
            fill = G16 if c in hot else ("#9db8d9" if c in cool else "#eceef2")
            s.rect(x, yy, cell, cell, fill, rx=1.5)
        rows = (cells + per - 1) // per
        labs = [(o, t) for o, t in diffs.items() if t]
        if len(labs) > 1:                       # list to the right of a short grid
            for k, (o, tx) in enumerate(labs):
                s.text(190 + cells * pitch + 24, y + 9 + k * 15, f"+0x{o:X}  {tx}", 11, G16, weight="600")
        else:
            for o, tx in labs:
                s.text(190 + (o // 16 % per) * pitch, y + rows * pitch + 14, f"+0x{o:X}  {tx}", 11, G16, weight="600")
    s.rect(60, 366, 10, 10, G16, rx=1.5); s.text(76, 376, "named offset that differs", 11, MUTE)
    s.rect(250, 366, 10, 10, "#9db8d9", rx=1.5); s.text(266, 376, "named offset, equal (global C-state +0x25, DF C-states +0x50, LPDDR power down +0x134)", 11, MUTE)
    # linked group
    s.rect(60, 396, 840, 76, "#f6f7f9", "#dfe2e8", 8)
    s.text(78, 418, "The graphics flags move together", 12.5, INK, weight="700")
    cols = [("AMD_PBS +0x32", "D3Cold, PCIe x8"), ("+0x51", "dGPU _DSM Fn A"), ("+0x52", "dGPU _DSM Fn B")]
    for i, (a, b) in enumerate(cols):
        x = 78 + i * 180
        s.text(x, 440, a, 11, MUTE); s.text(x, 456, b, 11, MUTE)
        s.rect(x + 100, 428, 28, 28, PX13, rx=4); s.text(x + 114, 447, "1", 13, "#fff", "middle", "700")
        s.rect(x + 132, 428, 28, 28, G16, rx=4); s.text(x + 146, 447, "0", 13, "#fff", "middle", "700")
    s.text(640, 440, "blue = PX13, red = G16", 11, MUTE)
    s.text(640, 456, "one handler writes 0x0101 at +0x51", 11, MUTE)
    s.save("3-config-bytemap.svg")


# --------------------------------------------------------------------------- 4 ranking
def ranking():
    s = Svg(960, 500)
    s.title("Investigation priority, not watts",
            "Ordinal scale from the consolidated report · no entry has a measured wattage contribution")
    items = [("PCIe and discrete-GPU power state", 5, "PX13 enables 3 linked bytes the G16 clears; both have shutdown logic"),
             ("Display engine, memory controller, fabric residency", 5, "same init and LPDDR Auto; actual dwell unknown"),
             ("Peripheral wakeups, broken deep sleep", 4, "Logitech 046D:C534 in D0, WLAN WLD3 = 0x55, polling"),
             ("SMU / CCX firmware, internal voltage logic", 4, "different subprograms and microcode, direction unknown"),
             ("Silicon variation, enabled resources", 3, "12 vs 10 cores, 16 vs 12 GPU CUs; no per-domain data"),
             ("Windows power policy differences", 3, "DC min 15 → 25 %, EPP 100 → 90, boost 2 → 0 changed between captures"),
             ("Supply slew-rate index (2 of 552 bytes)", 1, "transition setting, no evidence of a static voltage floor")]
    x0 = 430
    for lvl in range(1, 6):
        x = x0 + (lvl - 1) * 70
        s.line(x, 82, x, 82 + 7 * 52 + 6)
    for i, (n, v, why) in enumerate(items):
        y = 90 + i * 52
        s.text(418, y + 14, f"{i+1}.  {n}", 12.5, INK, "end", "600")
        s.text(418, y + 30, why, 10, MUTE, "end")
        for k in range(5):
            s.rect(x0 + k * 70 + 4, y + 2, 62, 28, G16 if k < v else OFF, rx=5, op=(0.35 + 0.13 * k) if k < v else None)
    for k, lab in enumerate(["low", "", "medium", "", "very high"]):
        s.text(x0 + k * 70 + 35, 82 + 7 * 52 + 22, lab, 11, MUTE, "middle")
    s.save("4-suspect-ranking.svg")


# --------------------------------------------------------------------------- 5 firmware mosaic
def firmware():
    s = Svg(960, 560)
    s.title("Where the two firmware images differ",
            "Embedded power payloads by version · 80 ACPI templates by byte-identity")
    rows = [("SMU subprogram 0", "B.5D.B.0", "B.5D.4.0", False), ("SMU subprogram 1", "B.65.C.0", "B.65.4.0", False),
            ("CCX init + PM 0", "B.5D.B.0", "B.5D.4.0", False), ("CCX init + PM 1", "B.65.C.0", "B.65.4.0", False),
            ("Microcode patch 0", "B.20.40.32", "B.20.40.1B", False), ("Microcode patch 1", "B.60.0.32", "B.60.0.E", False),
            ("USB-C DP", "3.77.72.93", "3.77.72.93", True), ("USB SS", "3.73.94.20", "3.73.94.20", True),
            ("USB4", "3.91.47.47", "3.91.47.47", True)]
    s.text(240, 96, "G16 · 316", 11.5, G16, "middle", "700")
    s.text(340, 96, "PX13 · 318", 11.5, PX13, "middle", "700")
    s.text(420, 96, "hash", 11.5, INK, "middle", "700")
    for i, (n, g, p, same) in enumerate(rows):
        y = 106 + i * 36
        s.text(60, y + 20, n, 12.5, INK)
        s.rect(190, y, 100, 28, "#fbeeee" if not same else "#e9f4ec", "#cfd3da", 5)
        s.text(240, y + 19, g, 12, INK, "middle")
        s.rect(290, y, 100, 28, "#eaf0f8" if not same else "#e9f4ec", "#cfd3da", 5)
        s.text(340, y + 19, p, 12, INK, "middle")
        s.rect(400, y, 40, 28, SAME if same else DIFF, rx=5)
        s.text(420, y + 19, "=" if same else "≠", 15, "#fff", "middle", "700")
    s.text(60, 450, "Version strings come from the parser. They are not an ordering of firmware quality.", 11.5, MUTE)
    s.text(60, 468, "Which SMU subprogram is actually running on either machine is unconfirmed.", 11.5, MUTE)
    # ACPI mosaic 80 cells
    s.text(520, 100, "PX13 ACPI templates (80)", 13, INK, weight="700")
    s.text(520, 118, "54 have a byte-identical copy in the G16 capsule · 26 do not", 11.5, MUTE)
    for i in range(80):
        x, y = 520 + (i % 10) * 38, 134 + (i // 10) * 38
        same = i < 54
        s.rect(x, y, 32, 32, SAME if same else DIFF, rx=5, op=0.9)
    s.rect(520, 458, 12, 12, SAME, rx=2); s.text(538, 468, "identical (54)", 11, MUTE)
    s.rect(650, 458, 12, 12, DIFF, rx=2); s.text(668, 468, "different (26)", 11, MUTE)
    s.text(520, 490, "Cell order is arbitrary. The 26 include the main DSDT, graphics,", 11, MUTE)
    s.text(520, 506, "WLAN and some NVMe policy. A different checksum or layout", 11, MUTE)
    s.text(520, 522, "alone does not prove a functional change.", 11, MUTE)
    s.save("5-firmware-mosaic.svg")


# --------------------------------------------------------------------------- 6 hypothesis x test
def hypo_matrix():
    s = Svg(960, 470)
    s.title("Which G16 experiment can separate which explanation",
            "● primary discriminator   ○ partial   (mapping of the report's three tests plus the WLAN trial)")
    cols = ["Logger + receiver\nA/A, then removed", "Eco vs Hybrid\n60 Hz, internal panel", "Static vs low-motion\nscene, fixed route", "Wi-Fi off\nvs associated idle"]
    rows = [("PCIe / dGPU link kept active", [0, 2, 0, 0]),
            ("Display scanout limits memory sleep", [0, 1, 2, 0]),
            ("Recurring wakeups (USB, WLAN, polling)", [2, 0, 0, 2]),
            ("Observer effect of the logger itself", [2, 0, 0, 0]),
            ("Sensor offset (not a real gap)", [1, 1, 1, 1])]
    x0, cw = 330, 140
    for j, c in enumerate(cols):
        a, b = c.split("\n")
        s.text(x0 + j * cw + cw / 2, 96, a, 11.5, INK, "middle", "600")
        s.text(x0 + j * cw + cw / 2, 112, b, 10.5, MUTE, "middle")
    for i, (n, v) in enumerate(rows):
        y = 128 + i * 52
        s.text(318, y + 28, n, 12.5, INK, "end", "600")
        for j, k in enumerate(v):
            s.rect(x0 + j * cw + 6, y + 4, cw - 12, 40, "#f6f7f9", "#e1e4ea", 6)
            if k == 2:
                s.raw(f'<circle cx="{x0+j*cw+cw/2}" cy="{y+24}" r="10" fill="{G16}"/>')
            elif k == 1:
                s.raw(f'<circle cx="{x0+j*cw+cw/2}" cy="{y+24}" r="9" fill="none" stroke="{G16}" stroke-width="2.5"/>')
    s.text(60, 420, "A battery-only change moves whole-system watts, which would not by itself explain the package reading.", 11.5, MUTE)
    s.text(60, 440, "Every column is run as paired A–B–B–A windows with a logger-only control; see the protocol diagram.", 11.5, MUTE)
    s.save("6-hypothesis-matrix.svg")


# --------------------------------------------------------------------------- 7 protocol
def protocol():
    s = Svg(960, 400)
    s.title("Measurement protocol", "A–B–B–A, five-minute windows, ten minutes settling, replicated on a second boot")
    x = 60
    parts = [("settle", 10, "#cfd3da"), ("A", 5, PX13), ("B", 5, G16), ("B", 5, G16), ("A", 5, PX13)]
    unit = 26
    for lab, m, col in parts:
        s.rect(x, 100, m * unit - 3, 52, col, rx=6, op=0.9 if lab != "settle" else 1)
        s.text(x + (m * unit - 3) / 2, 123, lab, 15, "#ffffff" if lab != "settle" else INK, "middle", "700")
        s.text(x + (m * unit - 3) / 2, 141, f"{m} min", 11, "#ffffff" if lab != "settle" else INK, "middle")
        x += m * unit
    s.text(60, 182, "A = baseline condition · B = change under test · same screen-on state, brightness, 60 Hz, charge range and thermals", 11.5, MUTE)
    s.rect(60, 210, 840, 52, "#f6f7f9", "#dfe2e8", 8)
    s.text(78, 232, "Control first:", 12.5, INK, weight="700")
    s.text(170, 232, "logger-only A/A run gives the noise floor. A change counts only if the paired difference exceeds it.", 12.5, MUTE)
    s.text(78, 252, "Report:", 12.5, INK, weight="700")
    s.text(170, 252, "time-weighted watts · median · P10 / P90 · minimum · missing fraction · logger-only variation", 12.5, MUTE)
    s.text(60, 296, "Run battery and AC as separate experiments.  Keep the screen awake.  Exclude transitions by one rule for every run.", 12, MUTE)
    s.text(60, 316, "Record package watts and independent battery discharge together.  Keep actual wake events in the analysis.", 12, MUTE)
    s.text(60, 336, "Do not add overlapping savings.  No setting was changed in this investigation.", 12, MUTE)
    s.save("7-protocol.svg")


# --------------------------------------------------------------------------- 8 evidence waffle
def waffle():
    s = Svg(960, 470)
    s.title("How much of the audit is actually established?",
            "205 original questions per firmware · one cell = one question · filled in category order")
    def grid(y, label, segs):
        s.text(60, y, label, 13, INK, weight="700")
        i = 0
        for name, n, col in segs:
            for _ in range(n):
                x, yy = 60 + (i % 41) * 17.5, y + 14 + (i // 41) * 17.5
                s.rect(x, yy, 14, 14, col, rx=2)
                i += 1
        lx = 60
        for name, n, col in segs:
            s.rect(lx, y + 14 + 5 * 17.5 + 8, 11, 11, col, rx=2)
            t = f"{name} ({n})"
            s.text(lx + 16, y + 14 + 5 * 17.5 + 18, t, 11, MUTE)
            lx += 22 + len(t) * 5.6
    grid(92, "PX13 · HN7306WU.318 ledger", [("partial static evidence", 42, "#4F81BD"), ("SKU references", 3, "#8064A2"),
                                         ("historical observation", 1, "#e0a030"), ("unresolved", 159, OFF)])
    grid(262, "G16 · GA605WI.316 ledger", [("local observations", 62, "#4F81BD"), ("inferences", 8, "#8064A2"),
                                         ("public-reference leads", 5, "#e0a030"), ("no specific evidence", 130, OFF)])
    s.text(60, 440, "A row can cover only part of a compound item. No row is a verified watt saving. Counts are copied from the two reports.", 11, MUTE)
    s.save("8-evidence-ledger.svg")


if __name__ == "__main__":
    hero(); gap_model(); fabric(); config_map(); ranking(); firmware(); hypo_matrix(); protocol(); waffle()
