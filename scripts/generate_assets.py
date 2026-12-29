#!/usr/bin/env python3
"""Generate dual-theme (dark & light) Apple/Linear-style Bento SVG assets for kbwumin13-sudo profile."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'PingFang SC', 'Hiragino Sans GB', 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
FONT_MONO = "ui-monospace, 'SF Mono', SFMono-Regular, Menlo, Monaco, Consolas, monospace"

THEMES = {
    "dark": {
        "page": "#0D1117",
        "card_top": "#141B24",
        "card_bot": "#0E131B",
        "panel": "#0A0E14",
        "panel2": "#111822",
        "border": "#243040",
        "panel_border": "#1E2937",
        "divider": "#202B3A",
        "top_shine": "#FFFFFF",
        "top_shine_op": "0.14",
        "grid": "#1B2533",
        "title": "#F3F6FA",
        "body": "#9AA9BE",
        "muted": "#6D7E96",
        "chip_bg": "#17212E",
        "chip_border": "#263547",
        "chip_text": "#C5D2E3",
        "row_active": "#15232E",
        "row_active_border": "#244354",
        "emerald": "#34D399",
        "emerald_bg": "#0F2922",
        "emerald_border": "#1B4D3E",
        "sky": "#38BDF8",
        "sky_bg": "#0E2333",
        "sky_border": "#1C4663",
        "indigo": "#818CF8",
        "indigo_bg": "#181C36",
        "indigo_border": "#30386B",
        "violet": "#C084FC",
        "violet_bg": "#211734",
        "violet_border": "#422B69",
        "amber": "#FBBF24",
        "amber_bg": "#2A200E",
        "amber_border": "#574018",
        "rose": "#FB7185",
        "rose_bg": "#2E141B",
        "rose_border": "#5E2534",
        "teal": "#2DD4BF",
        "teal_bg": "#0E2726",
        "teal_border": "#1B4D4B",
        "nav1": "#4FDFC0",
        "nav2": "#6EA8FE",
        "nav3": "#F4A261",
        "glow_op": "0.15",
    },
    "light": {
        "page": "#FFFFFF",
        "card_top": "#FFFFFF",
        "card_bot": "#F8FAFC",
        "panel": "#F3F6FA",
        "panel2": "#FFFFFF",
        "border": "#DCE4EE",
        "panel_border": "#E2E8F0",
        "divider": "#E2E8F0",
        "top_shine": "#FFFFFF",
        "top_shine_op": "0.9",
        "grid": "#E7EEF6",
        "title": "#0F172A",
        "body": "#475569",
        "muted": "#64748B",
        "chip_bg": "#F1F5F9",
        "chip_border": "#CBD5E1",
        "chip_text": "#334155",
        "row_active": "#ECFDF5",
        "row_active_border": "#A7F3D0",
        "emerald": "#059669",
        "emerald_bg": "#ECFDF5",
        "emerald_border": "#A7F3D0",
        "sky": "#0284C7",
        "sky_bg": "#F0F9FF",
        "sky_border": "#BAE6FD",
        "indigo": "#4F46E5",
        "indigo_bg": "#EEF2FF",
        "indigo_border": "#C7D2FE",
        "violet": "#7C3AED",
        "violet_bg": "#F5F3FF",
        "violet_border": "#DDD6FE",
        "amber": "#D97706",
        "amber_bg": "#FFFBEB",
        "amber_border": "#FDE68A",
        "rose": "#E11D48",
        "rose_bg": "#FFF1F2",
        "rose_border": "#FECDD3",
        "teal": "#0D9488",
        "teal_bg": "#F0FDFA",
        "teal_border": "#99F6E4",
        "nav1": "#0D9488",
        "nav2": "#2563EB",
        "nav3": "#D97706",
        "glow_op": "0.09",
    },
}


def load_original_nav_polylines() -> list[list[tuple[float, float]]]:
    """Extract the three real simulated NAV polylines from initial commit 6ed0d59."""
    raw = subprocess.check_output(
        ["git", "show", "6ed0d59:cover-dark.svg"], cwd=ROOT, text=True
    )
    matches = re.findall(r'<polyline points="([^"]+)"', raw)
    series: list[list[tuple[float, float]]] = []
    for m in matches[:3]:
        pts = []
        for token in m.split():
            xs, ys = token.split(",")
            pts.append((float(xs), float(ys)))
        sampled = pts[::3]
        if sampled[-1] != pts[-1]:
            sampled.append(pts[-1])
        series.append(sampled)
    return series


def remap_polyline(
    pts: list[tuple[float, float]],
    src_x0: float,
    src_x1: float,
    src_y0: float,
    src_y1: float,
    dst_x0: float,
    dst_x1: float,
    dst_y0: float,
    dst_y1: float,
) -> tuple[str, tuple[float, float]]:
    out = []
    for x, y in pts:
        nx = dst_x0 + (x - src_x0) / (src_x1 - src_x0) * (dst_x1 - dst_x0)
        ny = dst_y0 + (y - src_y0) / (src_y1 - src_y0) * (dst_y1 - dst_y0)
        out.append((nx, ny))
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in out), out[-1]


def card_shell(
    uid: str,
    w: int,
    h: int,
    t: dict,
    accent: str,
    inner: str,
    glow_pos: tuple[int, int] = (90, 20),
    radius: int = 18,
) -> str:
    gx, gy = glow_pos
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <defs>
    <linearGradient id="bg-{uid}" x1="0" y1="0" x2="0" y2="{h}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['card_top']}"/>
      <stop offset="100%" stop-color="{t['card_bot']}"/>
    </linearGradient>
    <radialGradient id="glow-{uid}" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({gx} {gy}) rotate(18) scale({int(w*0.58)} {int(h*0.78)})">
      <stop offset="0%" stop-color="{accent}" stop-opacity="{t['glow_op']}"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="shine-{uid}" x1="0" y1="0" x2="{w}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['top_shine']}" stop-opacity="0"/>
      <stop offset="28%" stop-color="{t['top_shine']}" stop-opacity="{t['top_shine_op']}"/>
      <stop offset="72%" stop-color="{t['top_shine']}" stop-opacity="{t['top_shine_op']}"/>
      <stop offset="100%" stop-color="{t['top_shine']}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="clip-{uid}">
      <rect width="{w}" height="{h}" rx="{radius}"/>
    </clipPath>
  </defs>
  <g clip-path="url(#clip-{uid})">
    <rect width="{w}" height="{h}" fill="url(#bg-{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#glow-{uid})"/>
    {inner}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="{radius - 0.75}" stroke="{t['border']}" stroke-width="1.5"/>
  <line x1="22" y1="1.2" x2="{w - 22}" y2="1.2" stroke="url(#shine-{uid})" stroke-width="1"/>
</svg>
'''


def badge(
    x: float,
    y: float,
    text: str,
    fg: str,
    bg: str,
    border: str,
    w: float,
    h: float = 22,
    font_size: float = 10.5,
) -> str:
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{bg}" stroke="{border}" stroke-width="1"/>'
        f'<text x="{x + w / 2}" y="{y + h * 0.67}" font-family="{FONT_MONO}" font-size="{font_size}" font-weight="600" text-anchor="middle" fill="{fg}">{text}</text>'
    )


def build_hero(mode: str, t: dict) -> str:
    w, h = 1120, 212
    grid = []
    for x in range(740, 1120, 36):
        grid.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{h}" stroke="{t["grid"]}" stroke-width="1" opacity="0.65"/>')
    for y in range(36, h, 36):
        grid.append(f'<line x1="720" y1="{y}" x2="{w}" y2="{y}" stroke="{t["grid"]}" stroke-width="1" opacity="0.65"/>')

    tracks = [
        (54, t["emerald"], "macOS Native", 764, 1068, 872),
        (94, t["violet"], "Agent Skill", 764, 1068, 942),
        (134, t["amber"], "Quant Research", 764, 1068, 902),
        (174, t["sky"], "AI &amp; Games", 764, 1068, 984),
    ]
    orbit_svg = []
    for ty, color, label, x0, x1, nx in tracks:
        orbit_svg.append(
            f'<line x1="{x0}" y1="{ty}" x2="{x1}" y2="{ty}" stroke="{t["border"]}" stroke-width="1.2" stroke-dasharray="3 4"/>'
            f'<line x1="{x0}" y1="{ty}" x2="{nx}" y2="{ty}" stroke="{color}" stroke-width="1.6" opacity="0.72"/>'
            f'<circle cx="{nx}" cy="{ty}" r="10" fill="{color}" opacity="0.14"/>'
            f'<circle cx="{nx}" cy="{ty}" r="4.2" fill="{color}"/>'
            f'<text x="{x0 - 14}" y="{ty + 4}" font-family="{FONT_MONO}" font-size="11" font-weight="600" text-anchor="end" fill="{t["muted"]}">{label}</text>'
        )

    inner = f'''
    {"".join(grid)}
    <g>
      <circle cx="46" cy="44" r="4.5" fill="{t['emerald']}"/>
      <text x="60" y="48.5" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['emerald']}" letter-spacing="2.4">KBWUMIN13-SUDO</text>
      <text x="42" y="102" font-family="{FONT_SANS}" font-size="34" font-weight="800" fill="{t['title']}" letter-spacing="-0.6">原生软件、AI 工作流与量化研究</text>
      <text x="44" y="138" font-family="{FONT_SANS}" font-size="15" font-weight="400" fill="{t['body']}">做顺手的 macOS 工具与可执行的写作规则，也长期推进反证式中国市场量化实验。</text>
      <text x="44" y="176" font-family="{FONT_MONO}" font-size="12" font-weight="500" fill="{t['muted']}">Swift  ·  Python  ·  Go  ·  TypeScript  ·  GDScript</text>
    </g>
    {"".join(orbit_svg)}
    '''
    return card_shell(f"hero-{mode}", w, h, t, t["emerald"], inner, glow_pos=(160, 20))


def build_miji(mode: str, t: dict) -> str:
    w, h = 548, 316
    ac = t["emerald"]
    inner = f'''
    <rect x="22" y="22" width="504" height="150" rx="12" fill="{t['panel']}" stroke="{t['panel_border']}" stroke-width="1"/>
    <rect x="36" y="36" width="476" height="38" rx="9" fill="{t['panel2']}" stroke="{t['border']}" stroke-width="1"/>
    <circle cx="56" cy="55" r="6" stroke="{ac}" stroke-width="1.8" fill="none"/>
    <line x1="60.5" y1="59.5" x2="64.5" y2="63.5" stroke="{ac}" stroke-width="1.8" stroke-linecap="round"/>
    <text x="74" y="59.5" font-family="{FONT_SANS}" font-size="13" font-weight="600" fill="{t['title']}">滴灌  ext:pdf</text>
    <rect x="160" y="47" width="1.8" height="16" rx="0.9" fill="{ac}"/>
    <rect x="332" y="44" width="52" height="22" rx="6" fill="{t['chip_bg']}"/>
    <text x="358" y="58.5" font-family="{FONT_MONO}" font-size="10" text-anchor="middle" fill="{t['muted']}">⌘1 应用</text>
    <rect x="389" y="44" width="54" height="22" rx="6" fill="{t['emerald_bg']}" stroke="{t['emerald_border']}" stroke-width="1"/>
    <text x="416" y="58.5" font-family="{FONT_MONO}" font-size="10" font-weight="700" text-anchor="middle" fill="{ac}">⌘2 文件</text>
    <rect x="448" y="44" width="56" height="22" rx="6" fill="{t['chip_bg']}"/>
    <text x="476" y="58.5" font-family="{FONT_MONO}" font-size="10" text-anchor="middle" fill="{t['muted']}">⌘3 剪贴</text>

    <rect x="36" y="84" width="476" height="36" rx="8" fill="{t['row_active']}" stroke="{t['row_active_border']}" stroke-width="1"/>
    <rect x="48" y="93" width="22" height="18" rx="4" fill="{t['emerald_bg']}" stroke="{t['emerald_border']}" stroke-width="1"/>
    <text x="59" y="105.5" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" text-anchor="middle" fill="{ac}">PDF</text>
    <text x="78" y="106.5" font-family="{FONT_SANS}" font-size="12.5" font-weight="600" fill="{t['title']}">海棠灌溉方案_终版.pdf</text>
    <text x="230" y="106.5" font-family="{FONT_SANS}" font-size="11.5" fill="{t['body']}">…采用分区<tspan fill="{ac}" font-weight="700">滴灌</tspan>控制湿度…</text>
    {badge(450, 91, "OCR", ac, t['emerald_bg'], t['emerald_border'], 50)}

    <rect x="36" y="126" width="476" height="34" rx="8" fill="none"/>
    <rect x="48" y="134" width="22" height="18" rx="4" fill="{t['chip_bg']}" stroke="{t['chip_border']}" stroke-width="1"/>
    <text x="59" y="146.5" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" text-anchor="middle" fill="{t['muted']}">SSD</text>
    <text x="78" y="147" font-family="{FONT_SANS}" font-size="12.5" font-weight="500" fill="{t['body']}">Archive_2025 / 截图_花园计划.png</text>
    {badge(422, 132, "离线外置盘", t['chip_text'], t['chip_bg'], t['chip_border'], 78)}

    <text x="24" y="210" font-family="{FONT_SANS}" font-size="21" font-weight="800" fill="{t['title']}">觅迹 Miji</text>
    {badge(132, 192, "v1.5.0", ac, t['emerald_bg'], t['emerald_border'], 58)}
    <text x="524" y="208" font-family="{FONT_MONO}" font-size="11" font-weight="600" text-anchor="end" fill="{t['muted']}">PINNED  ↗</text>
    <text x="24" y="241" font-family="{FONT_SANS}" font-size="13.5" fill="{t['body']}">记得文件名的一部分、一句话或截图上的几个字，就从那里开始找。</text>
    <text x="24" y="263" font-family="{FONT_SANS}" font-size="13.5" fill="{t['body']}">拼音、PDF / Office 正文、图片 OCR 与拔掉的外置盘，全本机离线检索。</text>
    <text x="24" y="294" font-family="{FONT_MONO}" font-size="11.5" font-weight="500" fill="{t['muted']}">Swift · SwiftUI · SQLite FTS5 · Vision OCR</text>
    '''
    return card_shell(f"miji-{mode}", w, h, t, ac, inner)


def build_wumi(mode: str, t: dict) -> str:
    w, h = 548, 316
    ac = t["sky"]
    inner = f'''
    <rect x="22" y="22" width="504" height="150" rx="12" fill="{t['panel']}" stroke="{t['panel_border']}" stroke-width="1"/>
    <line x1="22" y1="50" x2="526" y2="50" stroke="{t['panel_border']}" stroke-width="1"/>
    <circle cx="38" cy="36" r="4" fill="#F87171" opacity="0.85"/>
    <circle cx="52" cy="36" r="4" fill="#FBBF24" opacity="0.85"/>
    <circle cx="66" cy="36" r="4" fill="#34D399" opacity="0.85"/>
    <rect x="84" y="28" width="112" height="22" rx="6" fill="{t['panel2']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="140" y="42.5" font-family="{FONT_SANS}" font-size="10.5" font-weight="600" text-anchor="middle" fill="{t['title']}">项目 · 交付清单</text>
    <text x="242" y="42.5" font-family="{FONT_SANS}" font-size="10.5" text-anchor="middle" fill="{t['muted']}">iCloud Drive</text>
    <rect x="382" y="29" width="132" height="20" rx="10" fill="{t['sky_bg']}" stroke="{t['sky_border']}" stroke-width="1"/>
    <circle cx="395" cy="39" r="3.2" fill="{ac}"/>
    <text x="454" y="42.5" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" text-anchor="middle" fill="{ac}">Codex · AGY 同步</text>

    <line x1="126" y1="50" x2="126" y2="172" stroke="{t['panel_border']}" stroke-width="1"/>
    <rect x="32" y="60" width="84" height="22" rx="6" fill="{t['sky_bg']}"/>
    <text x="42" y="75" font-family="{FONT_SANS}" font-size="11" font-weight="600" fill="{ac}">● 项目空间</text>
    <text x="42" y="100" font-family="{FONT_SANS}" font-size="11" fill="{t['muted']}">○ 智能文件夹</text>
    <text x="42" y="122" font-family="{FONT_SANS}" font-size="11" fill="{t['muted']}">○ 交付收集箱</text>
    <text x="42" y="144" font-family="{FONT_SANS}" font-size="11" fill="{t['muted']}">○ 最近修改</text>

    <line x1="326" y1="50" x2="326" y2="172" stroke="{t['panel_border']}" stroke-width="1"/>
    <text x="140" y="72" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="{t['muted']}">PANE A · SOURCE</text>
    <rect x="138" y="80" width="176" height="24" rx="5" fill="{t['panel2']}" stroke="{t['border']}" stroke-width="0.9"/>
    <text x="148" y="95.5" font-family="{FONT_SANS}" font-size="11" font-weight="600" fill="{t['title']}">draft_v3_figs/</text>
    <text x="148" y="120" font-family="{FONT_SANS}" font-size="11" fill="{t['body']}">experiment_tables.csv</text>
    <text x="148" y="142" font-family="{FONT_SANS}" font-size="11" fill="{t['body']}">release_notes.md</text>

    <text x="340" y="72" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="{t['muted']}">PANE B · DELIVER</text>
    <rect x="338" y="80" width="174" height="24" rx="5" fill="{t['sky_bg']}" stroke="{t['sky_border']}" stroke-width="0.9"/>
    <text x="348" y="95.5" font-family="{FONT_SANS}" font-size="11" font-weight="600" fill="{ac}">✓ final_bundle.zip</text>
    <text x="348" y="120" font-family="{FONT_SANS}" font-size="11" fill="{t['body']}">内置觅迹 1.5 全文筛选</text>
    <text x="348" y="142" font-family="{FONT_SANS}" font-size="11" fill="{t['muted']}">双窗格联动对比 · 快捷预览</text>

    <text x="24" y="210" font-family="{FONT_SANS}" font-size="21" font-weight="800" fill="{t['title']}">Wumi</text>
    {badge(98, 192, "v1.6.0", ac, t['sky_bg'], t['sky_border'], 58)}
    <text x="524" y="208" font-family="{FONT_MONO}" font-size="11" font-weight="600" text-anchor="end" fill="{t['muted']}">PINNED  ↗</text>
    <text x="24" y="241" font-family="{FONT_SANS}" font-size="13.5" fill="{t['body']}">把分散的目录存成项目，跨文件夹收集要交付的文件。</text>
    <text x="24" y="263" font-family="{FONT_SANS}" font-size="13.5" fill="{t['body']}">多栏与双窗格、标签页、内置觅迹 1.5 搜索，并在菜单栏跟进 Agent 任务。</text>
    <text x="24" y="294" font-family="{FONT_MONO}" font-size="11.5" font-weight="500" fill="{t['muted']}">Swift · AppKit · SwiftUI · iCloud</text>
    '''
    return card_shell(f"wumi-{mode}", w, h, t, ac, inner)


def build_kownload(mode: str, t: dict) -> str:
    w, h = 548, 316
    ac = t["indigo"]
    inner = f'''
    <rect x="22" y="22" width="504" height="150" rx="12" fill="{t['panel']}" stroke="{t['panel_border']}" stroke-width="1"/>
    <rect x="36" y="34" width="24" height="22" rx="5" fill="{t['panel2']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="48" y="49" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" text-anchor="middle" fill="{t['title']}">⌃</text>
    <rect x="64" y="34" width="24" height="22" rx="5" fill="{t['panel2']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="76" y="49" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" text-anchor="middle" fill="{t['title']}">⌥</text>
    <rect x="92" y="34" width="24" height="22" rx="5" fill="{t['indigo_bg']}" stroke="{t['indigo_border']}" stroke-width="1"/>
    <text x="104" y="49" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" text-anchor="middle" fill="{ac}">D</text>
    <text x="128" y="49" font-family="{FONT_SANS}" font-size="11.5" font-weight="600" fill="{t['body']}">直链 · 磁力 · 网页媒体 · 网盘</text>
    {badge(434, 34, "MENUBAR", ac, t['indigo_bg'], t['indigo_border'], 76)}

    <rect x="36" y="68" width="474" height="42" rx="8" fill="{t['panel2']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="48" y="85" font-family="{FONT_SANS}" font-size="12" font-weight="600" fill="{t['title']}">Keynote_4K_HDR.mp4</text>
    <text x="498" y="85" font-family="{FONT_MONO}" font-size="10.5" text-anchor="end" fill="{ac}">yt-dlp · 24.8 MB/s</text>
    <rect x="48" y="95" width="450" height="6" rx="3" fill="{t['chip_bg']}"/>
    <rect x="48" y="95" width="352" height="6" rx="3" fill="{ac}"/>

    <rect x="36" y="118" width="474" height="42" rx="8" fill="{t['panel2']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="48" y="135" font-family="{FONT_SANS}" font-size="12" font-weight="600" fill="{t['title']}">OpenDataset_v4.torrent</text>
    <text x="498" y="135" font-family="{FONT_MONO}" font-size="10.5" text-anchor="end" fill="{t['emerald']}">磁力补源 · 已核对</text>
    <rect x="48" y="145" width="450" height="6" rx="3" fill="{t['chip_bg']}"/>
    <rect x="48" y="145" width="450" height="6" rx="3" fill="{t['emerald']}" opacity="0.85"/>

    <text x="24" y="210" font-family="{FONT_SANS}" font-size="21" font-weight="800" fill="{t['title']}">Kownload</text>
    {badge(138, 192, "v2.0.7", ac, t['indigo_bg'], t['indigo_border'], 58)}
    <text x="524" y="208" font-family="{FONT_MONO}" font-size="11" font-weight="600" text-anchor="end" fill="{t['muted']}">PINNED  ↗</text>
    <text x="24" y="241" font-family="{FONT_SANS}" font-size="13.5" fill="{t['body']}">键盘优先的 macOS 菜单栏下载器，所有下载入口收在一处。</text>
    <text x="24" y="263" font-family="{FONT_SANS}" font-size="13.5" fill="{t['body']}">支持直链、磁力补源与断线恢复、网页画质音轨挑选及网盘批量核对。</text>
    <text x="24" y="294" font-family="{FONT_MONO}" font-size="11.5" font-weight="500" fill="{t['muted']}">Go · Flutter · AppKit · yt-dlp</text>
    '''
    return card_shell(f"kownload-{mode}", w, h, t, ac, inner)


def build_writing(mode: str, t: dict) -> str:
    w, h = 548, 316
    ac = t["violet"]
    inner = f'''
    <rect x="22" y="22" width="504" height="150" rx="12" fill="{t['panel']}" stroke="{t['panel_border']}" stroke-width="1"/>
    <rect x="36" y="38" width="128" height="30" rx="7" fill="{t['panel2']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="100" y="57" font-family="{FONT_SANS}" font-size="11" font-weight="600" text-anchor="middle" fill="{t['title']}">中文社科 · 经管法</text>

    <rect x="36" y="82" width="128" height="30" rx="7" fill="{t['panel2']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="100" y="101" font-family="{FONT_SANS}" font-size="11" font-weight="600" text-anchor="middle" fill="{t['title']}">数模 · 理工量化</text>

    <rect x="36" y="126" width="128" height="30" rx="7" fill="{t['panel2']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="100" y="145" font-family="{FONT_SANS}" font-size="11" font-weight="600" text-anchor="middle" fill="{t['title']}">英文顶会 · SCI</text>

    <path d="M164 53 C186 53, 186 97, 206 97" stroke="{ac}" stroke-width="1.5" fill="none" opacity="0.75"/>
    <path d="M164 97 L206 97" stroke="{ac}" stroke-width="1.5" fill="none" opacity="0.9"/>
    <path d="M164 141 C186 141, 186 97, 206 97" stroke="{ac}" stroke-width="1.5" fill="none" opacity="0.75"/>

    <rect x="206" y="56" width="136" height="82" rx="10" fill="{t['violet_bg']}" stroke="{t['violet_border']}" stroke-width="1.2"/>
    <text x="274" y="83" font-family="{FONT_MONO}" font-size="12" font-weight="700" text-anchor="middle" fill="{ac}">SKILL.md</text>
    <text x="274" y="104" font-family="{FONT_SANS}" font-size="10.5" text-anchor="middle" fill="{t['body']}">74 行主控 · 渐进加载</text>
    <text x="274" y="123" font-family="{FONT_SANS}" font-size="10" text-anchor="middle" fill="{t['muted']}">+ 单文件通用版</text>

    <path d="M342 97 L368 97" stroke="{t['emerald']}" stroke-width="1.6" fill="none"/>
    <polygon points="366,93 374,97 366,101" fill="{t['emerald']}"/>

    <rect x="374" y="44" width="138" height="106" rx="10" fill="{t['panel2']}" stroke="{t['emerald_border']}" stroke-width="1.2"/>
    <text x="443" y="67" font-family="{FONT_MONO}" font-size="11" font-weight="700" text-anchor="middle" fill="{t['title']}">paper_lint.py</text>
    <text x="443" y="86" font-family="{FONT_SANS}" font-size="10.5" text-anchor="middle" fill="{t['body']}">零依赖确定性检查</text>
    <text x="443" y="104" font-family="{FONT_MONO}" font-size="9.5" text-anchor="middle" fill="{t['muted']}">LaTeX / Word / MD</text>
    {badge(396, 117, "4-LAYER PASS", t['emerald'], t['emerald_bg'], t['emerald_border'], 94)}

    <text x="24" y="210" font-family="{FONT_SANS}" font-size="20" font-weight="800" fill="{t['title']}">Academic Paper Writing</text>
    {badge(274, 192, "v2.1.0", ac, t['violet_bg'], t['violet_border'], 58)}
    <text x="524" y="208" font-family="{FONT_MONO}" font-size="11" font-weight="600" text-anchor="end" fill="{t['muted']}">PINNED  ↗</text>
    <text x="24" y="241" font-family="{FONT_SANS}" font-size="13.5" fill="{t['body']}">别再靠一段笼统 Prompt 祈祷大模型写好论文。</text>
    <text x="24" y="263" font-family="{FONT_SANS}" font-size="13.5" fill="{t['body']}">模块化 Agent Skill、网页端单文件直投、确定性脚本与四层验收闭环。</text>
    <text x="24" y="294" font-family="{FONT_MONO}" font-size="11.5" font-weight="500" fill="{t['muted']}">Python · Agent Skill · Claude Code / Codex / AGY</text>
    '''
    return card_shell(f"writing-{mode}", w, h, t, ac, inner)


def build_quant(mode: str, t: dict, nav_series: list[list[tuple[float, float]]]) -> str:
    w, h = 1120, 342
    colors = [t["nav3"], t["nav2"], t["nav1"]]
    widths = ["1.7", "1.9", "2.2"]
    nav_svg = []
    for gy in [198, 224, 250, 276]:
        nav_svg.append(f'<line x1="38" y1="{gy}" x2="522" y2="{gy}" stroke="{t["grid"]}" stroke-width="1"/>')
    for gx in [38, 135, 232, 329, 426, 522]:
        nav_svg.append(f'<line x1="{gx}" y1="186" x2="{gx}" y2="292" stroke="{t["grid"]}" stroke-width="1"/>')
    for idx, pts in enumerate(nav_series):
        pstr, (ex, ey) = remap_polyline(pts, 628.0, 1075.0, 44.0, 204.0, 40.0, 518.0, 190.0, 288.0)
        nav_svg.append(
            f'<polyline points="{pstr}" stroke="{colors[idx]}" stroke-width="{widths[idx]}" stroke-linejoin="round" fill="none"/>'
        )
        nav_svg.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="3.2" fill="{colors[idx]}"/>')

    inner = f'''
    <line x1="560" y1="24" x2="560" y2="{h - 24}" stroke="{t['divider']}" stroke-width="1.2"/>

    <circle cx="34" cy="38" r="4.5" fill="{t['emerald']}"/>
    <text x="48" y="42.5" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t['emerald']}" letter-spacing="1.6">PUBLIC · REPRODUCIBLE</text>
    <text x="532" y="42.5" font-family="{FONT_MONO}" font-size="11" font-weight="600" text-anchor="end" fill="{t['muted']}">china-quant-lab  ↗</text>

    <text x="28" y="76" font-family="{FONT_SANS}" font-size="22" font-weight="800" fill="{t['title']}">China Quant Lab</text>
    <text x="28" y="100" font-family="{FONT_SANS}" font-size="13" fill="{t['body']}">中国市场 ETF 与可转债历史回测、滚动方向预测对照及本地 A 股看板。</text>

    <rect x="28" y="114" width="244" height="56" rx="10" fill="{t['panel']}" stroke="{t['panel_border']}" stroke-width="1"/>
    <text x="42" y="136" font-family="{FONT_MONO}" font-size="16" font-weight="700" fill="{t['title']}">816 <tspan font-family="{FONT_SANS}" font-size="12" font-weight="500" fill="{t['body']}">条 ETF 方向预测</tspan></text>
    <text x="42" y="157" font-family="{FONT_SANS}" font-size="11.5" fill="{t['muted']}">自监督 452 次 vs 220 日趋势 464 次</text>

    <rect x="284" y="114" width="248" height="56" rx="10" fill="{t['panel']}" stroke="{t['panel_border']}" stroke-width="1"/>
    <text x="298" y="136" font-family="{FONT_MONO}" font-size="16" font-weight="700" fill="{t['title']}">2,992 <tspan font-family="{FONT_SANS}" font-size="12" font-weight="500" fill="{t['body']}">交易日组合对照</tspan></text>
    <text x="298" y="157" font-family="{FONT_SANS}" font-size="11.5" fill="{t['muted']}">切入场时间 · 提成本 · 延迟一天执行</text>

    <rect x="28" y="180" width="504" height="136" rx="12" fill="{t['panel']}" stroke="{t['panel_border']}" stroke-width="1"/>
    {"".join(nav_svg)}
    <text x="40" y="308" font-family="{FONT_MONO}" font-size="10.5" fill="{t['muted']}">Simulated NAV · 历史模拟，未经独立前向验证</text>
    <text x="520" y="308" font-family="{FONT_MONO}" font-size="10.5" text-anchor="end" fill="{t['muted']}">2014 – 2026</text>

    <circle cx="594" cy="38" r="4.5" fill="{t['amber']}"/>
    <text x="608" y="42.5" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t['amber']}" letter-spacing="1.6">LOCAL · NOT ON GITHUB</text>
    {badge(1002, 27, "IN PROGRESS", t['amber'], t['amber_bg'], t['amber_border'], 90)}

    <text x="588" y="76" font-family="{FONT_SANS}" font-size="22" font-weight="800" fill="{t['title']}">个人投研终端 &amp; 多路线量化研究</text>
    <text x="588" y="100" font-family="{FONT_SANS}" font-size="13" fill="{t['body']}">正在本地持续迭代的桌面投研工作区，将实盘观察与反证式策略实验合一。</text>

    <rect x="588" y="114" width="154" height="56" rx="10" fill="{t['panel']}" stroke="{t['panel_border']}" stroke-width="1"/>
    <text x="602" y="135" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t['amber']}">01  预登记对照</text>
    <text x="602" y="155" font-family="{FONT_SANS}" font-size="11.5" fill="{t['body']}">固定样本与可见时点</text>

    <path d="M742 142 L758 142" stroke="{t['muted']}" stroke-width="1.4"/>
    <polygon points="756,138.5 763,142 756,145.5" fill="{t['muted']}"/>

    <rect x="763" y="114" width="158" height="56" rx="10" fill="{t['panel']}" stroke="{t['panel_border']}" stroke-width="1"/>
    <text x="777" y="135" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t['sky']}">02  多维压测</text>
    <text x="777" y="155" font-family="{FONT_SANS}" font-size="11.5" fill="{t['body']}">跨池 · 整手 · 扣费净值</text>

    <path d="M921 142 L937 142" stroke="{t['muted']}" stroke-width="1.4"/>
    <polygon points="935,138.5 942,142 935,145.5" fill="{t['muted']}"/>

    <rect x="942" y="114" width="150" height="56" rx="10" fill="{t['panel']}" stroke="{t['panel_border']}" stroke-width="1"/>
    <text x="956" y="135" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t['emerald']}">03  独立否决门禁</text>
    <text x="956" y="155" font-family="{FONT_SANS}" font-size="11.5" fill="{t['body']}">未过门槛直接封存</text>

    <rect x="588" y="180" width="504" height="54" rx="10" fill="{t['panel']}" stroke="{t['panel_border']}" stroke-width="1"/>
    <text x="604" y="201" font-family="{FONT_SANS}" font-size="12.5" font-weight="700" fill="{t['title']}">macOS 本地投研终端</text>
    <text x="604" y="221" font-family="{FONT_SANS}" font-size="11.5" fill="{t['body']}">A 股、场内 ETF/LOF 与场外基金：统一搜索、行情走势、策略因子与模拟账本。</text>

    <rect x="588" y="242" width="504" height="54" rx="10" fill="{t['panel']}" stroke="{t['panel_border']}" stroke-width="1"/>
    <text x="604" y="263" font-family="{FONT_SANS}" font-size="12.5" font-weight="700" fill="{t['title']}">多路线量化研究</text>
    <text x="604" y="283" font-family="{FONT_SANS}" font-size="11.5" fill="{t['body']}">并行探索方向/共同下跌风险、事件驱动、宽基与转债组合及小本金净收益边界。</text>

    <text x="588" y="316" font-family="{FONT_SANS}" font-size="11" fill="{t['muted']}">含私有调度、模拟账本与模型权重，暂未开源；脱敏方法持续同步至 China Quant Lab。</text>
    '''
    return card_shell(f"quant-{mode}", w, h, t, t["amber"], inner, glow_pos=(640, 20))


def build_mini_card(
    uid: str,
    mode: str,
    t: dict,
    w: int,
    h: int,
    accent_key: str,
    title: str,
    eyebrow: str,
    line1: str,
    line2: str,
    footer_tag: str,
    tag_w: int,
) -> str:
    ac = t[accent_key]
    ac_bg = t[f"{accent_key}_bg"]
    ac_bd = t[f"{accent_key}_border"]
    inner = f'''
    <circle cx="26" cy="30" r="4" fill="{ac}"/>
    <text x="38" y="34" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{ac}" letter-spacing="1.2">{eyebrow}</text>
    <text x="{w - 22}" y="34" font-family="{FONT_MONO}" font-size="12" font-weight="600" text-anchor="end" fill="{t['muted']}">↗</text>

    <text x="22" y="64" font-family="{FONT_SANS}" font-size="17.5" font-weight="800" fill="{t['title']}">{title}</text>
    <text x="22" y="90" font-family="{FONT_SANS}" font-size="12.5" fill="{t['body']}">{line1}</text>
    <text x="22" y="110" font-family="{FONT_SANS}" font-size="12.5" fill="{t['body']}">{line2}</text>

    {badge(22, h - 38, footer_tag, ac, ac_bg, ac_bd, tag_w, h=20, font_size=9.5)}
    '''
    return card_shell(f"{uid}-{mode}", w, h, t, ac, inner, glow_pos=(60, 14), radius=15)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    nav_series = load_original_nav_polylines()
    assert len(nav_series) == 3, f"Expected 3 NAV series, got {len(nav_series)}"

    # 3-col AI tools (362 x 164)
    ai_cards = [
        (
            "mini-web-gpt",
            "sky",
            "web-gpt",
            "CODEX BRIDGE",
            "在 Codex 中原生调用 ChatGPT Web 模型，",
            "支持模型选择、任务绑定会话、MCP 与流式输出。",
            "TypeScript",
            80,
        ),
        (
            "mini-codex-grok",
            "indigo",
            "codex-grok",
            "CODEX PLUGIN",
            "Codex 侧插件，在 Codex 工作流中调度 Grok",
            "执行多轮迭代与外部执行器任务。",
            "JavaScript",
            80,
        ),
        (
            "mini-grok-codex",
            "violet",
            "grok-codex",
            "GROK PLUGIN",
            "Grok 侧插件，在 Grok Build 中反向调用",
            "Codex，含逆向工作流与双向协同适配。",
            "JavaScript",
            80,
        ),
    ]

    # Games & Data: Row 1 = 2 cards (548 x 154), Row 2 = 3 cards (362 x 164)
    game_row1 = [
        (
            "mini-yibidaodi",
            "rose",
            "一币到底 · yi-bi-dao-di-godot",
            "INDIE GAME · GODOT",
            "像素风投币消除游戏，核心盘面模拟与画面渲染解耦，",
            "支持连锁计分复盘与自动化关卡平衡测试。",
            "GDScript · 独立游戏",
            126,
        ),
        (
            "mini-merge-sim",
            "amber",
            "merge-game-newbie-simulator",
            "HEADLESS SIMULATOR",
            "配置驱动的合成类游戏新手引导无头模拟器，",
            "用于批量验证前期成长节奏、资源曲线与路径流转。",
            "Python · 模拟仿真",
            116,
        ),
    ]

    game_row2 = [
        (
            "mini-task-funnel",
            "teal",
            "game-task-funnel",
            "FUNNEL ANALYTICS",
            "任务推进与剧情跳过分析，比较首次曝光、",
            "短期推进与逐关流失定位卡点。",
            "Python · 合成事件",
            114,
        ),
        (
            "mini-metrics",
            "emerald",
            "game-metrics-pipeline",
            "METRICS PIPELINE",
            "演示 DAU 去重、自然日留存与七日异常检测，",
            "严格区分未到观察日与到期未回访。",
            "Python · 合成数据",
            114,
        ),
        (
            "mini-data-station",
            "sky",
            "game-data-station",
            "LOCAL DASHBOARD",
            "本地优先的游戏数据中转服务与 Web 看板，",
            "统一指标口径与轻量本地展示。",
            "Python · 合成数据",
            114,
        ),
    ]

    for mode, t in THEMES.items():
        (ASSETS / f"hero-{mode}.svg").write_text(build_hero(mode, t), encoding="utf-8")
        (ASSETS / f"card-miji-{mode}.svg").write_text(build_miji(mode, t), encoding="utf-8")
        (ASSETS / f"card-wumi-{mode}.svg").write_text(build_wumi(mode, t), encoding="utf-8")
        (ASSETS / f"card-kownload-{mode}.svg").write_text(build_kownload(mode, t), encoding="utf-8")
        (ASSETS / f"card-writing-{mode}.svg").write_text(build_writing(mode, t), encoding="utf-8")
        (ASSETS / f"quant-overview-{mode}.svg").write_text(build_quant(mode, t, nav_series), encoding="utf-8")

        for uid, ak, title, eye, l1, l2, tag, tw in ai_cards:
            (ASSETS / f"{uid}-{mode}.svg").write_text(
                build_mini_card(uid, mode, t, 362, 164, ak, title, eye, l1, l2, tag, tw),
                encoding="utf-8",
            )
        for uid, ak, title, eye, l1, l2, tag, tw in game_row1:
            (ASSETS / f"{uid}-{mode}.svg").write_text(
                build_mini_card(uid, mode, t, 548, 154, ak, title, eye, l1, l2, tag, tw),
                encoding="utf-8",
            )
        for uid, ak, title, eye, l1, l2, tag, tw in game_row2:
            (ASSETS / f"{uid}-{mode}.svg").write_text(
                build_mini_card(uid, mode, t, 362, 164, ak, title, eye, l1, l2, tag, tw),
                encoding="utf-8",
            )

    print(f"Generated {len(list(ASSETS.glob('*.svg')))} SVG files in {ASSETS}")


if __name__ == "__main__":
    main()
