# Edit decision list for "3 Peringkat Musibah". All times in SOURCE seconds.
# Pauses: quiet spans (< -38 dB on the cleaned voice, >= 0.7 s) are shortened to 2*KEEP seconds.
# Removed by request (avoid factual dispute about the battle site): "Di tempat peperangan Badar" (4.32-6.66, after the "-kat" of Malaikat at 4.12-4.23; with the pause after it)
# and "Dan di sini berlakunya peperangan Badar" (73.36-76.44).
START, END, KEEP = 0.38, 98.85, 0.18
PAUSES = [(7.98, 9.16), (17.76, 19.02), (21.90, 22.78), (27.02, 27.90), (33.24, 34.06),
          (48.96, 49.96), (54.54, 55.26), (66.44, 67.20), (77.98, 79.26), (93.44, 94.16), (95.94, 96.84)]
REMOVE = [(s + KEEP, e - KEEP) for s, e in PAUSES] + [(4.32, 6.66), (73.36, 76.44)]
REMOVE.sort()

def segments():
    """[(edit_start, src_start, duration)]"""
    out, t, cur = [], 0.0, START
    for rs, re_ in REMOVE:
        out.append((round(t, 3), cur, round(rs - cur, 3))); t += rs - cur; cur = re_
    out.append((round(t, 3), cur, round(END - cur, 3)))
    return out

SEGS = segments()
TOTAL = round(sum(d for _, _, d in SEGS), 3)

def e(src):
    """source time -> edit time (a time inside a removed span snaps to the cut)."""
    for es, ss, d in SEGS:
        if src < ss: return es
        if src <= ss + d: return round(es + src - ss, 3)
    return TOTAL

if __name__ == "__main__":
    for es, ss, d in SEGS: print(f"edit {es:6.2f}-{es+d:6.2f}  <- src {ss:6.2f}-{ss+d:6.2f}")
    print("TOTAL", TOTAL)
