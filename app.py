import html
import json
import random
from collections import Counter
from pathlib import Path
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="LUXE SCENT AI",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

if "theme" not in st.session_state:
    st.session_state.theme = "dark"
if "light_palette" not in st.session_state:
    st.session_state.light_palette = "Rose Quartz"
if "show_drops" not in st.session_state:
    st.session_state.show_drops = True
if "wardrobe" not in st.session_state:
    st.session_state.wardrobe = []


def save_wardrobe(items: list[str]) -> None:
    # Stored per-visitor in st.session_state so public users have private shelves.
    st.session_state.wardrobe = sorted(set(items))

LIGHT_PASTELS = {
    "Rose Quartz": {
        "bg": "#FDF7FA", "surface": "#FFFFFF", "surface_alt": "#F9EAF0",
        "accent": "#D16D93", "accent_strong": "#B65279",
        "border": "rgba(209, 109, 147, 0.28)", "pill_bg": "rgba(209, 109, 147, 0.14)",
    },
    "Sage Mist": {
        "bg": "#F5FAF6", "surface": "#FFFFFF", "surface_alt": "#E7F3EA",
        "accent": "#5C9470", "accent_strong": "#467958",
        "border": "rgba(92, 148, 112, 0.28)", "pill_bg": "rgba(92, 148, 112, 0.14)",
    },
    "Lavender Silk": {
        "bg": "#F8F6FD", "surface": "#FFFFFF", "surface_alt": "#EDE7FA",
        "accent": "#8569C4", "accent_strong": "#6D51AE",
        "border": "rgba(133, 105, 196, 0.28)", "pill_bg": "rgba(133, 105, 196, 0.14)",
    },
    "Champagne Peach": {
        "bg": "#FEF8F4", "surface": "#FFFFFF", "surface_alt": "#FAECE2",
        "accent": "#D17E56", "accent_strong": "#B7663F",
        "border": "rgba(209, 126, 86, 0.28)", "pill_bg": "rgba(209, 126, 86, 0.14)",
    },
    "Sky Mist": {
        "bg": "#F4F9FE", "surface": "#FFFFFF", "surface_alt": "#E5F0FA",
        "accent": "#5B8EC2", "accent_strong": "#4574A6",
        "border": "rgba(91, 142, 194, 0.28)", "pill_bg": "rgba(91, 142, 194, 0.14)",
    },
    "Burnished Gold": {
        "bg": "#FAF7F2", "surface": "#FFFFFF", "surface_alt": "#F2ECE1",
        "accent": "#A67C37", "accent_strong": "#8C6526",
        "border": "rgba(166, 124, 55, 0.25)", "pill_bg": "rgba(166, 124, 55, 0.12)",
    },
}

is_dark = st.session_state.theme == "dark"

if is_dark:
    t = {
        "bg": "#09090D", "surface": "#12121A", "surface_alt": "#1A1A26",
        "border": "rgba(216, 184, 120, 0.24)", "text": "#F5F4F8", "muted": "#A29FA9",
        "accent": "#E2C07D", "accent_strong": "#F2D596", "accent_text": "#0D0D12",
        "shadow": "0 18px 45px rgba(0, 0, 0, 0.55)", "pill_bg": "rgba(226, 192, 125, 0.13)",
    }
else:
    p = LIGHT_PASTELS[st.session_state.light_palette]
    t = {
        "bg": p["bg"], "surface": p["surface"], "surface_alt": p["surface_alt"],
        "border": p["border"], "text": "#18171C", "muted": "#67636E",
        "accent": p["accent"], "accent_strong": p["accent_strong"], "accent_text": "#FFFFFF",
        "shadow": "0 14px 36px rgba(24, 23, 28, 0.07)", "pill_bg": p["pill_bg"],
    }

# ---------------------------------------------------------------------------
# Clean Modern CSS (High-Contrast Inputs & Friendly Buttons)
# ---------------------------------------------------------------------------
st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Syne:wght@700;800&family=Inter:wght@400;500;600&display=swap');

:root {{
    --luxe-bg: {t['bg']};
    --luxe-surface: {t['surface']};
    --luxe-surface-alt: {t['surface_alt']};
    --luxe-border: {t['border']};
    --luxe-text: {t['text']};
    --luxe-muted: {t['muted']};
    --luxe-accent: {t['accent']};
    --luxe-accent-strong: {t['accent_strong']};
    --luxe-accent-text: {t['accent_text']};
}}

.stApp {{
    background-color: var(--luxe-bg);
    color: var(--luxe-text);
    font-family: 'Inter', sans-serif;
}}

h1 {{
    font-family: 'Syne', sans-serif !important;
    color: var(--luxe-accent) !important;
    letter-spacing: -0.02em;
}}

h2, h3, .genz-heading {{
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--luxe-accent) !important;
    letter-spacing: -0.01em;
}}

header[data-testid="stHeader"] {{
    background: transparent !important;
}}

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] strong,
[data-testid="stMarkdownContainer"] em,
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p,
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p,
[data-testid="stSlider"] p,
[data-testid="stThumbValue"],
[data-testid="stTickBarMin"],
[data-testid="stTickBarMax"],
.stRadio label,
.stRadio label p,
.stCheckbox label,
.stCheckbox label p,
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] *,
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] * {{
    color: var(--luxe-text) !important;
}}

/* Expander headers & body in all states */
[data-testid="stExpander"] {{
    background-color: var(--luxe-surface) !important;
    border: 1px solid var(--luxe-border) !important;
    border-radius: 18px !important;
}}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary span,
[data-testid="stExpander"] summary svg {{
    background-color: var(--luxe-surface) !important;
    color: var(--luxe-text) !important;
    fill: var(--luxe-text) !important;
}}

/* Info / Success / Warning banners */
[data-testid="stAlert"],
[data-testid="stAlertContainer"],
[data-testid="stNotification"],
[data-baseweb="notification"] {{
    background-color: var(--luxe-surface-alt) !important;
    color: var(--luxe-text) !important;
    border: 1px solid var(--luxe-border) !important;
    border-radius: 14px !important;
}}
[data-testid="stAlert"] *,
[data-testid="stAlertContainer"] *,
[data-testid="stNotification"] *,
[data-baseweb="notification"] * {{
    color: var(--luxe-text) !important;
}}
[data-testid="stAlert"] strong,
[data-testid="stAlertContainer"] strong,
[data-baseweb="notification"] strong {{
    color: var(--luxe-accent) !important;
}}

/* Dialog / Pop-up modals */
[role="dialog"] {{
    background-color: var(--luxe-surface) !important;
    color: var(--luxe-text) !important;
    border: 1px solid var(--luxe-border) !important;
}}
[role="dialog"] h1, [role="dialog"] h2, [role="dialog"] h3, [role="dialog"] p {{
    color: var(--luxe-text) !important;
}}

/* High-contrast dropdowns, multiselects, pills & inputs */
[data-baseweb="select"] > div {{
    background-color: var(--luxe-surface) !important;
    color: var(--luxe-text) !important;
    border: 1.5px solid var(--luxe-border) !important;
    border-radius: 14px !important;
}}
[data-baseweb="select"] span,
[data-baseweb="select"] input,
[data-baseweb="select"] svg {{
    color: var(--luxe-text) !important;
    fill: var(--luxe-text) !important;
}}
[data-baseweb="popover"],
[data-baseweb="menu"],
ul[role="listbox"] {{
    background-color: var(--luxe-surface) !important;
    color: var(--luxe-text) !important;
    border: 1px solid var(--luxe-border) !important;
}}
li[role="option"] {{
    background-color: var(--luxe-surface) !important;
    color: var(--luxe-text) !important;
}}
li[role="option"]:hover,
li[role="option"][aria-selected="true"] {{
    background-color: var(--luxe-surface-alt) !important;
    color: var(--luxe-accent) !important;
}}
[data-baseweb="tag"] {{
    background-color: var(--luxe-accent) !important;
    color: var(--luxe-accent-text) !important;
    border-radius: 999px !important;
}}
[data-baseweb="tag"] span,
[data-baseweb="tag"] svg {{
    color: var(--luxe-accent-text) !important;
    fill: var(--luxe-accent-text) !important;
}}
input[type="text"],
textarea {{
    background-color: var(--luxe-surface) !important;
    color: var(--luxe-text) !important;
    border: 1.5px solid var(--luxe-border) !important;
    border-radius: 12px !important;
}}
input::placeholder,
textarea::placeholder {{
    color: var(--luxe-muted) !important;
    opacity: 1 !important;
}}

.bento-hero {{
    background: radial-gradient(circle at top right, {t['pill_bg']}, transparent 55%),
                linear-gradient(135deg, {t['surface']} 0%, {t['surface_alt']} 100%);
    border: 1px solid {t['border']};
    border-radius: 24px;
    padding: 1.35rem 1.8rem;
    box-shadow: {t['shadow']};
    margin-bottom: 0.85rem;
}}

.bento-stat {{
    background: {t['surface']};
    border: 1px solid {t['border']};
    border-radius: 18px;
    padding: 0.75rem 1rem;
    text-align: center;
    box-shadow: {t['shadow']};
}}
.bento-stat-num {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.25rem;
    font-weight: 700;
    color: {t['accent']};
}}
.bento-stat-lbl {{
    font-size: 0.72rem;
    color: {t['muted']};
    text-transform: uppercase;
    letter-spacing: 0.08em;
}}

.luxe-badge {{
    display: inline-block;
    padding: 0.22rem 0.72rem;
    border-radius: 999px;
    background: {t['pill_bg']};
    border: 1px solid {t['border']};
    color: {t['accent']};
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    margin-bottom: 0.4rem;
}}

.luxe-card {{
    background: {t['surface']};
    border: 1px solid {t['border']};
    border-radius: 20px;
    padding: 1.15rem 1.3rem;
    box-shadow: {t['shadow']};
    margin-bottom: 0.5rem;
}}

.luxe-pyramid {{
    background: {t['surface_alt']};
    border: 1px solid {t['border']};
    border-radius: 14px;
    padding: 0.65rem 0.85rem;
    font-size: 0.8rem;
    line-height: 1.55;
    margin-top: 0.5rem;
}}

.luxe-muted {{
    color: {t['muted']} !important;
    font-size: 0.88rem;
}}

/* Bigger, Well-Defined Buttons */
div.stButton > button {{
    background: linear-gradient(135deg, {t['accent']} 0%, {t['accent_strong']} 100%);
    color: {t['accent_text']} !important;
    border: 2px solid {t['accent_strong']};
    border-radius: 16px;
    padding: 0.85rem 1.75rem;
    min-height: 52px;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 1.05rem;
    letter-spacing: 0.02em;
    box-shadow: 0 6px 18px {t['pill_bg']};
    transition: transform 0.14s ease, box-shadow 0.14s ease, opacity 0.14s ease;
}}
div.stButton > button:hover:not(:disabled) {{
    transform: translateY(-2px);
    box-shadow: 0 10px 26px {t['pill_bg']};
}}
div.stButton > button:disabled {{
    background: {t['surface_alt']} !important;
    color: {t['muted']} !important;
    border: 2px solid {t['border']} !important;
    opacity: 0.8;
    box-shadow: none;
}}
div.stButton > button p {{
    color: inherit !important;
    font-size: 1.05rem !important;
    font-weight: 700 !important;
}}

/* Larger, Defined Navigation & Radio Pills */
.stRadio [role="radiogroup"] label {{
    background: {t['surface']} !important;
    border: 1.5px solid {t['border']} !important;
    border-radius: 14px !important;
    padding: 0.45rem 0.95rem !important;
    margin-right: 0.35rem !important;
}}

[data-testid="stExpander"] {{
    background-color: {t['surface']};
    border: 1px solid {t['border']};
    border-radius: 18px;
}}

hr {{
    border-color: {t['border']} !important;
}}
</style>
""",
    unsafe_allow_html=True,
)


@st.cache_data
def load_perfumes() -> pd.DataFrame:
    df = pd.read_csv("perfumes.csv")
    for col in [
        "name", "brand", "family", "gender", "top_notes", "heart_notes",
        "base_notes", "occasion", "season", "concentration",
        "quality_tier", "sentiment", "image_url", "fragrantica_url", "description",
    ]:
        if col in df.columns:
            df[col] = df[col].fillna("").astype(str)
    if "gender" not in df.columns:
        df["gender"] = "Unisex"
    if "rating" in df.columns:
        df["rating"] = pd.to_numeric(df["rating"], errors="coerce").fillna(4.0).round(2)
    else:
        df["rating"] = 4.0
    if "votes" in df.columns:
        df["votes"] = pd.to_numeric(df["votes"], errors="coerce").fillna(0).astype(int)
    else:
        df["votes"] = 0
    if "price" in df.columns:
        df["price"] = pd.to_numeric(df["price"], errors="coerce").fillna(85).astype(int)
    df["label"] = df["name"] + " — " + df["brand"] + " (" + df["family"] + ", £" + df["price"].astype(str) + ")"
    return df


perfumes_df = load_perfumes()


@st.cache_data
def get_top_notes(df: pd.DataFrame, top_n: int = 60) -> list[str]:
    counts: Counter[str] = Counter()
    for col in ("top_notes", "heart_notes", "base_notes"):
        for val in df[col].head(3000):
            for part in str(val).split(","):
                clean = part.strip()
                if clean:
                    counts[clean] += 1
    return sorted([note for note, _ in counts.most_common(top_n)])


ALL_COMMON_NOTES = get_top_notes(perfumes_df)

# ---------------------------------------------------------------------------
# Simple Plain-English Perfumery Helpers
# ---------------------------------------------------------------------------
FAMILY_WEIGHT = {
    "Oud": 10, "Leather": 9, "Amber": 8, "Woody": 7, "Spicy": 6,
    "Vanilla": 6, "Musky": 5, "Sweet": 4, "Floral": 3, "Fresh": 2, "Citrus": 1,
}

COMPLEMENTARY_FAMILIES = {
    "Oud": {"Floral", "Amber", "Spicy", "Vanilla", "Woody"},
    "Leather": {"Vanilla", "Citrus", "Spicy", "Woody", "Floral"},
    "Amber": {"Floral", "Citrus", "Vanilla", "Woody", "Spicy"},
    "Woody": {"Citrus", "Fresh", "Floral", "Spicy", "Vanilla", "Amber"},
    "Spicy": {"Vanilla", "Citrus", "Woody", "Amber", "Floral"},
    "Vanilla": {"Spicy", "Citrus", "Floral", "Leather", "Woody", "Oud"},
    "Musky": {"Floral", "Citrus", "Fresh", "Woody", "Vanilla"},
    "Sweet": {"Woody", "Spicy", "Leather", "Citrus", "Vanilla"},
    "Floral": {"Woody", "Amber", "Oud", "Musky", "Vanilla", "Citrus"},
    "Fresh": {"Woody", "Citrus", "Musky", "Floral"},
    "Citrus": {"Woody", "Amber", "Vanilla", "Musky", "Fresh", "Floral"},
}

VIBE_SIGNATURES = {
    "🍋 Fresh & Clean": {"families": {"Fresh", "Citrus", "Musky"}, "notes": {"bergamot", "neroli", "musk", "white musk", "lemon", "lavender"}},
    "🍦 Sweet & Cozy": {"families": {"Vanilla", "Sweet", "Amber"}, "notes": {"vanilla", "tonka bean", "caramel", "coconut", "almond", "sandalwood"}},
    "🪵 Woody & Bold": {"families": {"Woody", "Leather", "Oud", "Spicy"}, "notes": {"leather", "patchouli", "tobacco", "incense", "vetiver", "cedar"}},
    "🌹 Floral & Soft": {"families": {"Floral", "Musky", "Sweet"}, "notes": {"rose", "jasmine", "peony", "iris", "orange blossom", "violet"}},
    "🔥 Date Night / Stand Out": {"families": {"Amber", "Oud", "Spicy", "Vanilla"}, "notes": {"saffron", "amber", "vanilla", "oud", "tonka bean", "cardamom"}},
    "🌊 Beach & Summer": {"families": {"Fresh", "Citrus"}, "notes": {"sea salt", "bergamot", "mint", "grapefruit", "marine", "lemon"}},
}

RITUAL_NOTES = {
    "Woody": ("Cedar & Clean Herbs", "Warm Sandalwood & Shea"),
    "Amber": ("Warm Amber & Citrus", "Cozy Vanilla & Amber"),
    "Fresh": ("Mint, Green Tea & Sea Salt", "Aloe & Clean Musk"),
    "Sweet": ("Sweet Pear & Berry", "Soft Vanilla & Cashmere"),
    "Musky": ("Fresh Linen & Citrus", "Clean Skin Musk"),
    "Floral": ("Rosewater & Orange Blossom", "Jasmine & Soft Almond"),
    "Spicy": ("Warm Spice & Pepper", "Spiced Amber & Cedar"),
    "Vanilla": ("Creamy Coconut & Citrus", "Warm Vanilla & Shea"),
    "Oud": ("Saffron & Rosewater", "Smoky Wood & Sandalwood"),
    "Citrus": ("Fresh Lemon & Orange", "Neroli & Light Wood"),
    "Leather": ("Black Pepper & Citrus", "Warm Suede & Sandalwood"),
}


def row_notes(row: pd.Series, col: str) -> str:
    return row.get(col) or row.get("heart_notes") or "balanced scents"


def extract_notes(row: pd.Series) -> set[str]:
    notes = set()
    for col in ("top_notes", "heart_notes", "base_notes"):
        for part in str(row.get(col, "")).split(","):
            clean = part.strip().lower()
            if clean:
                notes.add(clean)
    return notes


def estimate_performance(row: pd.Series) -> tuple[str, str]:
    conc = str(row.get("concentration", "")).lower()
    weight = FAMILY_WEIGHT.get(row.get("family", "Woody"), 5)
    base_hours = 9.5 if "extrait" in conc else (7.5 if "parfum" in conc else 5.5)
    hours = max(3.0, min(12.0, round(base_hours + (weight - 5) * 0.35, 1)))
    strength = "Strong (People notice it)" if weight >= 7 else ("Medium (Just right)" if weight >= 4 else "Light & Close")
    return f"Lasts ~{hours:g} hrs", strength


def add_to_wardrobe(label: str) -> None:
    if label and label not in st.session_state.wardrobe:
        st.session_state.wardrobe.append(label)
        save_wardrobe(st.session_state.wardrobe)


def remove_from_wardrobe(label: str) -> None:
    if label in st.session_state.wardrobe:
        st.session_state.wardrobe.remove(label)
        save_wardrobe(st.session_state.wardrobe)


def clear_wardrobe() -> None:
    st.session_state.wardrobe = []
    save_wardrobe([])


def bottle_visual_html(row: pd.Series) -> str:
    img_url = str(row.get("image_url", "")).strip()
    if img_url:
        return (
            f'<img src="{html.escape(img_url)}" alt="{html.escape(row["name"])}" '
            f'style="width:58px; height:76px; object-fit:contain; border-radius:12px; '
            f'background:#FFFFFF; padding:3px; border:1px solid {t["border"]}; flex-shrink:0;" '
            f'onerror="this.style.display=\'none\';" />'
        )
    return (
        f'<div style="width:56px; height:74px; border-radius:12px; background:{t["surface_alt"]}; '
        f'border:1px solid {t["border"]}; display:flex; align-items:center; justify-content:center; '
        f'font-size:1.5rem; flex-shrink:0;">🧴</div>'
    )


def render_perfume_card(
    row: pd.Series,
    badge_text: str | None = None,
    show_wardrobe_btn: bool = False,
    key_prefix: str = "card",
    idx_suffix: int = 0,
) -> None:
    longevity, strength = estimate_performance(row)
    badge = badge_text or f"{row.get('gender', 'Unisex')} • {row['family']} • £{int(row['price'])}"
    rating_val = row.get("rating", 4.0)
    votes_val = int(row.get("votes", 0))
    sentiment = row.get("sentiment", "👍 Well-Liked")
    frag_url = str(row.get("fragrantica_url", "")).strip()
    frag_link_html = (
        f'<a href="{html.escape(frag_url)}" target="_blank" '
        f'style="display:inline-block; padding:5px 12px; border-radius:999px; background:{t["pill_bg"]}; '
        f'border:1px solid {t["border"]}; color:{t["accent"]}; font-size:0.78rem; font-weight:600; text-decoration:none;">'
        f'🔗 More Info on Fragrantica ↗</a>'
        if frag_url else ""
    )
    bottle_html = bottle_visual_html(row)
    st.markdown(
        f"""
        <div class="luxe-card">
            <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:12px;">
                <div style="flex:1; min-width:0;">
                    <div class="luxe-badge">{html.escape(badge)}</div>
                    <h3 style="margin:0.1rem 0;">{html.escape(row['name'])}</h3>
                    <p class="luxe-muted" style="margin-bottom:0.3rem;">
                        {html.escape(row['brand'])} • £{int(row['price'])}
                    </p>
                </div>
                {bottle_html}
            </div>
            <p style="font-size:0.8rem; margin-bottom:0.25rem;">
                <strong>★ {rating_val}/5</strong> ({votes_val:,} reviews) • {html.escape(sentiment)}
            </p>
            <p class="luxe-muted" style="font-size:0.77rem; margin-bottom:0.4rem;">
                ⏱️ {html.escape(longevity)} &nbsp;|&nbsp; 💨 {html.escape(strength)}
            </p>
            <div class="luxe-pyramid">
                <div><strong>1️⃣ First Spray:</strong> {html.escape(row['top_notes'] or '—')}</div>
                <div><strong>2️⃣ Main Smell (1 hr):</strong> {html.escape(row['heart_notes'] or '—')}</div>
                <div><strong>3️⃣ Stays All Day:</strong> {html.escape(row['base_notes'] or '—')}</div>
            </div>
            <div style="margin-top:0.55rem;">{frag_link_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if show_wardrobe_btn:
        lbl = row["label"]
        in_wardrobe = lbl in st.session_state.wardrobe
        btn_text = "✓ Saved on My Shelf" if in_wardrobe else "+ Save to My Shelf"
        st.button(
            btn_text,
            key=f"shelf_btn_{key_prefix}_{idx_suffix}_{hash(lbl)}",
            disabled=in_wardrobe,
            use_container_width=True,
            on_click=add_to_wardrobe,
            args=(lbl,),
        )


def score_pair(row_a: pd.Series, row_b: pd.Series) -> tuple[int, list[str], list[str]]:
    fam_a, fam_b = row_a["family"], row_b["family"]
    notes_a, notes_b = extract_notes(row_a), extract_notes(row_b)
    shared = sorted(n.title() for n in (notes_a & notes_b))
    reasons = []
    score = 45

    if shared:
        score += min(30, 12 + len(shared) * 6)
        reasons.append(f"They share **{', '.join(shared[:4])}** so they blend smoothly together.")

    if fam_b in COMPLEMENTARY_FAMILIES.get(fam_a, set()):
        score += 22
        reasons.append(f"**{fam_a}** and **{fam_b}** naturally smell great together.")
    elif fam_a == fam_b:
        score += 12
        reasons.append(f"Both are **{fam_a}** scents, so they match easily.")
    else:
        reasons.append(f"**{fam_a}** and **{fam_b}** are very different styles.")

    weight_diff = abs(FAMILY_WEIGHT.get(fam_a, 5) - FAMILY_WEIGHT.get(fam_b, 5))
    if weight_diff >= 3:
        score += 10
        reasons.append("Nice balance: one strong scent on the bottom, one lighter scent on top.")
    elif FAMILY_WEIGHT.get(fam_a, 5) >= 8 and FAMILY_WEIGHT.get(fam_b, 5) >= 8 and not shared:
        score -= 15
        reasons.append("Both are very strong, so they might feel too heavy together.")

    return max(15, min(99, score)), shared, reasons


def analyze_group(selected_rows: list[pd.Series]) -> dict:
    pair_scores, all_shared, all_reasons = [], set(), []
    for i in range(len(selected_rows)):
        for j in range(i + 1, len(selected_rows)):
            sc, shared, reasons = score_pair(selected_rows[i], selected_rows[j])
            pair_scores.append(sc)
            all_shared.update(shared)
            for r in reasons:
                if r not in all_reasons:
                    all_reasons.append(r)

    avg_score = round(sum(pair_scores) / len(pair_scores))
    if len(selected_rows) == 3 and all(FAMILY_WEIGHT.get(r["family"], 5) >= 7 for r in selected_rows):
        avg_score = max(20, avg_score - 12)
        all_reasons.append("Three strong scents at once can be too much—try swapping one for a Fresh or Citrus scent.")

    ordered = sorted(selected_rows, key=lambda r: FAMILY_WEIGHT.get(r["family"], 5), reverse=True)
    verdict = "✅ Great Match!" if avg_score >= 75 else ("👍 Pretty Good" if avg_score >= 60 else "⚠️ Might Clash")
    return {
        "score": avg_score,
        "verdict": verdict,
        "shared_notes": sorted(all_shared),
        "reasons": all_reasons,
        "layer_order": ordered,
    }


def find_best_layer_pair(pool: pd.DataFrame, max_budget: int) -> tuple[pd.Series, pd.Series, int, list[str]]:
    base_candidates = pool[pool["family"].isin(["Oud", "Amber", "Woody", "Leather", "Vanilla", "Musky"])].head(80)
    if base_candidates.empty:
        base_candidates = perfumes_df[perfumes_df["family"].isin(["Oud", "Amber", "Woody", "Leather", "Vanilla", "Musky"])].head(80)

    base_pick = base_candidates.sample(1, random_state=random.randint(1, 9999)).iloc[0]
    remaining_budget = max(20, max_budget - int(base_pick["price"]))
    comp_fams = COMPLEMENTARY_FAMILIES.get(base_pick["family"], {"Citrus", "Fresh", "Floral"})

    top_candidates = perfumes_df[
        (perfumes_df["name"] != base_pick["name"])
        & (perfumes_df["family"].isin(comp_fams))
        & (perfumes_df["price"] <= remaining_budget)
    ].head(120)
    if top_candidates.empty:
        top_candidates = perfumes_df[
            (perfumes_df["name"] != base_pick["name"]) & (perfumes_df["family"].isin(comp_fams))
        ].head(120)

    best_top, best_score, best_shared = top_candidates.iloc[0], -1, []
    for _, cand in top_candidates.sample(min(30, len(top_candidates)), random_state=random.randint(1, 9999)).iterrows():
        sc, shared, _ = score_pair(base_pick, cand)
        if sc > best_score:
            best_score, best_top, best_shared = sc, cand, shared
    return base_pick, best_top, best_score, best_shared


def recommend_complements(anchor: pd.Series, exclude_names: set[str], limit: int = 3) -> list[tuple[pd.Series, int, list[str]]]:
    comp_fams = COMPLEMENTARY_FAMILIES.get(anchor["family"], {"Citrus", "Fresh", "Floral"})
    candidates = perfumes_df[(~perfumes_df["name"].isin(exclude_names)) & (perfumes_df["family"].isin(comp_fams))].head(200)
    scored = []
    for _, cand in candidates.iterrows():
        sc, shared, _ = score_pair(anchor, cand)
        scored.append((cand, sc, shared))
    scored.sort(key=lambda x: (x[1], x[0]["rating"]), reverse=True)
    return scored[:limit]


def find_dupes(target: pd.Series, max_dupe_price: int, min_rating: float = 3.8, limit: int = 3) -> list[tuple[pd.Series, int, list[str]]]:
    target_notes = extract_notes(target)
    pool = perfumes_df[
        (perfumes_df["name"] != target["name"])
        & (perfumes_df["price"] <= max_dupe_price)
        & (perfumes_df["rating"] >= min_rating)
    ]
    results = []
    for _, cand in pool.iterrows():
        cand_notes = extract_notes(cand)
        if not target_notes or not cand_notes:
            continue
        shared = sorted(n.title() for n in (target_notes & cand_notes))
        if not shared:
            continue
        jaccard = len(shared) / len(target_notes | cand_notes)
        fam_bonus = 0.18 if cand["family"] == target["family"] else 0.0
        sim_pct = min(98, round((jaccard * 1.45 + fam_bonus) * 100))
        results.append((cand, sim_pct, shared))
    results.sort(key=lambda x: (x[1], x[0]["rating"], x[0]["votes"]), reverse=True)
    return results[:limit]


# ---------------------------------------------------------------------------
# Header, Bento KPIs & Simple Navigation
# ---------------------------------------------------------------------------
top_left, top_right = st.columns([4.8, 1.6])
with top_right:
    mode_label = "☀️ Light Mode" if is_dark else "🌙 Dark Mode"
    if st.button(mode_label, use_container_width=True, key="theme_toggle"):
        st.session_state.theme = "light" if is_dark else "dark"
        st.rerun()

    if not is_dark:
        selected_palette = st.selectbox(
            "Colour Theme",
            list(LIGHT_PASTELS.keys()),
            index=list(LIGHT_PASTELS.keys()).index(st.session_state.light_palette),
            key="pastel_picker",
        )
        if selected_palette != st.session_state.light_palette:
            st.session_state.light_palette = selected_palette
            st.rerun()

with top_left:
    st.markdown(
        """
        <div class="bento-hero">
            <div class="luxe-badge">✨ LUXE SCENT AI</div>
            <h1 style="margin:0; font-size:2.35rem;">FIND A SCENT YOU LOVE.</h1>
            <p class="luxe-muted" style="margin:0.25rem 0 0 0;">
                Pick a vibe, spin the wheel, check cheap smell-alikes, or test if 2 perfumes mix well.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

b1, b2, b3, b4 = st.columns(4)
b1.markdown(f'<div class="bento-stat"><div class="bento-stat-num">{len(perfumes_df):,}</div><div class="bento-stat-lbl">Perfumes</div></div>', unsafe_allow_html=True)
b2.markdown(f'<div class="bento-stat"><div class="bento-stat-num">{int((perfumes_df["image_url"] != "").sum()):,}</div><div class="bento-stat-lbl">Bottle Photos</div></div>', unsafe_allow_html=True)
b3.markdown(f'<div class="bento-stat"><div class="bento-stat-num">{int(perfumes_df["votes"].sum()):,}</div><div class="bento-stat-lbl">Real Reviews</div></div>', unsafe_allow_html=True)
b4.markdown(f'<div class="bento-stat"><div class="bento-stat-num">{len(st.session_state.wardrobe)}</div><div class="bento-stat-lbl">On My Shelf</div></div>', unsafe_allow_html=True)

st.write("")
page = st.radio(
    "Navigation",
    [
        "⚡ Pick & Spin",
        "💎 Cheap Dupes",
        "🧪 Mix 2–3 Scents",
        "🧳 My Shelf",
    ],
    horizontal=True,
    label_visibility="collapsed",
)

PAGE_GUIDE = {
    "⚡ Pick & Spin": "Pick who it's for, choose a vibe, and spin the wheel or get instant picks.",
    "💎 Cheap Dupes": "Type an expensive perfume to find cheaper ones that smell similar + check if people like them.",
    "🧪 Mix 2–3 Scents": "Pick 2 or 3 perfumes to see if they smell good together (plus a secret game!).",
    "🧳 My Shelf": "Save bottles you own or want to try—start from 0 and build your collection.",
}
st.caption(f"👉 **How this tab works:** {PAGE_GUIDE[page]}")

# ===========================================================================
# PAGE 1: PICK & SPIN (3-Tap Simple Setup + Optional More Filters)
# ===========================================================================
if page == "⚡ Pick & Spin":
    s1, s2, s3 = st.columns([1.3, 1.3, 1.0])
    with s1:
        collection = st.radio("1️⃣ Who is it for?", ["Everyone", "👔 Men", "👗 Women", "✨ Unisex"], horizontal=True)
    with s2:
        vibe = st.selectbox("2️⃣ What vibe do you want?", list(VIBE_SIGNATURES.keys()))
    with s3:
        budget = st.slider("3️⃣ Max price (£)", 20, 450, 150, step=5)

    with st.expander("🔧 More Filters (Optional — Occasion, Notes & Combo Type)", expanded=False):
        f1, f2, f3 = st.columns(3)
        with f1:
            include_unisex = st.checkbox("Include Unisex scents too", value=True, disabled=collection in ("Everyone", "✨ Unisex"))
            occasion = st.selectbox("Where are you wearing it?", ["Any", "Everyday", "Office", "Date Night", "Evening"])
        with f2:
            season = st.selectbox("Weather / Season", ["Any", "Spring", "Summer", "Autumn", "Winter"])
            families = st.multiselect("Specific scent families", ["Woody", "Amber", "Fresh", "Sweet", "Musky", "Floral", "Spicy", "Vanilla", "Oud", "Citrus", "Leather"])
        with f3:
            include_notes = st.multiselect("Must smell like (notes)", ALL_COMMON_NOTES)
            avoid_notes = st.multiselect("Do NOT include (notes)", ALL_COMMON_NOTES)
        choice = st.radio("What should we show below?", ["Individual perfumes", "2-perfume layering combo", "5-step full routine"], horizontal=True)

    with st.expander("📖 What Do Perfume Words Mean? (Quick Guide)", expanded=False):
        st.markdown(
            "- **Bergamot:** Crisp, fresh lemon-orange smell\n"
            "- **Oud:** Deep, rich, smoky wood\n"
            "- **Tonka Bean / Vanilla:** Warm, sweet, cozy cookie smell\n"
            "- **Musk / Ambroxan:** Clean 'just out of the shower' skin smell\n"
            "- **1️⃣ First Spray → 2️⃣ Main Smell → 3️⃣ Stays All Day:** How a perfume changes from morning to night"
        )

    def filter_and_rank_perfumes(df: pd.DataFrame) -> pd.DataFrame:
        filtered = df[df["price"] <= budget].copy()
        if collection == "👔 Men":
            filtered = filtered[filtered["gender"].isin(["Men", "Unisex"] if include_unisex else ["Men"])]
        elif collection == "👗 Women":
            filtered = filtered[filtered["gender"].isin(["Women", "Unisex"] if include_unisex else ["Women"])]
        elif collection == "✨ Unisex":
            filtered = filtered[filtered["gender"] == "Unisex"]

        if families:
            filtered = filtered[filtered["family"].isin(families)]
        if occasion != "Any":
            occ_match = filtered[filtered["occasion"] == occasion]
            if not occ_match.empty:
                filtered = occ_match
        if season != "Any":
            sea_match = filtered[filtered["season"].isin([season, "Any"])]
            if not sea_match.empty:
                filtered = sea_match

        if include_notes:
            req = {n.lower() for n in include_notes}
            filtered = filtered[filtered.apply(lambda r: bool(req & extract_notes(r)), axis=1)]
        if avoid_notes:
            banned = {n.lower() for n in avoid_notes}
            filtered = filtered[filtered.apply(lambda r: not bool(banned & extract_notes(r)), axis=1)]

        if filtered.empty:
            filtered = df[df["price"] <= budget].head(60) if not df[df["price"] <= budget].empty else df.head(60)

        sig = VIBE_SIGNATURES[vibe]

        def vibe_score(row: pd.Series) -> float:
            sc = 10.0 if row["family"] in sig["families"] else 0.0
            sc += len(extract_notes(row) & sig["notes"]) * 4.0
            sc += float(row["rating"]) * 1.5
            return sc

        filtered = filtered.copy()
        filtered["_vibe_score"] = filtered.apply(vibe_score, axis=1)
        return filtered.sort_values(by=["_vibe_score", "votes"], ascending=[False, False])

    filtered_df = filter_and_rank_perfumes(perfumes_df)
    carousel_df = filtered_df.head(250)

    carousel_items = [
        {
            "name": row["name"],
            "brand": row["brand"],
            "family": row["family"],
            "gender": row["gender"],
            "top": row["top_notes"] or "—",
            "heart": row["heart_notes"] or "—",
            "base": row["base_notes"] or "—",
            "price": int(row["price"]),
            "rating": float(row["rating"]),
            "votes": int(row["votes"]),
            "sentiment": row["sentiment"],
            "image_url": row["image_url"],
            "fragrantica": row["fragrantica_url"],
        }
        for _, row in carousel_df.iterrows()
    ]

    st.markdown(
        f"""
        <div style="text-align:center; margin: 0.45rem 0 0.15rem 0;">
            <h2 style="margin-bottom:0.1rem;">Spin the Scent Wheel</h2>
            <p class="luxe-muted" style="margin-top:0;">
                Showing top {len(carousel_items)} of {len(filtered_df):,} matches for <strong>{html.escape(vibe)}</strong>
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    carousel_json = json.dumps(carousel_items)
    carousel_html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8" />
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ background: transparent; font-family: 'Inter', sans-serif; color: {t['text']}; overflow-x: hidden; padding: 6px 4px; }}
  .stage-wrap {{ position: relative; width: 100%; max-width: 1120px; margin: 0 auto; }}
  .controls-bar {{ display: flex; justify-content: center; align-items: center; gap: 12px; margin-bottom: 16px; flex-wrap: wrap; }}
  .btn {{
    cursor: pointer; border: 2px solid {t['border']}; background: {t['surface']}; color: {t['text']};
    border-radius: 16px; padding: 13px 24px; min-height: 48px; font-size: 15.5px; font-weight: 700; transition: all 0.2s ease; box-shadow: {t['shadow']};
  }}
  .btn:hover {{ border-color: {t['accent']}; transform: translateY(-2px); }}
  .btn-spin {{
    background: linear-gradient(135deg, {t['accent']} 0%, {t['accent_strong']} 100%);
    color: {t['accent_text']}; border: 2px solid {t['accent_strong']}; padding: 14px 34px; min-height: 52px; font-size: 16.5px; font-family: 'Space Grotesk', sans-serif;
  }}
  .btn-spin:disabled {{ opacity: 0.65; cursor: wait; }}
  .counter-pill {{
    padding: 6px 14px; border-radius: 999px; background: {t['pill_bg']};
    border: 1px solid {t['border']}; color: {t['accent']}; font-size: 12.5px; font-weight: 600;
  }}
  .carousel-viewport {{ position: relative; height: 380px; display: flex; align-items: center; justify-content: center; perspective: 1200px; overflow: hidden; }}
  .card {{
    position: absolute; width: 345px; min-height: 335px; background: {t['surface']};
    border: 1px solid {t['border']}; border-radius: 24px; padding: 18px 20px; box-shadow: {t['shadow']};
    transition: transform 0.42s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.35s ease, border-color 0.3s ease;
    cursor: pointer; display: flex; flex-direction: column; justify-content: space-between; user-select: none;
  }}
  .card.active {{ border: 1.5px solid {t['accent']}; box-shadow: 0 22px 50px rgba(0, 0, 0, 0.24); z-index: 10; }}
  .card.winner-glow {{ animation: pulseAccent 1.1s ease-out 2; }}
  @keyframes pulseAccent {{
    0% {{ box-shadow: 0 0 0 0 {t['border']}; }}
    70% {{ box-shadow: 0 0 0 22px transparent; }}
    100% {{ box-shadow: 0 22px 50px rgba(0, 0, 0, 0.24); }}
  }}
  .card-head {{ display: flex; justify-content: space-between; gap: 12px; align-items: flex-start; }}
  .bottle-img {{
    width: 64px; height: 84px; object-fit: contain; border-radius: 12px;
    background: #FFFFFF; padding: 4px; border: 1px solid {t['border']}; flex-shrink: 0;
  }}
  .family-tag {{
    display: inline-block; font-size: 10.5px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.08em;
    padding: 4px 10px; border-radius: 999px; background: {t['pill_bg']}; color: {t['accent']}; border: 1px solid {t['border']}; margin-bottom: 6px;
  }}
  .brand {{ font-size: 11.5px; text-transform: uppercase; letter-spacing: 0.1em; color: {t['muted']}; }}
  .title {{ font-family: 'Space Grotesk', sans-serif; font-size: 21px; font-weight: 700; line-height: 1.18; color: {t['text']}; margin: 3px 0 6px 0; }}
  .rating-line {{ font-size: 12px; font-weight: 600; color: {t['accent']}; margin-bottom: 8px; }}
  .notes-box {{ background: {t['surface_alt']}; border-radius: 14px; padding: 10px 12px; font-size: 11.5px; line-height: 1.45; border: 1px solid {t['border']}; }}
  .note-row {{ white-space: nowrap; overflow: hidden; text-overflow: ellipsis; margin-bottom: 3px; }}
  .note-row:last-child {{ margin-bottom: 0; }}
  .note-label {{ color: {t['accent']}; font-weight: 600; margin-right: 4px; }}
  .card-footer {{ display: flex; justify-content: space-between; align-items: center; font-size: 12px; margin-top: 10px; }}
  .frag-btn {{ color: {t['accent']}; font-weight: 600; text-decoration: none; font-size: 11.5px; }}
  .spotlight {{
    margin-top: 12px; background: {t['surface']}; border: 1px solid {t['border']};
    border-radius: 18px; padding: 14px 20px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;
  }}
  .spotlight-title {{ font-family: 'Space Grotesk', sans-serif; font-size: 19px; color: {t['accent']}; font-weight: 700; }}
  .spotlight-meta {{ font-size: 12.5px; color: {t['muted']}; }}
</style>
</head>
<body>
  <div class="stage-wrap">
    <div class="controls-bar">
      <button class="btn" id="prevBtn">◀ Back</button>
      <button class="btn btn-spin" id="spinBtn">🎲 Spin Random Scent</button>
      <button class="btn" id="nextBtn">Next ▶</button>
      <span class="counter-pill" id="counterPill">1 / 1</span>
    </div>
    <div class="carousel-viewport" id="viewport"></div>
    <div class="spotlight">
      <div>
        <div class="spotlight-title" id="spotTitle"></div>
        <div class="spotlight-meta" id="spotMeta"></div>
      </div>
      <div class="spotlight-meta" id="spotNotes" style="max-width: 560px;"></div>
    </div>
  </div>
<script>
  const items = {carousel_json};
  const viewport = document.getElementById("viewport");
  const counterPill = document.getElementById("counterPill");
  const prevBtn = document.getElementById("prevBtn");
  const nextBtn = document.getElementById("nextBtn");
  const spinBtn = document.getElementById("spinBtn");
  const spotTitle = document.getElementById("spotTitle");
  const spotMeta = document.getElementById("spotMeta");
  const spotNotes = document.getElementById("spotNotes");

  let activeIndex = 0;
  let spinning = false;

  function createCardEl(item, idx) {{
    const card = document.createElement("div");
    card.className = "card";
    const imgHtml = item.image_url
      ? `<img class="bottle-img" src="${{item.image_url}}" alt="${{item.name}}" onerror="this.style.display='none';" />`
      : "";
    card.innerHTML = `
      <div>
        <div class="card-head">
          <div style="min-width:0; flex:1;">
            <span class="family-tag">${{item.gender}} • ${{item.family}}</span>
            <div class="brand">${{item.brand}}</div>
            <div class="title">${{item.name}}</div>
          </div>
          ${{imgHtml}}
        </div>
        <div class="rating-line">★ ${{item.rating}}/5 (${{item.votes.toLocaleString()}}) • ${{item.sentiment}}</div>
      </div>
      <div>
        <div class="notes-box">
          <div class="note-row"><span class="note-label">1️⃣ First:</span>${{item.top}}</div>
          <div class="note-row"><span class="note-label">2️⃣ Main:</span>${{item.heart}}</div>
          <div class="note-row"><span class="note-label">3️⃣ All Day:</span>${{item.base}}</div>
        </div>
        <div class="card-footer">
          <span style="font-weight:700; color:{t['accent']};">£${{item.price}}</span>
          <a class="frag-btn" href="${{item.fragrantica}}" target="_blank" onclick="event.stopPropagation();">🔗 Fragrantica Page ↗</a>
        </div>
      </div>
    `;
    card.addEventListener("click", () => {{
      if (!spinning) {{
        activeIndex = idx;
        updatePositions();
      }}
    }});
    return card;
  }}

  function updatePositions(highlightWinner = false) {{
    const total = items.length;
    viewport.innerHTML = "";
    const maxSide = Math.min(3, Math.floor((total - 1) / 2));
    for (let offset = -maxSide; offset <= maxSide; offset++) {{
      const idx = (activeIndex + offset + total) % total;
      const card = createCardEl(items[idx], idx);
      const absOff = Math.abs(offset);
      card.style.opacity = offset === 0 ? 1 : Math.max(0.35, 1 - absOff * 0.28);
      card.style.zIndex = String(10 - absOff);
      card.style.transform = `translateX(${{offset * 248}}px) scale(${{offset === 0 ? 1 : Math.max(0.76, 1 - absOff * 0.12)}}) rotateY(${{offset * -14}}deg)`;
      if (offset === 0) {{
        card.classList.add("active");
        if (highlightWinner) card.classList.add("winner-glow");
      }}
      viewport.appendChild(card);
    }}
    const current = items[activeIndex];
    counterPill.textContent = `${{activeIndex + 1}} / ${{total}}`;
    spotTitle.textContent = `${{current.name}} — ${{current.brand}}`;
    spotMeta.textContent = `${{current.gender}} • ${{current.family}} • £${{current.price}} • ★ ${{current.rating}}/5 (${{current.votes.toLocaleString()}})`;
    spotNotes.innerHTML = `1️⃣ ${{current.top}} · 2️⃣ ${{current.heart}} · 3️⃣ ${{current.base}} ` +
      (current.fragrantica ? `<a href="${{current.fragrantica}}" target="_blank" style="color:{t['accent']}; font-weight:600; text-decoration:none; margin-left:6px;">🔗 Fragrantica ↗</a>` : "");
  }}

  prevBtn.addEventListener("click", () => {{
    if (spinning) return;
    activeIndex = (activeIndex - 1 + items.length) % items.length;
    updatePositions();
  }});

  nextBtn.addEventListener("click", () => {{
    if (spinning) return;
    activeIndex = (activeIndex + 1) % items.length;
    updatePositions();
  }});

  spinBtn.addEventListener("click", () => {{
    if (spinning || items.length < 2) return;
    spinning = true;
    spinBtn.disabled = true;
    spinBtn.textContent = "✨ Spinning...";

    const totalSteps = 26;
    const targetIndex = Math.floor(Math.random() * items.length);
    activeIndex = ((targetIndex - totalSteps) % items.length + items.length) % items.length;
    let step = 0;

    function tick() {{
      activeIndex = (activeIndex + 1) % items.length;
      step++;
      const progress = step / totalSteps;
      updatePositions(step === totalSteps);
      if (step < totalSteps) {{
        setTimeout(tick, 42 + Math.pow(progress, 2.3) * 230);
      }} else {{
        spinning = false;
        spinBtn.disabled = false;
        spinBtn.textContent = "🎲 Spin Random Scent";
      }}
    }}
    tick();
  }});

  updatePositions();
</script>
</body>
</html>
"""
    components.html(carousel_html, height=520, scrolling=False)

    st.divider()
    if st.button("✨ Refresh Best Matches", use_container_width=True):
        st.session_state.show_drops = True
        st.session_state.drop_seed = random.randint(1, 99999)

    if st.session_state.show_drops:
        st.subheader(f"Top Picks for {vibe} (Under £{budget})")
        if choice == "Individual perfumes":
            picks = filtered_df.head(3)
            cols = st.columns(len(picks))
            for idx, (col, (_, row)) in enumerate(zip(cols, picks.iterrows())):
                with col:
                    render_perfume_card(row, show_wardrobe_btn=True, key_prefix="ind", idx_suffix=idx)

        elif choice == "2-perfume layering combo":
            base_pick, top_pick, pair_score, shared_notes = find_best_layer_pair(filtered_df, budget)
            total_cost = int(base_pick["price"]) + int(top_pick["price"])
            bridge_text = ", ".join(shared_notes[:4]) if shared_notes else "Nice contrasting styles"
            st.info(
                f"**Match Score: {pair_score}%** • **What They Share:** {bridge_text} • **Total Cost:** £{total_cost} "
                f"*(Spray #1 first, wait 30 seconds, then spray #2 on top!)*"
            )
            c1, c2 = st.columns(2)
            with c1:
                render_perfume_card(base_pick, badge_text="1️⃣ Spray First (Base)", show_wardrobe_btn=True, key_prefix="l1", idx_suffix=1)
            with c2:
                render_perfume_card(top_pick, badge_text="2️⃣ Spray Second (Top)", show_wardrobe_btn=True, key_prefix="l2", idx_suffix=2)

        else:
            hero_pick = filtered_df.iloc[0]
            gel_notes, lotion_notes = RITUAL_NOTES.get(hero_pick["family"], ("Clean Citrus & Woods", "Warm Amber & Musk"))
            top_echo = hero_pick["top_notes"] or gel_notes
            base_echo = hero_pick["base_notes"] or lotion_notes
            st.markdown(
                f"""
                <div class="luxe-card">
                    <div class="luxe-badge">5-Step All-Day Routine</div>
                    <h3>{html.escape(hero_pick['name'])} by {html.escape(hero_pick['brand'])}</h3>
                    <p class="luxe-muted">{html.escape(hero_pick['gender'])} • {html.escape(hero_pick['family'])} • £{int(hero_pick['price'])}</p>
                    <ol style="line-height:1.7; padding-left:1.2rem;">
                        <li><strong>Shower Gel:</strong> Wash with <em>{html.escape(gel_notes)}</em> so you start fresh.</li>
                        <li><strong>Body Lotion:</strong> Put on <em>{html.escape(lotion_notes)}</em> right after your shower—keeps the smell lasting all day.</li>
                        <li><strong>Deodorant:</strong> Unscented or clean <em>{html.escape(hero_pick['family'].lower())}</em> stick.</li>
                        <li><strong>Aftershave:</strong> Light balm matching <em>{html.escape(top_echo)}</em>.</li>
                        <li><strong>Perfume:</strong> Spray <strong>{html.escape(hero_pick['name'])}</strong> on your neck &amp; wrists (don't rub them together!).</li>
                    </ol>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with st.expander("💑 Couples Match (For Him + For Her)", expanded=False):
        men_pool = perfumes_df[(perfumes_df["gender"] == "Men") & (perfumes_df["price"] <= budget)].head(100)
        women_pool = perfumes_df[(perfumes_df["gender"] == "Women") & (perfumes_df["price"] <= budget)].head(100)
        if not men_pool.empty and not women_pool.empty:
            if st.button("🔄 Pick a New Couple Match", key="his_hers_btn"):
                st.session_state.his_hers_seed = random.randint(1, 99999)
            seed = st.session_state.get("his_hers_seed", 42)
            his_pick = men_pool.sample(1, random_state=seed).iloc[0]
            women_sample = women_pool.sample(min(30, len(women_pool)), random_state=seed)
            best_her, best_duo_score, best_duo_shared = women_sample.iloc[0], -1, []
            for _, w_cand in women_sample.iterrows():
                sc, shared, _ = score_pair(his_pick, w_cand)
                if sc > best_duo_score:
                    best_her, best_duo_score, best_duo_shared = w_cand, sc, shared
            st.info(f"**Match Score: {best_duo_score}%** • **What They Share:** {', '.join(best_duo_shared[:4]) or 'Great contrasting pair'}")
            hc1, hc2 = st.columns(2)
            with hc1:
                render_perfume_card(his_pick, badge_text=f"👔 For Him • £{int(his_pick['price'])}", show_wardrobe_btn=True, key_prefix="him", idx_suffix=1)
            with hc2:
                render_perfume_card(best_her, badge_text=f"👗 For Her • £{int(best_her['price'])}", show_wardrobe_btn=True, key_prefix="her", idx_suffix=2)

    with st.expander(f"📚 Search All {len(perfumes_df):,} Perfumes", expanded=False):
        search_q = st.text_input("Type a perfume name, brand, or smell", value="", placeholder="e.g. Vanilla, Dior, 9 PM...")
        display_df = perfumes_df.drop(columns=["label"], errors="ignore")
        if search_q.strip():
            q = search_q.strip().lower()
            mask = (
                display_df["name"].str.lower().str.contains(q, na=False)
                | display_df["brand"].str.lower().str.contains(q, na=False)
                | display_df["top_notes"].str.lower().str.contains(q, na=False)
                | display_df["heart_notes"].str.lower().str.contains(q, na=False)
                | display_df["base_notes"].str.lower().str.contains(q, na=False)
            )
            display_df = display_df[mask]
        st.dataframe(display_df.head(500), use_container_width=True, hide_index=True)

# ===========================================================================
# PAGE 2: CHEAP DUPES (With Buy/Skip Traffic Light)
# ===========================================================================
elif page == "💎 Cheap Dupes":
    st.markdown(
        """
        <div style="margin-bottom: 0.75rem;">
            <h2 style="margin-bottom:0.2rem;">💎 Find Cheaper Smell-Alikes (Dupes)</h2>
            <p class="luxe-muted" style="margin-top:0;">
                Pick an expensive perfume to see cheaper ones that smell similar—plus a simple Green / Yellow / Red verdict on whether people actually like it.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns([2.0, 1.0, 1.0])
    with c1:
        target_label = st.selectbox(
            "1️⃣ Which expensive perfume do you want to copy?",
            perfumes_df["label"].tolist(),
            index=None,
            placeholder="Start typing a perfume name...",
        )
    with c2:
        max_dupe_price = st.slider("2️⃣ Max price (£)", 20, 250, 65, step=5)
    with c3:
        min_dupe_rating = st.slider("3️⃣ Min rating (★)", 3.0, 4.8, 3.8, step=0.1)

    if target_label is None:
        st.info("👆 Start typing a perfume name above (like **Creed Aventus** or **Baccarat Rouge**) to see cheaper smell-alikes!")
    else:
        target_row = perfumes_df[perfumes_df["label"] == target_label].iloc[0]
        st.subheader("Original Perfume")
        render_perfume_card(target_row, badge_text=f"Original • £{int(target_row['price'])}", show_wardrobe_btn=True, key_prefix="ref", idx_suffix=0)

        dupes = find_dupes(target_row, max_dupe_price=max_dupe_price, min_rating=min_dupe_rating, limit=3)
        st.divider()
        st.subheader(f"Cheaper Alternatives Under £{max_dupe_price}")
        if not dupes:
            st.info("No close matches found under that price—try raising the max price slider.")
        else:
            d_cols = st.columns(len(dupes))
            for idx, (col, (d_row, sim_pct, shared)) in enumerate(zip(d_cols, dupes)):
                savings = int(target_row["price"]) - int(d_row["price"])
                save_txt = f"Save £{savings}" if savings > 0 else f"£{int(d_row['price'])}"
                if sim_pct >= 60 and float(d_row["rating"]) >= 4.0:
                    traffic = "🟢 GREAT BUY"
                elif sim_pct >= 40 and float(d_row["rating"]) >= 3.6:
                    traffic = "🟡 DECENT"
                else:
                    traffic = "🔴 SKIP"
                with col:
                    render_perfume_card(
                        d_row,
                        badge_text=f"{traffic} • {sim_pct}% Similar • {save_txt}",
                        show_wardrobe_btn=True,
                        key_prefix="dupe",
                        idx_suffix=idx,
                    )
                    st.caption(f"**Shared smells:** {', '.join(shared[:5])}")

# ===========================================================================
# PAGE 3: MIX 2-3 SCENTS (+ SECRET SCENT SNAKE)
# ===========================================================================
elif page == "🧪 Mix 2–3 Scents":
    st.markdown(
        """
        <div style="margin-bottom: 0.75rem;">
            <h2 style="margin-bottom:0.2rem;">🧪 Check If Perfumes Mix Well</h2>
            <p class="luxe-muted" style="margin-top:0;">
                Pick 2 or 3 perfumes below to see if they smell good together, what order to spray them in, and better swaps if they clash.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    label_to_idx = {lbl: idx for idx, lbl in enumerate(perfumes_df["label"])}
    selected_labels = st.multiselect(
        "Pick 2 or 3 perfumes:",
        options=perfumes_df["label"].tolist(),
        default=[],
        max_selections=3,
        placeholder="Start typing to pick 2 or 3 perfumes...",
    )

    if len(selected_labels) < 2:
        st.info("👆 Pick at least **2 perfumes** above (up to 3) to see if they match!")
    else:
        selected_rows = [perfumes_df.iloc[label_to_idx[lbl]] for lbl in selected_labels]
        selected_names = {r["name"] for r in selected_rows}

        SECRET_COMBO = {"9 PM", "1 Million", "Ted Baker Tailored"}
        if selected_names == SECRET_COMBO:
            snake_html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ background: transparent; font-family: 'Inter', sans-serif; color: {t['text']}; display: flex; flex-direction: column; align-items: center; padding: 6px; }}
  .hud {{ display: flex; justify-content: space-between; align-items: center; width: 390px; margin-bottom: 10px; font-size: 12.5px; font-weight: 600; gap: 6px; flex-wrap: wrap; }}
  .pill {{ padding: 5px 11px; border-radius: 999px; background: {t['pill_bg']}; border: 1px solid {t['border']}; color: {t['accent']}; }}
  canvas {{ background: {t['surface_alt']}; border: 2px solid {t['accent']}; border-radius: 14px; box-shadow: {t['shadow']}; display: block; }}
  .controls-row {{ display: flex; gap: 10px; align-items: center; margin-top: 10px; }}
  .dpad {{ margin-top: 10px; display: grid; grid-template-columns: repeat(3, 44px); gap: 6px; justify-items: center; }}
  .pad-btn {{ width: 44px; height: 36px; border-radius: 10px; border: 1px solid {t['border']}; background: {t['surface']}; color: {t['text']}; font-weight: 700; cursor: pointer; }}
  .action-btn {{ padding: 8px 16px; border-radius: 999px; border: none; background: linear-gradient(135deg, {t['accent']} 0%, {t['accent_strong']} 100%); color: {t['accent_text']}; font-weight: 600; cursor: pointer; font-size: 13px; }}
</style>
</head>
<body>
  <div class="hud">
    <span class="pill" id="scorePill">Score: 0</span>
    <span class="pill" id="notePill">Note: 🍋 Bergamot</span>
    <span class="pill" id="rankPill">Apprentice</span>
    <span class="pill" id="bestPill">Best: 0</span>
  </div>
  <canvas id="game" width="380" height="320"></canvas>
  <div class="dpad">
    <div></div><button class="pad-btn" onclick="setDir(0,-1)">▲</button><div></div>
    <button class="pad-btn" onclick="setDir(-1,0)">◀</button>
    <button class="pad-btn" onclick="setDir(0,1)">▼</button>
    <button class="pad-btn" onclick="setDir(1,0)">▶</button>
  </div>
  <div class="controls-row">
    <button class="action-btn" onclick="resetGame()">↻ Play Again</button>
    <button class="pad-btn" style="width:auto; padding:0 12px;" id="muteBtn" onclick="toggleMute()">🔊 Sound On</button>
  </div>
<script>
  const canvas = document.getElementById("game");
  const ctx = canvas.getContext("2d");
  const grid = 20, cols = canvas.width / grid, rows = canvas.height / grid;
  const notes = ["🍋 Bergamot", "🌹 Rose", "🍦 Vanilla", "🪵 Oud", "✨ Amber", "🌿 Mint"];
  let snake, dir, nextDir, food, foodNote, score, gameOver, loopId, muted = false;
  let best = Number(localStorage.getItem("luxe_snake_best") || 0);
  document.getElementById("bestPill").textContent = "Best: " + best;

  function playChime(freq) {{
    if (muted) return;
    try {{
      const ac = new (window.AudioContext || window.webkitAudioContext)();
      const osc = ac.createOscillator(), gain = ac.createGain();
      osc.type = "sine"; osc.frequency.setValueAtTime(freq, ac.currentTime);
      gain.gain.setValueAtTime(0.08, ac.currentTime); gain.gain.exponentialRampToValueAtTime(0.001, ac.currentTime + 0.14);
      osc.connect(gain); gain.connect(ac.destination); osc.start(); osc.stop(ac.currentTime + 0.14);
    }} catch (e) {{}}
  }}
  function toggleMute() {{ muted = !muted; document.getElementById("muteBtn").textContent = muted ? "🔇 Muted" : "🔊 Sound On"; }}
  function updateRank() {{
    const el = document.getElementById("rankPill");
    el.textContent = score >= 100 ? "👑 Master Perfumer" : (score >= 50 ? "✨ Nose" : "Apprentice");
  }}
  function spawnFood() {{
    food = {{ x: Math.floor(Math.random() * cols), y: Math.floor(Math.random() * rows) }};
    foodNote = notes[Math.floor(Math.random() * notes.length)];
    document.getElementById("notePill").textContent = "Note: " + foodNote;
  }}
  function resetGame() {{
    snake = [{{ x: 8, y: 8 }}, {{ x: 7, y: 8 }}, {{ x: 6, y: 8 }}];
    dir = {{ x: 1, y: 0 }}; nextDir = {{ x: 1, y: 0 }}; score = 0; gameOver = false;
    document.getElementById("scorePill").textContent = "Score: 0"; updateRank(); spawnFood();
    if (loopId) clearInterval(loopId); loopId = setInterval(step, 115);
  }}
  function setDir(x, y) {{ if (dir.x === -x && dir.y === -y) return; nextDir = {{ x, y }}; }}
  window.addEventListener("keydown", (e) => {{
    const map = {{ ArrowUp:[0,-1], w:[0,-1], W:[0,-1], ArrowDown:[0,1], s:[0,1], S:[0,1], ArrowLeft:[-1,0], a:[-1,0], A:[-1,0], ArrowRight:[1,0], d:[1,0], D:[1,0] }};
    if (map[e.key]) {{ e.preventDefault(); setDir(map[e.key][0], map[e.key][1]); }}
  }});
  function step() {{
    if (gameOver) return;
    dir = nextDir;
    const head = {{ x: snake[0].x + dir.x, y: snake[0].y + dir.y }};
    if (head.x < 0 || head.x >= cols || head.y < 0 || head.y >= rows || snake.some(s => s.x === head.x && s.y === head.y)) {{
      gameOver = true; playChime(210);
      ctx.fillStyle = "rgba(0,0,0,0.55)"; ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.fillStyle = "{t['accent']}"; ctx.font = "bold 22px Inter, sans-serif"; ctx.textAlign = "center";
      ctx.fillText("Game Over!", canvas.width / 2, canvas.height / 2 - 8);
      ctx.fillStyle = "#FFFFFF"; ctx.font = "14px Inter, sans-serif";
      ctx.fillText("Score: " + score + " — Tap Play Again", canvas.width / 2, canvas.height / 2 + 20);
      return;
    }}
    snake.unshift(head);
    if (head.x === food.x && head.y === food.y) {{
      score += 10; playChime(520 + (score % 60) * 4);
      document.getElementById("scorePill").textContent = "Score: " + score; updateRank();
      if (score > best) {{ best = score; localStorage.setItem("luxe_snake_best", best); document.getElementById("bestPill").textContent = "Best: " + best; }}
      spawnFood();
    }} else {{ snake.pop(); }}
    draw();
  }}
  function draw() {{
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "{t['accent']}"; ctx.beginPath();
    ctx.arc(food.x * grid + grid / 2, food.y * grid + grid / 2, grid / 2.4, 0, Math.PI * 2); ctx.fill();
    snake.forEach((seg, i) => {{
      ctx.fillStyle = i === 0 ? "{t['accent_strong']}" : "{t['accent']}";
      ctx.globalAlpha = Math.max(0.4, 1 - i * 0.03);
      ctx.beginPath(); ctx.roundRect(seg.x * grid + 2, seg.y * grid + 2, grid - 4, grid - 4, 5); ctx.fill();
    }});
    ctx.globalAlpha = 1;
  }}
  resetGame();
</script>
</body>
</html>
"""
            if hasattr(st, "dialog"):
                @st.dialog("🐍 Secret Scent Snake Unlocked!")
                def open_snake_modal():
                    st.write("You found the secret 3-scent combo! Hit **100 pts** to become **👑 Master Perfumer**.")
                    components.html(snake_html, height=495, scrolling=False)

                open_snake_modal()
            else:
                st.balloons()
                st.success("🐍 Secret Scent Snake Unlocked!")
                components.html(snake_html, height=495, scrolling=False)

        detail_cols = st.columns(len(selected_rows))
        for idx, (col, row) in enumerate(zip(detail_cols, selected_rows)):
            with col:
                render_perfume_card(row, show_wardrobe_btn=True, key_prefix="lab", idx_suffix=idx)

        analysis = analyze_group(selected_rows)
        score = analysis["score"]

        st.divider()
        m1, m2, m3 = st.columns(3)
        m1.metric("Match Score", f"{score}%")
        m2.metric("Result", analysis["verdict"])
        m3.metric("Total Price", f"£{sum(int(r['price']) for r in selected_rows)}")

        order_names = "  →  ".join(f"**{r['name']}**" for r in analysis["layer_order"])
        st.markdown(f"**How to Spray (Strongest First → Lightest Last):** {order_names}")

        if analysis["shared_notes"]:
            st.success(f"**What They Share:** {', '.join(analysis['shared_notes'])}")
        else:
            st.warning("**No shared notes** — these are two very different styles.")

        for reason in analysis["reasons"]:
            st.write(f"• {reason}")

        if score < 72:
            st.divider()
            st.subheader("💡 Better Matches You Could Try Instead")
            anchor = analysis["layer_order"][0]
            recs = recommend_complements(anchor, exclude_names=selected_names, limit=3)
            rec_cols = st.columns(len(recs))
            for idx, (col, (rec_row, rec_score, rec_shared)) in enumerate(zip(rec_cols, recs)):
                with col:
                    bridge = ", ".join(rec_shared[:3]) if rec_shared else "Great match"
                    render_perfume_card(rec_row, badge_text=f"{rec_score}% Match • {bridge}", show_wardrobe_btn=True, key_prefix="rec", idx_suffix=idx)

# ===========================================================================
# PAGE 4: MY SHELF
# ===========================================================================
else:
    st.markdown(
        """
        <div style="margin-bottom: 0.75rem;">
            <h2 style="margin-bottom:0.2rem;">🧳 My Scent Shelf</h2>
            <p class="luxe-muted" style="margin-top:0;">
                Save bottles you own or want to try. You can keep 0 or as many as you want!
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    add_col, btn_col, clr_col = st.columns([3.0, 1.0, 1.0])
    with add_col:
        to_add = st.selectbox(
            "Add a bottle to your shelf:",
            perfumes_df["label"].tolist(),
            index=None,
            placeholder="Start typing a perfume to add...",
            key="wardrobe_add_select",
        )
    with btn_col:
        st.write("")
        st.write("")
        st.button(
            "➕ Add Bottle",
            use_container_width=True,
            disabled=to_add is None,
            on_click=add_to_wardrobe,
            args=(to_add,),
        )
    with clr_col:
        st.write("")
        st.write("")
        st.button(
            "🧹 Clear Shelf",
            use_container_width=True,
            disabled=len(st.session_state.wardrobe) == 0,
            on_click=clear_wardrobe,
        )

    wardrobe_rows = perfumes_df[perfumes_df["label"].isin(st.session_state.wardrobe)]
    if wardrobe_rows.empty:
        st.info("Your shelf has **0 bottles** right now. Search above or tap **+ Save to My Shelf** on any perfume card!")
    else:
        w1, w2, w3 = st.columns(3)
        w1.metric("Bottles Saved", len(wardrobe_rows))
        w2.metric("Shelf Value", f"£{int(wardrobe_rows['price'].sum())}")
        w3.metric("Favorite Style", wardrobe_rows["family"].mode().iloc[0])

        st.divider()
        w_cols = st.columns(3)
        for idx, (_, w_row) in enumerate(wardrobe_rows.iterrows()):
            with w_cols[idx % 3]:
                render_perfume_card(w_row, show_wardrobe_btn=False, idx_suffix=idx)
                st.button(
                    "🗑️ Remove",
                    key=f"rm_{idx}_{hash(w_row['label'])}",
                    use_container_width=True,
                    on_click=remove_from_wardrobe,
                    args=(w_row["label"],),
                )

        st.divider()
        st.subheader("✨ Best Next Bottle to Add")
        anchor_row = wardrobe_rows.iloc[0]
        next_recs = recommend_complements(anchor_row, exclude_names=set(wardrobe_rows["name"]), limit=3)
        nr_cols = st.columns(len(next_recs))
        for idx, (col, (nr_row, nr_score, _)) in enumerate(zip(nr_cols, next_recs)):
            with col:
                render_perfume_card(nr_row, badge_text=f"{nr_score}% Match w/ {anchor_row['name']}", show_wardrobe_btn=True, key_prefix="next", idx_suffix=idx)
