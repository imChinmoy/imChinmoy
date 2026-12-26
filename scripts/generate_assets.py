#!/usr/bin/env python3
"""
Generate Apple-inspired mild-claymorphism SVG anchors for imChinmoy's
GitHub Profile README.

Palette:
  - Obsidian / deep graphite base (#0B0B0E / #131317)
  - Cool silver / ice-white primary text (#FAFAFA / #D4D4D8)
  - Whisper-subtle Spider-Man accents: muted crimson (#C83232) & steel blue (#4E7EB3)
  - Mild claymorphism: soft beveled dark squircles, crisp top-edge specular rim,
    recessed inner wells, subtle diffused drop shadows

Edit data below and re-run:
    python3 scripts/generate_assets.py
"""

from __future__ import annotations

import html
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets"

C = {
    "canvas": "#0B0B0E",
    "clay_top": "#1A1A1F",
    "clay_bot": "#101014",
    "well": "#0A0A0D",
    "border": "#2A2A31",
    "rim": "#FFFFFF",
    "ice": "#FAFAFA",
    "silver": "#E4E4E7",
    "sec": "#A1A1AA",
    "muted": "#71717A",
    "dim": "#52525B",
    "red": "#C83232",
    "red_soft": "#DC5656",
    "blue": "#4E7EB3",
    "blue_soft": "#79A6D4",
}

FONT_SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "'Fira Code', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def web_whisper(cx: float, cy: float, radius: float, start_deg: float, end_deg: float, spokes: int = 7, rings: int = 5, opacity: float = 0.065) -> str:
    parts = [f'<g fill="none" stroke="#FAFAFA" stroke-opacity="{opacity}" stroke-width="0.9">']
    angles = [math.radians(start_deg + (end_deg - start_deg) * i / (spokes - 1)) for i in range(spokes)]
    for a in angles:
        parts.append(
            f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{cx + math.cos(a) * radius:.1f}" y2="{cy + math.sin(a) * radius:.1f}"/>'
        )
    for r_i in range(1, rings + 1):
        rr = radius * (r_i / rings)
        sag = 0.89
        d = []
        for i in range(len(angles) - 1):
            a1, a2 = angles[i], angles[i + 1]
            am = (a1 + a2) / 2
            x1, y1 = cx + math.cos(a1) * rr, cy + math.sin(a1) * rr
            x2, y2 = cx + math.cos(a2) * rr, cy + math.sin(a2) * rr
            qx, qy = cx + math.cos(am) * rr * sag, cy + math.sin(am) * rr * sag
            if i == 0:
                d.append(f"M {x1:.1f} {y1:.1f}")
            d.append(f"Q {qx:.1f} {qy:.1f} {x2:.1f} {y2:.1f}")
        parts.append(f'<path d="{" ".join(d)}"/>')
    parts.append("</g>")
    return "\n".join(parts)


def sculpted_spider_mark(cx: float, cy: float, scale: float = 0.56) -> str:
    """Minimalist sculpted metallic/titanium spider pin mark (refined, Apple-hardware style)."""
    return f"""<g transform="translate({cx},{cy}) scale({scale})">
  <!-- Subtle shadow underneath -->
  <g transform="translate(0, 3)" opacity="0.45" fill="none" stroke="#000000" stroke-width="5.2" stroke-linecap="round" stroke-linejoin="round">
    <path d="M-8,-6 L-22,-18 L-31,-40"/>
    <path d="M8,-6 L22,-18 L31,-40"/>
    <path d="M-11,-1 L-30,-10 L-44,-24"/>
    <path d="M11,-1 L30,-10 L44,-24"/>
    <path d="M-10,7 L-28,17 L-39,38"/>
    <path d="M10,7 L28,17 L39,38"/>
    <path d="M-7,13 L-18,28 L-23,49"/>
    <path d="M7,13 L18,28 L23,49"/>
  </g>
  <!-- Brushed titanium legs -->
  <g fill="none" stroke="url(#spider-metal)" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round">
    <path d="M-8,-6 L-22,-18 L-31,-40"/>
    <path d="M8,-6 L22,-18 L31,-40"/>
    <path d="M-11,-1 L-30,-10 L-44,-24"/>
    <path d="M11,-1 L30,-10 L44,-24"/>
    <path d="M-10,7 L-28,17 L-39,38"/>
    <path d="M10,7 L28,17 L39,38"/>
    <path d="M-7,13 L-18,28 L-23,49"/>
    <path d="M7,13 L18,28 L23,49"/>
  </g>
  <!-- Sculpted body: brushed metal + subtle oxblood center bevel -->
  <polygon points="0,-18 8,-8 5,2 -5,2 -8,-8" fill="url(#spider-metal)"/>
  <polygon points="0,1 12,13 0,34 -12,13" fill="url(#spider-core)"/>
  <polygon points="0,6 5,13 0,25 -5,13" fill="#0B0B0E" opacity="0.28"/>
  <!-- Crisp top specular catchlight -->
  <polyline points="-7,-8 0,-17 7,-8" fill="none" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="1"/>
</g>"""


def build_header() -> str:
    """Unique Apple Control Center split-bento claymorphic header."""
    w, h = 1200, 316
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Chinmoy Senapoti — Software Engineer">
  <defs>
    <!-- Outer obsidian clay shell -->
    <linearGradient id="shell-bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#141418"/>
      <stop offset="100%" stop-color="#0B0B0E"/>
    </linearGradient>
    <!-- Tactile clay tile surface -->
    <linearGradient id="clay-tile" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#1D1D23"/>
      <stop offset="100%" stop-color="#121216"/>
    </linearGradient>
    <!-- Subtle inner specular rim -->
    <linearGradient id="clay-rim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.16"/>
      <stop offset="45%" stop-color="#FFFFFF" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.02"/>
    </linearGradient>
    <!-- Ambient cool top-left sheen + tiny warm crimson whisper on right -->
    <radialGradient id="ambient-silver" cx="16%" cy="8%" r="55%">
      <stop offset="0%" stop-color="#FAFAFA" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#FAFAFA" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="ambient-crimson" cx="84%" cy="32%" r="28%">
      <stop offset="0%" stop-color="#C83232" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#C83232" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="ambient-steel" cx="92%" cy="86%" r="26%">
      <stop offset="0%" stop-color="#4E7EB3" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#4E7EB3" stop-opacity="0"/>
    </radialGradient>
    <!-- Soft clay shadow filter -->
    <filter id="clay-shadow" x="-12%" y="-12%" width="124%" height="134%">
      <feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#000000" flood-opacity="0.52"/>
    </filter>
    <!-- Sculpted metallic spider gradients -->
    <linearGradient id="spider-metal" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#F4F4F5"/>
      <stop offset="55%" stop-color="#A1A1AA"/>
      <stop offset="100%" stop-color="#52525B"/>
    </linearGradient>
    <linearGradient id="spider-core" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#DC5656"/>
      <stop offset="55%" stop-color="#B02A2A"/>
      <stop offset="100%" stop-color="#691818"/>
    </linearGradient>
    <clipPath id="shell-clip">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="22"/>
    </clipPath>
    <clipPath id="emblem-clip">
      <rect x="786" y="24" width="390" height="128" rx="18"/>
    </clipPath>
    <clipPath id="bar-clip">
      <rect x="806" y="260" width="146" height="5" rx="2.5"/>
    </clipPath>
  </defs>

  <!-- Outer Shell -->
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="22" fill="url(#shell-bg)" stroke="url(#clay-rim)" stroke-width="1"/>
  <g clip-path="url(#shell-clip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#ambient-silver)"/>
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#ambient-crimson)"/>
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#ambient-steel)"/>

    <!-- LEFT: Tactile Identity Card -->
    <g filter="url(#clay-shadow)">
      <rect x="24" y="24" width="744" height="268" rx="18" fill="url(#clay-tile)" stroke="url(#clay-rim)" stroke-width="1"/>
    </g>
    <!-- Crisp inner top sheen line -->
    <line x1="48" y1="25" x2="744" y2="25" stroke="#FFFFFF" stroke-opacity="0.14" stroke-width="1"/>

    <!-- Top breadcrumb + tactile availability capsule -->
    <text x="54" y="64" font-family="{FONT_MONO}" font-size="12.5" fill="{C['muted']}">~/imChinmoy<tspan fill="{C['dim']}"> / </tspan><tspan fill="{C['sec']}">profile</tspan></text>

    <rect x="528" y="46" width="210" height="28" rx="14" fill="{C['well']}" stroke="#2B2B33" stroke-width="1"/>
    <circle cx="545" cy="60" r="3.5" fill="{C['red_soft']}"/>
    <text x="556" y="64" font-family="{FONT_MONO}" font-size="11.2" fill="{C['silver']}">open to internships</text>

    <!-- Primary Display Identity -->
    <text x="54" y="138" font-family="{FONT_SANS}" font-size="50" font-weight="600" letter-spacing="-1.6" fill="{C['ice']}">Chinmoy Senapoti</text>
    <text x="54" y="176" font-family="{FONT_SANS}" font-size="18.5" font-weight="400" letter-spacing="-0.2" fill="{C['sec']}">Full-Stack, Backend, Mobile &amp; ML Engineer</text>
    <text x="54" y="206" font-family="{FONT_MONO}" font-size="12.2" fill="{C['muted']}">B.Tech CSE '28 @ AKGEC  ·  Noida, IN  ·  TS · Flutter · DL · Computer Vision</text>

    <!-- Subtle tactile divider + micro stack capsules -->
    <line x1="54" y1="230" x2="738" y2="230" stroke="#222228" stroke-width="1"/>
    <g font-family="{FONT_MONO}" font-size="11" fill="{C['silver']}">
      <rect x="54" y="246" width="102" height="26" rx="8" fill="{C['well']}" stroke="#282830" stroke-width="1"/>
      <text x="105" y="263" text-anchor="middle">Next.js 15</text>

      <rect x="164" y="246" width="98" height="26" rx="8" fill="{C['well']}" stroke="#282830" stroke-width="1"/>
      <text x="213" y="263" text-anchor="middle">PostgreSQL</text>

      <rect x="270" y="246" width="76" height="26" rx="8" fill="{C['well']}" stroke="#282830" stroke-width="1"/>
      <text x="308" y="263" text-anchor="middle">Flutter</text>

      <rect x="354" y="246" width="104" height="26" rx="8" fill="{C['well']}" stroke="#282830" stroke-width="1"/>
      <text x="406" y="263" text-anchor="middle">Deep Learning</text>
    </g>
    <text x="738" y="263" text-anchor="end" font-family="{FONT_MONO}" font-size="11" fill="{C['dim']}">k4izr.vercel.app ↗</text>

    <!-- RIGHT TOP: Sculpted Spider Emblem Clay Tile -->
    <g filter="url(#clay-shadow)">
      <rect x="786" y="24" width="390" height="128" rx="18" fill="url(#clay-tile)" stroke="url(#clay-rim)" stroke-width="1"/>
    </g>
    <g clip-path="url(#emblem-clip)">
      {web_whisper(1176, 24, 215, 90, 180, spokes=7, rings=5, opacity=0.075)}
      {web_whisper(786, 152, 125, -90, 0, spokes=5, rings=4, opacity=0.045)}
      <line x1="808" y1="25" x2="1154" y2="25" stroke="#FFFFFF" stroke-opacity="0.14" stroke-width="1"/>
      <!-- Soft recessed disc housing the sculpted spider pin -->
      <circle cx="868" cy="88" r="41" fill="{C['well']}" stroke="#2B2B33" stroke-width="1"/>
      {sculpted_spider_mark(868, 86, scale=0.60)}

      <text x="926" y="74" font-family="{FONT_SANS}" font-size="15.5" font-weight="600" letter-spacing="-0.2" fill="{C['ice']}">Friendly Neighborhood</text>
      <text x="926" y="95" font-family="{FONT_SANS}" font-size="15.5" font-weight="400" fill="{C['sec']}">Systems Builder</text>
      <text x="926" y="118" font-family="{FONT_MONO}" font-size="11" fill="{C['muted']}">earth-2028  ·  <tspan fill="{C['red_soft']}">active</tspan></text>
    </g>

    <!-- RIGHT BOTTOM-LEFT: Tactile Problems Solved Tile -->
    <g filter="url(#clay-shadow)">
      <rect x="786" y="168" width="186" height="124" rx="18" fill="url(#clay-tile)" stroke="url(#clay-rim)" stroke-width="1"/>
    </g>
    <line x1="806" y1="169" x2="952" y2="169" stroke="#FFFFFF" stroke-opacity="0.12" stroke-width="1"/>
    <text x="806" y="197" font-family="{FONT_MONO}" font-size="11" fill="{C['muted']}">problems solved</text>
    <text x="806" y="236" font-family="{FONT_SANS}" font-size="33" font-weight="600" letter-spacing="-1" fill="{C['ice']}">350+</text>
    <text x="896" y="236" font-family="{FONT_MONO}" font-size="11" fill="{C['sec']}">dsa</text>
    <g clip-path="url(#bar-clip)">
      <rect x="806" y="260" width="146" height="5" fill="{C['well']}"/>
      <rect x="806" y="260" width="37" height="5" fill="{C['blue']}"/>
      <rect x="843" y="260" width="93" height="5" fill="{C['silver']}"/>
      <rect x="936" y="260" width="16" height="5" fill="{C['red_soft']}"/>
    </g>

    <!-- RIGHT BOTTOM-RIGHT: Tactile Public Repos Tile -->
    <g filter="url(#clay-shadow)">
      <rect x="990" y="168" width="186" height="124" rx="18" fill="url(#clay-tile)" stroke="url(#clay-rim)" stroke-width="1"/>
    </g>
    <line x1="1010" y1="169" x2="1156" y2="169" stroke="#FFFFFF" stroke-opacity="0.12" stroke-width="1"/>
    <text x="1010" y="197" font-family="{FONT_MONO}" font-size="11" fill="{C['muted']}">public repos</text>
    <text x="1010" y="236" font-family="{FONT_SANS}" font-size="33" font-weight="600" letter-spacing="-1" fill="{C['ice']}">31</text>
    <text x="1058" y="236" font-family="{FONT_MONO}" font-size="11" fill="{C['sec']}">active</text>
    <path d="M 1010 264 C 1038 263, 1054 257, 1076 258 C 1098 259, 1122 248, 1156 244" fill="none" stroke="{C['blue_soft']}" stroke-width="2" stroke-linecap="round"/>
    <circle cx="1156" cy="244" r="2.8" fill="{C['ice']}"/>
  </g>
</svg>"""


def build_metrics_strip() -> str:
    """4 crisp taller mild-clay Apple metric cards exclusively displaying live PR details."""
    w, h = 1200, 132
    items = [
        ("42", "Total pull requests", "41 merged · 1 open", C["red_soft"]),
        ("97.6%", "PR merge rate", "41 of 42 landed", C["blue_soft"]),
        ("12", "External PRs", "11 merged · 6 org repos", C["silver"]),
        ("11", "Repositories via PR", "career-ops #6418 · +5 triage", C["silver"]),
    ]
    gap = 18
    cw = (w - gap * 3) / 4
    cards = []
    for i, (num, label, sub, accent) in enumerate(items):
        x = i * (cw + gap)
        cards.append(f"""
  <g filter="url(#m-shadow)">
    <rect x="{x:.1f}" y="6" width="{cw:.1f}" height="114" rx="18" fill="url(#m-clay)" stroke="url(#m-rim)" stroke-width="1"/>
  </g>
  <line x1="{x + 18:.1f}" y1="7" x2="{x + cw - 18:.1f}" y2="7" stroke="#FFFFFF" stroke-opacity="0.12" stroke-width="1"/>
  <circle cx="{x + cw - 22:.1f}" cy="26" r="3.2" fill="{accent}"/>
  <text x="{x + 24:.1f}" y="58" font-family="{FONT_SANS}" font-size="33" font-weight="600" letter-spacing="-0.9" fill="{C['ice']}">{esc(num)}</text>
  <text x="{x + 24:.1f}" y="84" font-family="{FONT_SANS}" font-size="13.5" font-weight="500" fill="{C['silver']}">{esc(label)}</text>
  <text x="{x + 24:.1f}" y="103" font-family="{FONT_MONO}" font-size="11" fill="{C['muted']}">{esc(sub)}</text>
""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Pull request metrics">
  <defs>
    <linearGradient id="m-clay" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#1A1A20"/>
      <stop offset="100%" stop-color="#101014"/>
    </linearGradient>
    <linearGradient id="m-rim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.03"/>
    </linearGradient>
    <filter id="m-shadow" x="-6%" y="-10%" width="112%" height="130%">
      <feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#000000" flood-opacity="0.38"/>
    </filter>
  </defs>
  {"".join(cards)}
</svg>"""


def build_leetcode() -> str:
    """Mild dark clay Problem Solving card (350+ total, LeetCode breakdown)."""
    w, h = 580, 206
    total_lc = 220
    easy, med, hard = 56, 141, 23
    bx, by, bw, bh = 28, 128, 524, 6
    we = bw * (easy / total_lc)
    wm = bw * (med / total_lc)
    wh = bw - we - wm

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="350+ problems solved">
  <defs>
    <linearGradient id="lc-clay" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#1A1A20"/>
      <stop offset="100%" stop-color="#101014"/>
    </linearGradient>
    <linearGradient id="lc-rim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.15"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.03"/>
    </linearGradient>
    <clipPath id="lc-bar">
      <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="3"/>
    </clipPath>
  </defs>

  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18" fill="url(#lc-clay)" stroke="url(#lc-rim)" stroke-width="1"/>
  <line x1="28" y1="1.5" x2="{w - 28}" y2="1.5" stroke="#FFFFFF" stroke-opacity="0.12" stroke-width="1"/>

  <text x="28" y="40" font-family="{FONT_SANS}" font-size="14" font-weight="500" fill="{C['silver']}">Problem solving</text>
  <text x="{w - 28}" y="40" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" fill="{C['muted']}">leetcode/Itschinmoy · {total_lc}</text>
  <line x1="28" y1="56" x2="{w - 28}" y2="56" stroke="#222228" stroke-width="1"/>

  <text x="28" y="106" font-family="{FONT_SANS}" font-size="42" font-weight="600" letter-spacing="-1.2" fill="{C['ice']}">350+</text>
  <text x="142" y="106" font-family="{FONT_MONO}" font-size="12.5" fill="{C['muted']}">solved</text>

  <g font-family="{FONT_MONO}" font-size="12" text-anchor="end">
    <text x="394" y="106" fill="{C['muted']}"><tspan fill="{C['blue_soft']}" font-weight="500">{easy}</tspan> easy</text>
    <text x="478" y="106" fill="{C['muted']}"><tspan fill="{C['silver']}" font-weight="500">{med}</tspan> med</text>
    <text x="552" y="106" fill="{C['muted']}"><tspan fill="{C['red_soft']}" font-weight="600">{hard}</tspan> hard</text>
  </g>

  <g clip-path="url(#lc-bar)">
    <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{C['well']}"/>
    <rect x="{bx}" y="{by}" width="{we:.1f}" height="{bh}" fill="{C['blue']}"/>
    <rect x="{bx + we:.1f}" y="{by}" width="{wm:.1f}" height="{bh}" fill="{C['silver']}"/>
    <rect x="{bx + we + wm:.1f}" y="{by}" width="{wh:.1f}" height="{bh}" fill="{C['red_soft']}"/>
    <line x1="{bx + we:.1f}" y1="{by}" x2="{bx + we:.1f}" y2="{by + bh}" stroke="#141418" stroke-width="2"/>
    <line x1="{bx + we + wm:.1f}" y1="{by}" x2="{bx + we + wm:.1f}" y2="{by + bh}" stroke="#141418" stroke-width="2"/>
  </g>

  <rect x="28" y="152" width="176" height="28" rx="9" fill="{C['well']}" stroke="#272730" stroke-width="1"/>
  <text x="116" y="170" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" fill="{C['sec']}">100 days badge · 2026</text>

  <rect x="214" y="152" width="170" height="28" rx="9" fill="{C['well']}" stroke="#272730" stroke-width="1"/>
  <text x="299" y="170" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" fill="{C['sec']}">50 days badge · 2026</text>

  <text x="552" y="170" text-anchor="end" font-family="{FONT_MONO}" font-size="10.8" fill="{C['dim']}">across platforms</text>
</svg>"""


def build_footer() -> str:
    w, h = 1200, 100
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Footer">
  <defs>
    <linearGradient id="ft-clay" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#17171C"/>
      <stop offset="100%" stop-color="#0E0E12"/>
    </linearGradient>
    <linearGradient id="ft-rim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.02"/>
    </linearGradient>
    <clipPath id="ft-clip">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18"/>
    </clipPath>
  </defs>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18" fill="url(#ft-clay)" stroke="url(#ft-rim)" stroke-width="1"/>
  <g clip-path="url(#ft-clip)">
    {web_whisper(1180, 100, 180, 180, 270, spokes=6, rings=4, opacity=0.055)}
    <line x1="28" y1="1.5" x2="{w - 28}" y2="1.5" stroke="#FFFFFF" stroke-opacity="0.10" stroke-width="1"/>
    <text x="44" y="47" font-family="{FONT_SANS}" font-size="17" font-weight="500" letter-spacing="-0.3" fill="{C['ice']}">With great leverage comes great responsibility.</text>
    <text x="44" y="71" font-family="{FONT_MONO}" font-size="11.8" fill="{C['muted']}">builtby.chinmoy@gmail.com  ·  github.com/imChinmoy  ·  k4izr.vercel.app</text>
    <text x="{w - 44}" y="58" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" fill="{C['sec']}">open to SWE &amp; mobile internships</text>
  </g>
</svg>"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for existing in OUT_DIR.glob("*.svg"):
        existing.unlink()

    outputs = {
        "header.svg": build_header(),
        "metrics.svg": build_metrics_strip(),
        "leetcode.svg": build_leetcode(),
        "footer.svg": build_footer(),
    }
    for name, content in outputs.items():
        path = OUT_DIR / name
        path.write_text(content.strip() + "\n", encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)} ({len(content):,} bytes)")


if __name__ == "__main__":
    main()
