"""Recreate comparison.svg from the LS9001 CH1 capture and TX1826 timing notes.
Run with Python 3.9 or later. The lower trace is a logic diagram.
"""
from csv import DictReader
from pathlib import Path
from statistics import mean, median

HERE = Path(__file__).resolve().parent
with (HERE / "ls9001-ch1.csv").open(encoding="ascii") as f:
    samples = [(float(r["time_s"]) * 1e9, float(r["volts"])) for r in DictReader(f)]
rises = [i for i in range(1, len(samples)) if samples[i-1][1] <= 2 < samples[i][1]]
widths, periods, bits = [], [], ""
for a, b in zip(rises, rises[1:]):
    fall = next(i for i in range(a+1, b) if samples[i][1] <= 2)
    widths.append(samples[fall][0] - samples[a][0])
    periods.append(samples[b][0] - samples[a][0])
    bits += "1" if widths[-1] > periods[-1]/2 else "0"
assert len(bits) == 74 and bits[20:24] == "0100"
print(len(bits), "periods, mean %.3f ns" % mean(periods))
for bit in "01":
    print("HIGH for", bit, "median %.1f ns" % median(w for w, b in zip(widths, bits) if b == bit))
print(bits)
print("12-bit groups from index 9:", " ".join(f"{int(bits[i:i+12], 2):03X}" for i in range(9, len(bits)-11, 12)))

# Same horizontal scale for both traces. Vertical scales are independent.
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 612" width="1200" height="612">
<title>LS9001 실측 파형과 TX1826 논리 파형 비교</title>
<rect width="1200" height="612" fill="#0e222c" rx="18"/>
<g font-family="Noto Sans KR,Malgun Gothic,sans-serif" fill="#e6f4fa" font-size="22">''']


def label(x, y, value, size=22, color="#e6f4fa", align="start"):
    svg.append(f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{align}" font-size="{size}">{value}</text>')


def line(x1, y1, x2, y2, color="#345461"):
    svg.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}"/>')


def x(ns):
    return round(121 + ns * .33, 2)


label(48, 52, "LS9001   /   GDS-1052-U  ·  CH1", 28)
label(1150, 52, "2026.08.14    실측 CSV   ·   평균 528 ns", 22, "#80d5ff", "end")
label(48, 318, "TX1826   /   ESP32  ·  GPIO27", 28)
label(1150, 318, "2026.09.10    시간 기록으로 재구성   ·   720 ns", 22, "#74efd5", "end")
for y in [216, 480]:
    for n in range(0, 3001, 250):
        line(x(n), y-100, x(n), y+17)
        if n % 500 == 0:
            label(x(n), y+44, f"{n/1000:g}", 18, "#b3c6cf", "middle")
    line(x(0), y, x(3000), y)
    line(x(0), y-80, x(3000), y-80)
    label(1175, y+44, "µs", 18, "#b3c6cf", "end")
for h, v in [(216, "0 V"), (136, "4 V"), (480, "LOW"), (400, "HIGH")]:
    label(99, h+6, v, 18, "#b3c6cf", "end")
start = samples[rises[20]][0]
path = " ".join(f"{x(t-start)},{216-20*v:.1f}" for t,v in samples[rises[20]-1:rises[24]])
svg.append(f'<polyline fill="none" stroke="#80d5ff" stroke-width="3" points="{path}"/>')
d = f"M{x(0)} 480"
for i, bit in enumerate("0100"):
    mid = (samples[rises[20+i]][0] + samples[rises[21+i]][0]) / 2 - start
    label(x(mid), 100, bit, 27, "#80d5ff", "middle")
    label(x(i*720+360), 367, bit, 27, "#74efd5", "middle")
    d += f' V400 H{x(i*720+(240 if bit=="0" else 480))} V480 H{x(i*720+720)}'
svg.append(f'<path fill="none" stroke="#74efd5" stroke-width="4" d="{d}"/>')
label(48, 579, "같은 네 비트  0 1 0 0   ·   가로축은 시간, 위쪽 세로축은 전압, 아래쪽은 논리 상태", 21, "#b3c6cf")
svg.append("</g></svg>")
(HERE / "comparison.svg").write_bytes(("\n".join(svg) + "\n").encode("utf-8"))
