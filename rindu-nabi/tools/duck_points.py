"""Music ducking points from the VO phrase windows (film time). Prints the data-automation JSON.
Ducked level 0.28 (about -11 dB; was 0.38 up to v3) while the voice speaks; back to 1.0 in gaps of 1.3 s or more."""
import json
SPEECH = [(0.45, 1.4), (2.15, 4.4), (4.9, 6.55), (8.5, 9.88), (11.0, 15.95), (16.3, 17.4),
          (18.95, 19.9), (20.7, 22.5),            # take 1
          (23.35, 24.1), (25.2, 25.88)]          # take 2 (replacement ending)
D, FULL = 0.28, 1.0
pts = [(0.0, D)]
for i, (s, e) in enumerate(SPEECH):
    nxt = SPEECH[i + 1][0] if i + 1 < len(SPEECH) else 30.0
    if i > 0:
        prev_e = SPEECH[i - 1][1]
        if s - prev_e >= 1.3:
            pts += [(round(s - 0.35, 2), FULL), (round(s - 0.05, 2), D)]
    if nxt - e >= 1.3:
        pts += [(round(e + 0.2, 2), D), (round(e + 0.8, 2), FULL)]
pts.append((30.0, FULL))
print(json.dumps({"version": 1, "lanes": [{"target": "volume", "points": [{"t": t, "v": v} for t, v in pts]}]}))
