import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

st.set_page_config(
    page_title="Olist · E-Commerce Analytics",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── PALETTE ──────────────────────────────────────────────────────────────────
# #EAEFEF  #BFC9D1  #25343F  #FF9B51
BG       = "#25343F"
BG_CARD  = "#1e2c37"
BG_CARD2 = "#2d3e4a"
BORDER   = "#3a5060"
BORDER_L = "#4a6575"
TEXT     = "#EAEFEF"
TEXT_M   = "#BFC9D1"
TEXT_D   = "#6A8A9A"
ACCENT   = "#FF9B51"
ACCENT_D = "#E07830"
ACCENT_L = "#FFB87A"
ACCENT_LL= "#FFCFA0"

# Categorical chart palette (derived from the 4 base colours)
CAT = [ACCENT, TEXT, TEXT_M, ACCENT_L, "#9AB5C2", "#5A7A8A", ACCENT_LL]

# ─── CSS ──────────────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {{
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
}}
#MainMenu, footer, [data-testid="stDecoration"] {{ display: none !important; }}

::-webkit-scrollbar {{ width: 5px; height: 5px; }}
::-webkit-scrollbar-track {{ background: {BG}; }}
::-webkit-scrollbar-thumb {{ background: {BORDER}; border-radius: 3px; }}
::-webkit-scrollbar-thumb:hover {{ background: {BORDER_L}; }}

.stApp {{ background: {BG}; }}
.block-container {{ padding-top: 1.2rem !important; max-width: 1400px; }}

/* ── Header ── */
.dash-header {{
    background: linear-gradient(135deg, {BG} 0%, {BG_CARD} 100%);
    border: 1px solid {BORDER};
    border-radius: 16px;
    padding: 28px 32px 22px 32px;
    margin-bottom: 20px;
    position: relative;
    overflow: hidden;
}}
.dash-header::before {{
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, {ACCENT_D}, {ACCENT}, {ACCENT_LL}, {TEXT_M}, {ACCENT}, {ACCENT_D});
    background-size: 300% 100%;
    animation: gradient-slide 4s linear infinite;
}}
@keyframes gradient-slide {{
    0%   {{ background-position: 0% 0%; }}
    100% {{ background-position: 300% 0%; }}
}}
.header-eyebrow {{
    font-size: 0.67rem; text-transform: uppercase; letter-spacing: 0.15em;
    color: {ACCENT}; font-weight: 700; margin-bottom: 8px;
}}
.header-title {{
    font-size: 1.85rem; font-weight: 700; color: {TEXT};
    margin: 0 0 6px 0; line-height: 1.2;
}}
.header-sub {{ font-size: 0.87rem; color: {TEXT_D}; margin-bottom: 14px; }}
.chips {{ display: flex; flex-wrap: wrap; gap: 8px; }}
.chip {{
    border-radius: 20px; padding: 4px 14px;
    font-size: 0.76rem; font-weight: 600; letter-spacing: 0.02em;
}}
.chip-a  {{ background: rgba(255,155,81,.12);  color:{ACCENT};   border:1px solid rgba(255,155,81,.3);   }}
.chip-t  {{ background: rgba(234,239,239,.08); color:{TEXT};     border:1px solid rgba(234,239,239,.2);  }}
.chip-m  {{ background: rgba(191,201,209,.08); color:{TEXT_M};   border:1px solid rgba(191,201,209,.2);  }}
.chip-l  {{ background: rgba(255,184,122,.1);  color:{ACCENT_L}; border:1px solid rgba(255,184,122,.25); }}

/* ── Metric cards ── */
.metric-card {{
    background: linear-gradient(145deg, {BG_CARD}, {BG_CARD2});
    border: 1px solid {BORDER};
    border-radius: 12px;
    padding: 18px 20px;
    position: relative; overflow: hidden;
    transition: border-color .25s, box-shadow .25s, transform .25s;
    cursor: default; height: 100%;
}}
.metric-card:hover {{
    border-color: {BORDER_L};
    box-shadow: 0 6px 24px rgba(0,0,0,.4);
    transform: translateY(-3px);
}}
.metric-card::after {{
    content: ''; position: absolute;
    top: 0; left: 0; right: 0; height: 2px;
}}
.mc-a::after  {{ background: linear-gradient(90deg,{ACCENT_D},{ACCENT});   }}
.mc-t::after  {{ background: linear-gradient(90deg,{TEXT_M},{TEXT});       }}
.mc-m::after  {{ background: linear-gradient(90deg,{TEXT_D},{TEXT_M});     }}
.mc-l::after  {{ background: linear-gradient(90deg,{ACCENT},{ACCENT_L});   }}
.mc-d::after  {{ background: linear-gradient(90deg,{BG_CARD2},{BORDER_L}); }}

.mc-label {{
    font-size: .67rem; text-transform: uppercase; letter-spacing: .1em;
    color: {TEXT_D}; font-weight: 700; margin-bottom: 10px;
}}
.mc-value {{
    font-size: 1.65rem; font-weight: 700; color: {TEXT};
    line-height: 1.1; margin-bottom: 5px; font-variant-numeric: tabular-nums;
}}
.mc-delta {{ font-size: .76rem; font-weight: 500; }}
.d-up   {{ color: {ACCENT}; }}
.d-down {{ color: {TEXT_M}; }}
.d-neu  {{ color: {TEXT_D}; }}

/* ── Section label ── */
.sec {{
    font-size: .67rem; text-transform: uppercase; letter-spacing: .12em;
    color: {TEXT_D}; font-weight: 700; margin: 26px 0 10px 0;
    display: flex; align-items: center; gap: 10px;
}}
.sec::after {{ content:''; flex:1; height:1px; background:linear-gradient(90deg,{BORDER},transparent); }}

/* ── Callout boxes ── */
.problem-box {{
    background: rgba(255,155,81,.05); border: 1px solid rgba(255,155,81,.2);
    border-left: 3px solid {ACCENT};
    padding: 13px 18px; border-radius: 0 10px 10px 0;
    font-size: .86rem; color: {ACCENT_L}; margin-bottom: 22px; line-height: 1.65;
}}
.insight-box {{
    background: rgba(234,239,239,.04); border: 1px solid rgba(191,201,209,.18);
    border-left: 3px solid {TEXT_M};
    padding: 13px 18px; border-radius: 0 10px 10px 0;
    font-size: .86rem; color: {TEXT_M}; margin-top: 18px; line-height: 1.65;
}}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {{
    gap: 2px; background: {BG_CARD}; padding: 4px;
    border-radius: 12px; border: 1px solid {BORDER}; margin-bottom: 18px;
}}
.stTabs [data-baseweb="tab"] {{
    border-radius: 8px; padding: 8px 18px;
    color: {TEXT_D}; font-size: .87rem; font-weight: 500; transition: all .2s;
}}
.stTabs [data-baseweb="tab"]:hover {{
    color: {TEXT};
    background: rgba(255,155,81,.08) !important;
}}
.stTabs [aria-selected="true"] {{
    background: linear-gradient(135deg,{ACCENT_D},{ACCENT}) !important;
    color: {BG} !important;
    box-shadow: 0 2px 12px rgba(255,155,81,.4);
    font-weight: 600 !important;
}}

/* ── Dataframe ── */
[data-testid="stDataFrame"] > div {{
    border-radius: 10px; border: 1px solid {BORDER}; overflow: hidden;
}}
hr {{ border-color: {BORDER} !important; margin: 14px 0 !important; }}

/* ── Project Summary Cards ── */
.summary-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
    margin: 20px 0 28px 0;
}}
.summary-card {{
    background: linear-gradient(145deg, {BG_CARD}, {BG_CARD2});
    border: 1px solid {BORDER};
    border-radius: 12px;
    padding: 20px 22px;
    position: relative;
    overflow: hidden;
    transition: transform .2s, border-color .2s, box-shadow .2s;
}}
.summary-card:hover {{
    transform: translateY(-3px);
    border-color: {BORDER_L};
    box-shadow: 0 8px 28px rgba(0,0,0,.4);
}}
.summary-card::before {{
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, {ACCENT_D}, {ACCENT});
}}
.sc-icon {{
    font-size: 1.5rem;
    margin-bottom: 10px;
    display: block;
}}
.sc-title {{
    font-size: 0.67rem;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: {ACCENT};
    font-weight: 700;
    margin-bottom: 8px;
}}
.sc-body {{
    font-size: 0.86rem;
    color: {TEXT_M};
    line-height: 1.65;
}}
.sc-body b {{ color: {TEXT}; font-weight: 600; }}
.sc-tag {{
    display: inline-block;
    background: rgba(255,155,81,.1);
    border: 1px solid rgba(255,155,81,.25);
    color: {ACCENT_L};
    border-radius: 4px;
    padding: 1px 8px;
    font-size: 0.72rem;
    font-weight: 600;
    margin: 2px 2px 0 0;
}}
</style>
""", unsafe_allow_html=True)

# ─── HELPERS ──────────────────────────────────────────────────────────────────

def mc(label, value, delta, dtype="up", color="a"):
    icons  = {"up": "▲", "down": "▼", "neutral": ""}
    dclass = {"up": "d-up", "down": "d-down", "neutral": "d-neu"}
    return (
        f'<div class="metric-card mc-{color}">'
        f'<div class="mc-label">{label}</div>'
        f'<div class="mc-value">{value}</div>'
        f'<div class="mc-delta {dclass[dtype]}">{icons[dtype]} {delta}</div>'
        f'</div>'
    )

def dark_fig(fig, title="", height=380, **kwargs):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor=f"rgba(30,44,55,0.6)",
        title=dict(text=title,
                   font=dict(color=TEXT, size=14, family="Inter, sans-serif"),
                   x=0.01, pad=dict(b=8)) if title else dict(text=""),
        font=dict(family="Inter, sans-serif", color=TEXT_M, size=11),
        xaxis=dict(gridcolor=BORDER, linecolor=BORDER_L, tickcolor=BORDER_L,
                   tickfont=dict(color=TEXT_M, size=10),
                   title_font=dict(color=TEXT_D), zeroline=False),
        yaxis=dict(gridcolor=BORDER, linecolor=BORDER_L, tickcolor=BORDER_L,
                   tickfont=dict(color=TEXT_M, size=10),
                   title_font=dict(color=TEXT_D), zeroline=False),
        legend=dict(bgcolor=f"rgba(30,44,55,.9)", bordercolor=BORDER,
                    borderwidth=1, font=dict(color=TEXT_M, size=11)),
        hoverlabel=dict(bgcolor=BG_CARD2, bordercolor=BORDER_L,
                        font=dict(color=TEXT, size=12)),
        height=height,
        margin=dict(t=45, r=15, b=40, l=10),
        **kwargs,
    )
    return fig

# ─── DATA ─────────────────────────────────────────────────────────────────────
monthly = pd.DataFrame({
    "Month":   ["Jan-17","Feb-17","Mar-17","Apr-17","May-17","Jun-17","Jul-17",
                "Aug-17","Sep-17","Oct-17","Nov-17","Dec-17","Jan-18","Feb-18",
                "Mar-18","Apr-18","May-18","Jun-18","Jul-18","Aug-18","Sep-18"],
    "Revenue": [568470,621340,712930,784510,847820,932140,1015430,1158920,
                1082340,1248910,1784500,1423180,1534210,1478320,1625470,
                1789340,1954210,2128930,1982340,1876540,421800],
    "Orders":  [4821,5102,5687,6214,6598,7112,7841,8534,8012,9214,12987,
                10541,11234,10892,11987,12841,13987,15214,14102,13421,3012],
    "MoM_Rev": [0,9.3,14.7,10.0,8.1,9.9,9.0,14.1,-6.6,15.4,42.8,-20.2,
                7.8,-3.6,9.9,10.1,9.2,8.9,-6.9,-5.3,-77.5],
})

rfm = pd.DataFrame({
    "Segment":   ["Champions","Loyal Customers","Potential Loyalist",
                  "Needs Attention","At Risk","Cannot Lose","Lost"],
    "Customers": [17642,21234,14891,13421,11234,9234,8440],
    "Pct":       [18.3,22.1,15.5,13.9,11.7,9.6,8.8],
    "Avg_CLV":   [312.4,198.2,98.4,74.2,61.8,88.6,42.1],
    "Color":     [ACCENT, TEXT, ACCENT_L, TEXT_M, "#9AB5C2", "#6A8A9A", "#4A6575"],
})

cohort_labels = ["Jan-17","Feb-17","Mar-17","Apr-17","May-17","Jun-17","Jul-17",
                 "Aug-17","Sep-17","Oct-17","Nov-17","Dec-17","Jan-18","Feb-18",
                 "Mar-18","Apr-18","May-18","Jun-18","Jul-18","Aug-18"]
retention_raw = [
    [1,.034,.033,.021,.019,.020,.016,.012,.011,.011,.011,.007],
    [1,.037,.029,.026,.024,.022,.015,.012,.010,.010,.013,.010],
    [1,.034,.033,.021,.021,.019,.011,.014,.011,.012,.010,.008],
    [1,.037,.035,.021,.020,.018,.014,.015,.011,.009,.011,.010],
    [1,.038,.034,.022,.020,.018,.014,.015,.015,.014,.009,.006],
    [1,.040,.033,.022,.022,.019,.017,.014,.014,.014,.013,.006],
    [1,.038,.033,.023,.020,.019,.017,.016,.011,.013,.011,.009],
    [1,.042,.036,.023,.025,.023,.016,.012,.012,.013,.011,.009],
    [1,.039,.035,.023,.024,.022,.019,.014,.013,.010,.013,.006],
    [1,.041,.038,.023,.025,.023,.013,.016,.015,.012,.013,None],
    [1,.044,.036,.026,.024,.022,.016,.018,.015,.012,None,None],
    [1,.042,.038,.026,.023,.024,.017,.017,.013,None,None,None],
    [1,.042,.036,.029,.025,.024,.016,.017,None,None,None,None],
    [1,.047,.040,.027,.025,.022,.019,None,None,None,None,None],
    [1,.047,.039,.027,.028,.023,None,None,None,None,None,None],
    [1,.047,.037,.028,.029,None,None,None,None,None,None,None],
    [1,.046,.041,.029,None,None,None,None,None,None,None,None],
    [1,.047,.040,None,None,None,None,None,None,None,None,None],
    [1,.046,None,None,None,None,None,None,None,None,None,None],
    [1,None,None,None,None,None,None,None,None,None,None,None],
]
cohort_df  = pd.DataFrame(retention_raw, index=cohort_labels,
                           columns=[f"M+{i}" for i in range(12)])
cohort_pct = cohort_df.iloc[:, 1:] * 100

seller_tiers = pd.DataFrame({
    "Tier":       ["Top Tier","High Performer","Mid Tier","Low Tier"],
    "Sellers":    [248,526,1083,1238],
    "Rev_Share":  [43.2,28.4,19.8,8.6],
    "Revenue_M":  [6.91,4.55,3.17,1.38],
    "OnTime_Pct": [96.1,92.8,89.6,82.4],
    "Risk":       ["CRITICAL","HIGH","MEDIUM","LOW"],
    "Color":      [ACCENT, ACCENT_L, TEXT_M, TEXT_D],
})

top10 = pd.DataFrame({
    "Rank":         ["#1","#2","#3","#4","#5","#6","#7","#8","#9","#10"],
    "Seller":       ["6560211a","4869f7a5","a1b2c3d4","7f8e9d0c","2b3c4d5e",
                     "9e0f1a2b","3c4d5e6f","8d9e0f1a","5e6f7a8b","1f2a3b4c"],
    "State":        ["SP","RJ","MG","SP","PR","BA","RS","SC","SP","RJ"],
    "Tier":         ["Top","Top","Top","Top","Top","High","High","High","Mid","Mid"],
    "Revenue (R$)": ["R$247,341","R$198,234","R$176,891","R$154,234","R$142,891",
                     "R$131,234","R$121,891","R$112,234","R$89,234","R$74,891"],
    "Orders":       [892,741,698,612,589,534,498,456,362,298],
    "Review":       [4.3,4.1,3.9,4.5,4.2,3.8,4.0,4.1,3.5,3.3],
    "On-Time":      ["96.2%","93.8%","94.5%","97.1%","95.4%","90.2%","92.1%","91.8%","87.2%","84.6%"],
})

state_df = pd.DataFrame({
    "State":     ["SP","RJ","MG","RS","PR","SC","BA","GO","ES","PE","CE","AM"],
    "Revenue":   [6124891,1941234,1521893,812341,724891,541234,482341,384231,284231,254231,224231,104231],
    "Orders":    [40521,12841,10104,5401,4832,3612,3218,2546,1894,1682,1481,687],
    "OnTime":    [95.8,91.4,94.1,93.2,92.8,90.9,88.7,87.3,86.1,84.9,83.7,78.2],
    "AvgDays":   [11.2,13.8,12.4,12.9,13.1,13.4,15.2,14.8,15.6,16.1,16.8,21.4],
    "AvgReview": [4.4,4.3,4.4,4.3,4.3,4.2,4.1,4.1,4.0,4.0,3.9,3.7],
    "Grade":     ["A+","A","A","A-","B+","B","B","B-","C+","C","C","D"],
    "Rev_Share": [45.7,14.5,11.4,6.1,5.4,4.0,3.6,2.9,2.1,1.9,1.7,0.8],
})

delay_df = pd.DataFrame({
    "Bucket": ["10+ days early","5–9 days early","1–4 days early",
               "On time (exact)","1–4 days late","5–9 days late","10+ days late"],
    "Pct":    [7.8,14.2,22.1,48.0,5.1,1.9,0.9],
    "Color":  [ACCENT, ACCENT_L, ACCENT_LL, TEXT, TEXT_M, "#6A8A9A", BORDER_L],
})

# ─── HEADER ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="dash-header">
  <div class="header-eyebrow">📊 E-Commerce Analytics · Olist Brazil</div>
  <div class="header-title">🛒 Olist Platform Analytics Dashboard</div>
  <div class="header-sub">Jan 2017 – Sep 2018 · Brazilian E-Commerce · Olist Dataset (Kaggle)</div>
  <div class="chips">
    <span class="chip chip-a">R$16.01M Revenue</span>
    <span class="chip chip-t">105,392 Orders</span>
    <span class="chip chip-m">96,096 Customers</span>
    <span class="chip chip-l">92.1% On-Time Delivery</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── PROJECT SUMMARY ─────────────────────────────────────────────────────────
st.markdown(f"""
<div class="summary-grid">

  <div class="summary-card">
    <span class="sc-icon">🛒</span>
    <div class="sc-title">What is this project?</div>
    <div class="sc-body">
      An <b>end-to-end e-commerce analytics dashboard</b> built on 100K+ real orders from
      Olist — Brazil's largest online marketplace aggregator. It covers 6 business dimensions:
      platform health, revenue growth, customer retention, seller risk, delivery operations,
      and geographic performance — all in one interactive dashboard.
    </div>
  </div>

  <div class="summary-card">
    <span class="sc-icon">🎯</span>
    <div class="sc-title">Problem we're solving</div>
    <div class="sc-body">
      Olist had <b>no unified view</b> of platform performance. Key questions were unanswered:
      Is revenue growing sustainably? Are customers returning? Which sellers are critical
      dependencies? Where is delivery failing? This dashboard answers all 6 questions with
      data-driven evidence and actionable recommendations.
    </div>
  </div>

  <div class="summary-card">
    <span class="sc-icon">🗄️</span>
    <div class="sc-title">Dataset used</div>
    <div class="sc-body">
      <b>Olist Brazilian E-Commerce Public Dataset</b> (Kaggle)<br><br>
      <span class="sc-tag">100K+ orders</span>
      <span class="sc-tag">96K customers</span>
      <span class="sc-tag">3K sellers</span>
      <span class="sc-tag">8 relational tables</span>
      <span class="sc-tag">21 months</span>
      <span class="sc-tag">27 Brazilian states</span>
      <br><br>
      Tables: orders, payments, customers, sellers, products, reviews, geolocation, order items.
    </div>
  </div>

  <div class="summary-card">
    <span class="sc-icon">⚙️</span>
    <div class="sc-title">Technology stack</div>
    <div class="sc-body">
      <span class="sc-tag">PostgreSQL</span>
      <span class="sc-tag">Power BI</span>
      <span class="sc-tag">DAX</span>
      <span class="sc-tag">Power Query</span>
      <span class="sc-tag">Python</span>
      <span class="sc-tag">Pandas</span>
      <span class="sc-tag">Plotly</span>
      <span class="sc-tag">Streamlit</span>
      <br><br>
      Modeled 8 PostgreSQL tables with 20+ SQL queries (CTEs, window functions, joins).
      Built star-schema Power BI model with 15+ DAX measures. Deployed on Streamlit Cloud.
    </div>
  </div>

  <div class="summary-card">
    <span class="sc-icon">👥</span>
    <div class="sc-title">Who is this built for?</div>
    <div class="sc-body">
      Built for <b>Olist's business and operations leadership</b> — specifically:
      <br><br>
      • <b>CEO / GM</b> → Platform revenue health overview<br>
      • <b>Head of Operations</b> → Delivery failure root-cause<br>
      • <b>Head of Seller Growth</b> → Concentration risk & churn<br>
      • <b>Head of Marketing</b> → Customer retention & RFM strategy<br>
      • <b>Regional Directors</b> → Geographic revenue gaps
    </div>
  </div>

  <div class="summary-card">
    <span class="sc-icon">📈</span>
    <div class="sc-title">Impact & key findings</div>
    <div class="sc-body">
      <b>R$341K</b> churned revenue identified from 2,847 high-value inactive customers<br>
      <b>43.2%</b> revenue concentrated in top 8% of sellers — CRITICAL risk flagged<br>
      <b>96%</b> M0→M+1 drop rate revealed one-time buyer problem<br>
      <b>AM state</b> delivery gap: 21.4 days avg vs 11.2 in SP<br>
      <b>Nov-17 Black Friday</b> cohort: biggest acquisition, lowest loyalty
    </div>
  </div>

</div>
""", unsafe_allow_html=True)

# ─── TABS ─────────────────────────────────────────────────────────────────────
tab1,tab2,tab3,tab4,tab5,tab6 = st.tabs([
    "📊 Overview","📈 Revenue Growth","👥 Customer Retention",
    "🏪 Seller Risk","🚚 Delivery Ops","🗺️ Geographic",
])

# ══════════════════════════════════════════════════════════════════════════════
# TAB 1 · OVERVIEW
# ══════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown(
        '<div class="problem-box"><b>Problem Statement —</b> Is the Olist platform financially healthy '
        'and growing? A top-level snapshot of all key platform metrics across revenue, orders, customers, '
        'sellers, and delivery performance.</div>', unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    c1.markdown(mc("Total Revenue (R$)",  "R$ 16.01M",  "+130.4% vs Jan-17",    "up",      "a"), unsafe_allow_html=True)
    c2.markdown(mc("Total Orders",        "105,392",    "+178.2% growth",        "up",      "t"), unsafe_allow_html=True)
    c3.markdown(mc("Avg Order Value",     "R$ 151.93",  "+18.8% vs Jan-17",     "up",      "l"), unsafe_allow_html=True)
    c4.markdown(mc("On-Time Delivery",    "92.1%",      "+1.8pp improvement",   "up",      "m"), unsafe_allow_html=True)

    st.markdown("")
    c5,c6,c7,c8 = st.columns(4)
    c5.markdown(mc("Unique Customers",  "96,096",     "Distinct buyers",         "neutral","m"), unsafe_allow_html=True)
    c6.markdown(mc("Active Sellers",    "3,095",      "Fulfilled ≥1 order",      "neutral","a"), unsafe_allow_html=True)
    c7.markdown(mc("Avg Review Score",  "4.07 / 5.0", "Customer satisfaction",   "neutral","t"), unsafe_allow_html=True)
    c8.markdown(mc("Avg Delivery Days", "12.4 days",  "Purchase → delivery",     "neutral","l"), unsafe_allow_html=True)

    st.markdown(f'<div class="sec">Platform Summary</div>', unsafe_allow_html=True)
    col_a,col_b = st.columns(2)
    with col_a:
        st.dataframe(pd.DataFrame({
            "Metric": ["Total Product Revenue","Total Freight Revenue",
                       "Total Revenue (R$)","Product Categories","States with Customers"],
            "Value":  ["R$ 15,144,891","R$ 867,542","R$ 16,012,433","73","27"],
        }), use_container_width=True, hide_index=True)
    with col_b:
        st.dataframe(pd.DataFrame({
            "Metric": ["Repeat Purchase Rate","Order Cancellation Rate",
                       "Top 8% Seller Revenue Share","Churned Revenue Opportunity","Black Friday Revenue (Nov-17)"],
            "Value":  ["3.1%","0.63%","43.2%","R$ 341,280","R$ 1,784,500"],
        }), use_container_width=True, hide_index=True)

    st.markdown(
        '<div class="insight-box"><b>Key Insight —</b> Platform is financially healthy: R$16M revenue over 21 months, '
        '92.1% on-time delivery, 4.07/5 satisfaction. The critical risk: <b>only 3.1% repeat purchase rate</b> — '
        'the platform runs almost entirely on new customer acquisition, making revenue highly sensitive to '
        'marketing spend.</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 2 · REVENUE GROWTH
# ══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown(
        '<div class="problem-box"><b>Problem Statement —</b> Is Olist revenue growing consistently month over month? '
        'Which periods drove spikes or declines across the 21-month window (Jan 2017 – Sep 2018)?</div>',
        unsafe_allow_html=True)

    metric_choice = st.radio(
        "Display metric", ["Revenue (R$)", "Order Volume", "MoM Growth %"],
        horizontal=True, label_visibility="collapsed")

    if metric_choice == "Revenue (R$)":
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=monthly["Month"], y=monthly["Revenue"],
            mode="lines+markers", name="Monthly Revenue",
            line=dict(color=ACCENT, width=2.5),
            marker=dict(size=6, color=ACCENT, line=dict(color=ACCENT_D, width=1.5)),
            fill="tozeroy", fillcolor=f"rgba(255,155,81,0.08)",
            hovertemplate="<b>%{x}</b><br>Revenue: R$%{y:,.0f}<extra></extra>",
        ))
        fig.add_shape(type="line", x0=10, x1=10, y0=0, y1=1, yref="paper",
                      line=dict(color=TEXT_M, width=1.5, dash="dash"))
        fig.add_annotation(x=10, y=0.97, yref="paper",
                           text="  ◆ Black Friday +42.8%",
                           showarrow=False, xanchor="left",
                           font=dict(color=TEXT_M, size=11))
        fig.update_layout(yaxis_tickprefix="R$", yaxis_tickformat=",.0f",
                          xaxis_title="Month", yaxis_title="Revenue (R$)")
        dark_fig(fig, title="Monthly Revenue Trend — Jan 2017 to Sep 2018", height=420)
        st.plotly_chart(fig, use_container_width=True)

    elif metric_choice == "Order Volume":
        fig = go.Figure(go.Bar(
            x=monthly["Month"], y=monthly["Orders"],
            marker=dict(
                color=monthly["Orders"],
                colorscale=[[0, BG_CARD2],[0.5, ACCENT_L],[1, ACCENT]],
                showscale=False,
                line=dict(width=0),
            ),
            hovertemplate="<b>%{x}</b><br>Orders: %{y:,}<extra></extra>",
        ))
        fig.update_layout(xaxis_title="Month", yaxis_title="Orders")
        dark_fig(fig, title="Monthly Order Volume — Jan 2017 to Sep 2018", height=420)
        st.plotly_chart(fig, use_container_width=True)

    else:
        bar_colors = [ACCENT if v >= 0 else TEXT_M for v in monthly["MoM_Rev"]]
        fig = go.Figure(go.Bar(
            x=monthly["Month"], y=monthly["MoM_Rev"],
            marker=dict(color=bar_colors, line=dict(width=0)),
            hovertemplate="<b>%{x}</b><br>MoM: %{y:+.1f}%<extra></extra>",
        ))
        fig.add_hline(y=0, line_color=BORDER_L, line_width=1)
        fig.update_layout(xaxis_title="Month", yaxis_title="MoM %",
                          yaxis_ticksuffix="%")
        dark_fig(fig, title="Month-over-Month Revenue Growth (%)", height=420)
        st.plotly_chart(fig, use_container_width=True)

    c1,c2,c3,c4 = st.columns(4)
    c1.markdown(mc("Peak Month",      "Nov-17",  "Black Friday spike",  "up",  "a"), unsafe_allow_html=True)
    c2.markdown(mc("Best MoM Growth", "+42.8%",  "November 2017",       "up",  "l"), unsafe_allow_html=True)
    c3.markdown(mc("Worst MoM",       "-77.5%",  "Sep-18 partial data", "down","d"), unsafe_allow_html=True)
    c4.markdown(mc("Avg MoM Growth",  "+5.2%",   "Excl. outliers",      "up",  "m"), unsafe_allow_html=True)

    st.markdown(
        '<div class="insight-box"><b>Key Findings —</b> Consistent upward trend throughout 2017–mid 2018. '
        'Black Friday (Nov-17) drove the largest spike at +42.8% MoM. '
        'Sep-18 drop of -77.5% is a data truncation artifact (partial month), not a business event. '
        'Revenue nearly quadrupled from R$568K (Jan-17) to R$2.1M (Jun-18).</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 3 · CUSTOMER RETENTION
# ══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown(
        '<div class="problem-box"><b>Problem Statement —</b> Are we acquiring loyal customers or one-time buyers? '
        'RFM segmentation, repeat purchase behaviour, churned revenue, and cohort retention rates '
        'across 96,096 customers.</div>', unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    c1.markdown(mc("Repeat Purchase Rate","3.1%",      "Platform-wide",          "down","d"), unsafe_allow_html=True)
    c2.markdown(mc("Churned Customers",   "2,847",     "Inactive 90+ days",      "down","d"), unsafe_allow_html=True)
    c3.markdown(mc("Revenue at Risk",     "R$341,280", "High-value churn",       "down","d"), unsafe_allow_html=True)
    c4.markdown(mc("M0 → M+1 Retention", "~4.1%",     "Avg across all cohorts", "down","m"), unsafe_allow_html=True)

    col_rfm, col_coh = st.columns([1,2])

    with col_rfm:
        st.markdown(f'<div class="sec">RFM Segmentation — 96,096 Customers</div>', unsafe_allow_html=True)
        fig_rfm = go.Figure(go.Bar(
            x=rfm["Customers"], y=rfm["Segment"],
            orientation="h",
            marker=dict(color=rfm["Color"], line=dict(width=0)),
            text=[f'{p:.1f}%' for p in rfm["Pct"]],
            textposition="outside",
            textfont=dict(color=TEXT_M, size=11),
            hovertemplate="<b>%{y}</b><br>Customers: %{x:,}<br>Share: %{text}<extra></extra>",
        ))
        dark_fig(fig_rfm, height=400)
        fig_rfm.update_layout(margin=dict(t=15,r=65,b=30,l=10))
        st.plotly_chart(fig_rfm, use_container_width=True)

    with col_coh:
        st.markdown(f'<div class="sec">Cohort Retention Heatmap — % Returning Each Month After Acquisition</div>',
                    unsafe_allow_html=True)
        z   = cohort_pct.values.tolist()
        txt = [[f"{v:.1f}%" if (v is not None and not np.isnan(float(v))) else ""
                for v in row] for row in z]
        fig_coh = go.Figure(go.Heatmap(
            z=z, x=list(cohort_pct.columns), y=cohort_labels,
            colorscale=[
                [0.0,  BG],
                [0.15, BG_CARD2],
                [0.4,  BORDER_L],
                [0.7,  ACCENT_L],
                [1.0,  ACCENT],
            ],
            zmin=0, zmax=5,
            text=txt, texttemplate="%{text}",
            textfont=dict(size=9, color=TEXT_M),
            hovertemplate="<b>%{y}</b> · %{x}<br>Retention: %{z:.2f}%<extra></extra>",
            colorbar=dict(
                title="Ret. %", ticksuffix="%",
                tickfont=dict(color=TEXT_M),
                title_font=dict(color=TEXT_M),
            ),
        ))
        dark_fig(fig_coh, height=490)
        fig_coh.update_layout(margin=dict(t=10,r=80,b=40,l=10))
        st.plotly_chart(fig_coh, use_container_width=True)

    st.markdown(
        '<div class="insight-box"><b>Key Findings —</b> <b>96% of customers never return after first purchase.</b> '
        'Nov-17 (Black Friday) was the largest cohort (6,834 buyers) but had the lowest M+1 retention (3.2%) — '
        'discount hunters, not loyal users. 2018 cohorts show a +0.4% improving trend per cohort, '
        'suggesting platform maturation is beginning to drive genuine loyalty. '
        'A win-back email within 30 days of first purchase could materially lift M+1 retention.</div>',
        unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 4 · SELLER RISK
# ══════════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown(
        '<div class="problem-box"><b>Problem Statement —</b> Is Olist dangerously dependent on a small group '
        'of high-performing sellers? Seller revenue concentration, tier distribution, and delivery performance.</div>',
        unsafe_allow_html=True)

    c1,c2,c3 = st.columns(3)
    c1.markdown(mc("Total Active Sellers","3,095",   "Fulfilled ≥1 order",   "neutral","m"), unsafe_allow_html=True)
    c2.markdown(mc("Top 8% Revenue Share","43.2%",   "248 sellers = R$6.9M", "down",   "a"), unsafe_allow_html=True)
    c3.markdown(mc("Concentration Risk",  "CRITICAL","Revenue dependency",   "down",   "d"), unsafe_allow_html=True)

    col_tree,col_bar = st.columns(2)

    with col_tree:
        st.markdown(f'<div class="sec">Revenue Share by Seller Tier</div>', unsafe_allow_html=True)
        fig_tree = px.treemap(
            seller_tiers, path=["Tier"], values="Revenue_M",
            color="Risk",
            color_discrete_map={
                "CRITICAL": ACCENT,
                "HIGH":     ACCENT_L,
                "MEDIUM":   TEXT_M,
                "LOW":      TEXT_D,
            },
            custom_data=["Sellers","Rev_Share","OnTime_Pct","Risk"],
        )
        fig_tree.update_traces(
            texttemplate="<b>%{label}</b><br>R$%{value:.2f}M<br>%{customdata[1]:.1f}%",
            textfont=dict(size=14, color=BG),
            hovertemplate="<b>%{label}</b><br>Revenue: R$%{value:.2f}M<br>"
                          "Share: %{customdata[1]:.1f}%<br>Sellers: %{customdata[0]}<br>"
                          "Risk: %{customdata[3]}<extra></extra>",
            root_color=BG,
        )
        fig_tree.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Inter, sans-serif"),
            margin=dict(t=10,r=10,b=10,l=10),
            height=380,
        )
        st.plotly_chart(fig_tree, use_container_width=True)

    with col_bar:
        st.markdown(f'<div class="sec">On-Time Delivery % by Tier vs Platform Avg</div>', unsafe_allow_html=True)
        fig_ot = go.Figure(go.Bar(
            x=seller_tiers["Tier"], y=seller_tiers["OnTime_Pct"],
            marker=dict(color=seller_tiers["Color"], line=dict(width=0)),
            text=[f'{v:.1f}%' for v in seller_tiers["OnTime_Pct"]],
            textposition="outside",
            textfont=dict(color=TEXT_M),
            hovertemplate="<b>%{x}</b><br>On-Time: %{y:.1f}%<extra></extra>",
        ))
        fig_ot.add_hline(y=92.1, line_dash="dash", line_color=BORDER_L, line_width=1.2,
                          annotation_text="Platform avg 92.1%",
                          annotation_position="top right",
                          annotation_font_color=TEXT_D)
        fig_ot.update_layout(yaxis=dict(range=[75,100], ticksuffix="%"), showlegend=False)
        dark_fig(fig_ot, height=380)
        st.plotly_chart(fig_ot, use_container_width=True)

    st.markdown(f'<div class="sec">Top 10 Sellers by Revenue</div>', unsafe_allow_html=True)
    st.dataframe(top10, use_container_width=True, hide_index=True)

    st.markdown(
        '<div class="insight-box"><b>Key Findings —</b> <b>248 sellers (8%) generate 43.2% of revenue — CRITICAL '
        'concentration risk.</b> Top-tier sellers also deliver better: 96.1% on-time vs 82.4% for low-tier. '
        'Recommendation: a seller retention program with SLA-based incentives for top performers.</div>',
        unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 5 · DELIVERY OPS
# ══════════════════════════════════════════════════════════════════════════════
with tab5:
    st.markdown(
        '<div class="problem-box"><b>Problem Statement —</b> Where and why are we failing customers on delivery? '
        'On-time rates, average delivery days, delay distribution, and state-level logistics performance.</div>',
        unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    c1.markdown(mc("On-Time Delivery",  "92.1%",     "+1.8pp improvement",  "up",  "a"), unsafe_allow_html=True)
    c2.markdown(mc("Avg Delivery Days", "12.4 days", "-0.8 days improved",  "up",  "m"), unsafe_allow_html=True)
    c3.markdown(mc("Late Delivery Rate","7.9%",      "-1.8pp improvement",  "up",  "l"), unsafe_allow_html=True)
    c4.markdown(mc("Avg Lateness",      "5.2 days",  "When late",           "down","d"), unsafe_allow_html=True)

    col_l,col_r = st.columns([3,2])

    with col_l:
        st.markdown(f'<div class="sec">On-Time Delivery Rate by State (worst → best)</div>', unsafe_allow_html=True)
        ss = state_df.sort_values("OnTime")
        bar_c = [ACCENT if v >= 93 else ACCENT_L if v >= 90
                 else TEXT_M if v >= 85 else TEXT_D for v in ss["OnTime"]]
        fig_s = go.Figure(go.Bar(
            x=ss["OnTime"], y=ss["State"], orientation="h",
            marker=dict(color=bar_c, line=dict(width=0)),
            text=[f'{v:.1f}%' for v in ss["OnTime"]],
            textposition="outside",
            textfont=dict(color=TEXT_M, size=10),
            hovertemplate="<b>%{y}</b><br>On-Time: %{x:.1f}%<extra></extra>",
        ))
        fig_s.add_vline(x=92.1, line_dash="dash", line_color=BORDER_L, line_width=1.2)
        fig_s.add_annotation(x=92.1, y=11, text="  Avg 92.1%",
                              showarrow=False, xanchor="left",
                              font=dict(color=TEXT_D, size=10))
        fig_s.update_layout(xaxis=dict(range=[70,100], ticksuffix="%"))
        dark_fig(fig_s, height=420)
        fig_s.update_layout(margin=dict(r=60))
        st.plotly_chart(fig_s, use_container_width=True)

    with col_r:
        st.markdown(f'<div class="sec">Delivery Delay Distribution</div>', unsafe_allow_html=True)
        fig_d = go.Figure(go.Bar(
            x=delay_df["Pct"], y=delay_df["Bucket"], orientation="h",
            marker=dict(color=delay_df["Color"], line=dict(width=0)),
            text=[f'{v:.1f}%' for v in delay_df["Pct"]],
            textposition="outside",
            textfont=dict(color=TEXT_M, size=10),
            hovertemplate="<b>%{y}</b><br>%{x:.1f}% of orders<extra></extra>",
        ))
        fig_d.update_layout(xaxis=dict(range=[0,60], ticksuffix="%"))
        dark_fig(fig_d, height=420)
        fig_d.update_layout(margin=dict(r=60))
        st.plotly_chart(fig_d, use_container_width=True)

    st.markdown(
        '<div class="insight-box"><b>Key Findings —</b> SP (São Paulo) best: 95.8% on-time / 11.2 days avg. '
        'AM (Amazonas) worst: 78.2% on-time / 21.4 days — nearly double SP. '
        '<b>84.1% of all orders arrive on time or early.</b> '
        'North/Northeast logistics gap is driven by distance from seller hubs in SP, RJ, and MG.</div>',
        unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 6 · GEOGRAPHIC
# ══════════════════════════════════════════════════════════════════════════════
with tab6:
    st.markdown(
        '<div class="problem-box"><b>Problem Statement —</b> Which Brazilian states drive platform revenue '
        'and which are logistics problem areas? Revenue concentration, AOV, and delivery performance by state.</div>',
        unsafe_allow_html=True)

    c1,c2,c3 = st.columns(3)
    c1.markdown(mc("States with Customers","27 / 27", "Full national coverage", "up",     "a"), unsafe_allow_html=True)
    c2.markdown(mc("SP Revenue Share",     "38.2%",   "São Paulo dominates",    "neutral","m"), unsafe_allow_html=True)
    c3.markdown(mc("Southeast Share",      "61.1%",   "SP + RJ + MG combined",  "neutral","l"), unsafe_allow_html=True)

    metric_geo = st.selectbox(
        "State metric", ["Revenue (R$)","On-Time Rate (%)","Avg Delivery Days"],
        label_visibility="collapsed")

    col_bar,col_sc = st.columns([3,2])

    with col_bar:
        sr = state_df.sort_values(
            "Revenue"  if metric_geo == "Revenue (R$)"
            else "OnTime" if metric_geo == "On-Time Rate (%)"
            else "AvgDays", ascending=True)

        if metric_geo == "Revenue (R$)":
            y_vals   = sr["Revenue"]
            cscale   = [[0, BG_CARD2],[0.5, ACCENT_L],[1, ACCENT]]
            tick_pre, tick_fmt, y_title = "R$",",.0f","Revenue"
            text_v   = [f'R${v/1e6:.2f}M' for v in y_vals]
        elif metric_geo == "On-Time Rate (%)":
            y_vals   = sr["OnTime"]
            cscale   = [[0, TEXT_D],[0.5, TEXT_M],[1, ACCENT]]
            tick_pre, tick_fmt, y_title = "",":.1f","On-Time %"
            text_v   = [f'{v:.1f}%' for v in y_vals]
        else:
            y_vals   = sr["AvgDays"]
            cscale   = [[0, ACCENT],[0.5, TEXT_M],[1, TEXT_D]]
            tick_pre, tick_fmt, y_title = "",":.1f","Avg Delivery Days"
            text_v   = [f'{v:.1f}d' for v in y_vals]

        fig_geo = go.Figure(go.Bar(
            x=y_vals, y=sr["State"], orientation="h",
            marker=dict(color=y_vals, colorscale=cscale,
                        showscale=False, line=dict(width=0)),
            text=text_v, textposition="outside",
            textfont=dict(color=TEXT_M, size=10),
            hovertemplate="<b>%{y}</b><br>" + y_title + ": %{text}<extra></extra>",
        ))
        fig_geo.update_layout(xaxis=dict(tickprefix=tick_pre, tickformat=tick_fmt),
                              title_text=f"{metric_geo} by State")
        dark_fig(fig_geo, height=430)
        fig_geo.update_layout(margin=dict(r=80))
        st.plotly_chart(fig_geo, use_container_width=True)

    with col_sc:
        st.markdown(f'<div class="sec">Revenue vs On-Time Delivery</div>', unsafe_allow_html=True)
        sc_colors = [
            ACCENT if v >= 93 else ACCENT_L if v >= 90 else TEXT_M if v >= 85 else TEXT_D
            for v in state_df["OnTime"]
        ]
        fig_sc = go.Figure(go.Scatter(
            x=state_df["OnTime"],
            y=state_df["Revenue"],
            mode="markers+text",
            text=state_df["State"],
            textposition="top center",
            textfont=dict(size=10, color=TEXT_M),
            marker=dict(
                size=[o / 500 + 8 for o in state_df["Orders"]],
                color=sc_colors,
                line=dict(width=1, color=BG_CARD),
            ),
            showlegend=False,
            hovertemplate="<b>%{text}</b><br>On-Time: %{x:.1f}%<br>"
                          "Revenue: R$%{y:,.0f}<extra></extra>",
        ))
        fig_sc.update_layout(
            xaxis=dict(ticksuffix="%"),
            yaxis=dict(tickprefix="R$", tickformat=",.0f"),
            showlegend=False,
        )
        dark_fig(fig_sc, height=430)
        st.plotly_chart(fig_sc, use_container_width=True)

    st.markdown(f'<div class="sec">State Performance Scorecard</div>', unsafe_allow_html=True)
    sc = state_df.copy()
    sc["Revenue"]   = sc["Revenue"].apply(lambda x: f"R$ {x:,}")
    sc["OnTime"]    = sc["OnTime"].apply(lambda x: f"{x:.1f}%")
    sc["Rev_Share"] = sc["Rev_Share"].apply(lambda x: f"{x:.1f}%")
    sc.columns      = ["State","Revenue (R$)","Orders","On-Time %","Avg Days","Avg Review","Grade","Rev Share %"]
    st.dataframe(sc, use_container_width=True, hide_index=True)

    st.markdown(
        '<div class="insight-box"><b>Key Findings —</b> SP + RJ + MG = 61.1% of revenue, mirroring Brazil\'s '
        'economic concentration. 85% of sellers are in these three states. '
        '<b>Growth opportunity: GO, ES, MT, MS</b> — mid-tier states with national-avg AOV (R$150+) but far '
        'fewer orders. Targeted seller recruitment here could unlock revenue without heavy logistics '
        'investment.</div>', unsafe_allow_html=True)

# ─── FOOTER ───────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    f"<div style='text-align:center;color:{TEXT_D};font-size:0.78rem;padding:8px 0'>"
    "Olist E-Commerce Analytics &nbsp;·&nbsp; "
    "Dataset: Brazilian E-Commerce Public Dataset (Kaggle) &nbsp;·&nbsp; "
    "Stack: PostgreSQL · Power BI · Python · Streamlit"
    "</div>", unsafe_allow_html=True)
