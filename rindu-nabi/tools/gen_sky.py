"""Generates compositions/sky.html: the code-drawn night world behind every scene.

Layers (each moves at its own parallax factor when the virtual camera tilts):
  grad  (0.70)  sky gradient, navy to a warm horizon
  stars (0.50)  seeded star field (deterministic, seed 1447)
  moon  (0.25)  crescent moon
  far   (0.90)  far dune ridge
  ground(1.00)  horizon glow + near dunes
Camera offset `off` = world y at the top of the frame. Run: python3 tools/gen_sky.py
"""
import math, pathlib

W, H = 1080, 1920
rng_state = 1447


def rnd():  # mulberry32, deterministic
    global rng_state
    rng_state = (rng_state + 0x6D2B79F5) & 0xFFFFFFFF
    t = rng_state
    t = ((t ^ (t >> 15)) * (t | 1)) & 0xFFFFFFFF
    t ^= (t + (((t ^ (t >> 7)) * (t | 61)) & 0xFFFFFFFF)) & 0xFFFFFFFF
    return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296


stars = []
for i in range(320):
    x = rnd() * W
    y = (rnd() ** 1.35) * 2500  # denser near the top
    r = 0.7 + rnd() ** 3 * 2.2
    o = 0.25 + rnd() * 0.75
    stars.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="#fff6e0" opacity="{o:.2f}"/>')
bright = []
for i in range(14):
    x = 60 + rnd() * (W - 120)
    y = 40 + (rnd() ** 1.2) * 1900
    bright.append(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="url(#starGlow)"/>'
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="#fffaf0"/>'
    )


def dune(base, amp, seed_off, n=7):
    pts = []
    for k in range(n + 1):
        x = -60 + k * (W + 120) / n
        y = base - amp * (0.55 + 0.45 * math.sin(k * 1.7 + seed_off)) * (0.6 + 0.4 * rnd())
        pts.append((x, y))
    d = f"M -60 3000 L {pts[0][0]:.0f} {pts[0][1]:.0f} "
    for i in range(1, len(pts)):
        (x0, y0), (x1, y1) = pts[i - 1], pts[i]
        cx = (x0 + x1) / 2
        d += f"Q {x0 + (x1 - x0) * 0.5:.0f} {min(y0, y1) - amp * 0.25:.0f} {x1:.0f} {y1:.0f} "
    d += "L 1140 3000 Z"
    return d


far = dune(2380, 120, 0.4)
mid = dune(2470, 90, 2.1)
near = dune(2600, 70, 4.0)

html = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #040817; }}
    #sky-cam {{ position: absolute; inset: 0; transform-origin: 540px 960px; }}
    .sky-layer {{ position: absolute; left: 0; top: 0; width: 1080px; }}
    #sky-grad {{ height: 2700px;
      background: linear-gradient(180deg, #040817 0%, #081230 30%, #0e1a40 55%, #1c1d47 74%, #3a2a50 88%, #6a4252 97%, #7a4a4c 100%); }}
    #sky-stars, #sky-moon, #sky-far, #sky-ground {{ height: 3000px; }}
    #sky-dim {{ position: absolute; inset: 0; background: #02040c; opacity: 0; }}
    #sky-vignette {{ position: absolute; inset: 0;
      background: radial-gradient(ellipse 80% 60% at 50% 45%, rgba(0,0,0,0) 55%, rgba(1,3,10,0.55) 100%); }}
  </style>
  <div id="root" data-composition-id="sky" data-width="1080" data-height="1920">
    <div id="sky-cam" data-layout-allow-overflow>
      <div id="sky-grad" class="sky-layer"></div>
      <svg id="sky-stars" class="sky-layer" viewBox="0 0 1080 3000" width="1080" height="3000">
        <defs>
          <radialGradient id="starGlow"><stop offset="0" stop-color="#fff3d6" stop-opacity="0.55"/><stop offset="1" stop-color="#fff3d6" stop-opacity="0"/></radialGradient>
        </defs>
        {''.join(stars)}
        {''.join(bright)}
      </svg>
      <svg id="sky-moon" class="sky-layer" viewBox="0 0 1080 3000" width="1080" height="3000">
        <defs>
          <radialGradient id="moonGlow"><stop offset="0" stop-color="#f6e3b0" stop-opacity="0.35"/><stop offset="0.45" stop-color="#f6e3b0" stop-opacity="0.08"/><stop offset="1" stop-color="#f6e3b0" stop-opacity="0"/></radialGradient>
          <mask id="moonCut"><rect x="0" y="0" width="1080" height="3000" fill="#fff"/><circle cx="888" cy="282" r="54" fill="#000"/></mask>
        </defs>
        <circle id="sky-moon-glow" cx="860" cy="300" r="190" fill="url(#moonGlow)"/>
        <circle cx="860" cy="300" r="58" fill="#f4e2b2" mask="url(#moonCut)"/>
      </svg>
      <svg id="sky-far" class="sky-layer" viewBox="0 0 1080 3000" width="1080" height="3000">
        <defs>
          <radialGradient id="horizonGlow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#f0b679" stop-opacity="0.9"/><stop offset="0.5" stop-color="#c47a5e" stop-opacity="0.35"/><stop offset="1" stop-color="#c47a5e" stop-opacity="0"/></radialGradient>
        </defs>
        <ellipse id="sky-horizon-glow" cx="540" cy="2330" rx="900" ry="380" fill="url(#horizonGlow)" opacity="0.15"/>
        <path d="{far}" fill="#1a1838"/>
      </svg>
      <svg id="sky-ground" class="sky-layer" viewBox="0 0 1080 3000" width="1080" height="3000">
        <defs>
          <linearGradient id="duneMid" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2c45"/><stop offset="0.25" stop-color="#1a1530"/><stop offset="1" stop-color="#0b0a1c"/></linearGradient>
          <linearGradient id="duneNear" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3443"/><stop offset="0.2" stop-color="#1c1426"/><stop offset="1" stop-color="#070611"/></linearGradient>
        </defs>
        <path d="{mid}" fill="url(#duneMid)"/>
        <path d="{near}" fill="url(#duneNear)"/>
      </svg>
    </div>
    <div id="sky-dim"></div>
    <div id="sky-vignette"></div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      const layers = [["#sky-grad", 0.7], ["#sky-stars", 0.5], ["#sky-moon", 0.25], ["#sky-far", 0.9], ["#sky-ground", 1.0]];
      // Virtual camera: off = world y at the frame's top edge.
      function camSet(off, at) {{ layers.forEach(([s, f]) => tl.set(s, {{ y: -off * f }}, at)); }}
      function camTo(off, at, dur, ease) {{ layers.forEach(([s, f]) => tl.to(s, {{ y: -off * f, duration: dur, ease }}, at)); }}
      camSet(200, 0);
      tl.set("#sky-cam", {{ scale: 1 }}, 0);
      // S1 hook: gentle push.
      tl.to("#sky-cam", {{ scale: 1.05, duration: 4.75, ease: "power1.inOut" }}, 0);
      // S2 -> S3: content whips up, camera tilts down a little with it.
      camTo(300, 8.12, 0.36, "power3.inOut");
      // S4 "rindu yang tidak bertepi ... paling dalam": slow push and focus.
      tl.to("#sky-cam", {{ scale: 1.1, duration: 5.3, ease: "power1.inOut" }}, 10.85);
      tl.to("#sky-dim", {{ opacity: 0.3, duration: 1.1, ease: "power2.inOut" }}, 14.9);
      // S5 "Kelak": tilt down to the horizon, dawn glow rises.
      camTo(700, 16.15, 2.6, "power2.inOut");
      tl.to("#sky-cam", {{ scale: 1.0, duration: 2.6, ease: "power2.inOut" }}, 16.15);
      tl.to("#sky-dim", {{ opacity: 0, duration: 1.2, ease: "power2.inOut" }}, 16.15);
      tl.to("#sky-horizon-glow", {{ opacity: 0.6, duration: 2.2, ease: "power2.inOut" }}, 16.4);
      // S6 "Di dunia": down to the dunes; then the camera tilts up to the sky before "di akhirat" (take 2 timing).
      camTo(1080, 23.0, 0.45, "power3.inOut");
      camTo(820, 24.3, 1.0, "power2.inOut");
      tl.to("#sky-horizon-glow", {{ opacity: 0.35, duration: 1.0, ease: "power2.inOut" }}, 24.3);
      // End card: settle, then dead still.
      tl.to("#sky-cam", {{ scale: 1.03, duration: 2.0, ease: "power2.inOut" }}, 27.0);
      tl.set({{}}, {{}}, 30);
      window.__timelines["sky"] = tl;
    }})();
  </script>
</template>
"""
pathlib.Path(__file__).resolve().parent.parent.joinpath("compositions/sky.html").write_text(html)
print("wrote compositions/sky.html", len(stars), "stars")
