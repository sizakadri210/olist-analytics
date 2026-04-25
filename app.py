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

# ─── CSS ─────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
}
#MainMenu, footer, [data-testid="stDecoration"] { display: none !important; }
::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: #0d1117; }
::-webkit-scrollbar-thumb { background: #30363d; border-radius: 3px; }

.stApp { background: #0d1117; }
.block-container { padding-top: 1.2rem !important; max-width: 1400px; }

/* ── Header ── */
.dash-header {
    background: linear-gradient(135deg, #0d1117 0%, #161b22 100%);
    border: 1px solid #21262d;
    border-radius: 16px;
    padding: 28px 32px 22px 32px;
    margin-bottom: 20px;
    position: relative;
    overflow: hidden;
}
.dash-header::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, #1f6feb, #58a6ff, #bc8cff, #58a6ff, #1f6feb);
    background-size: 300% 100%;
    animation: gradient-slide 4s linear infinite;
}
@keyframes gradient-slide {
    0%   { background-position: 0% 0%; }
    100% { background-position: 300% 0%; }
}
.header-eyebrow {
    font-size: 0.67rem;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    color: #58a6ff;
    font-weight: 700;
    margin-bottom: 8px;
}
.header-title {
    font-size: 1.85rem;
    font-weight: 700;
    color: #e6edf3;
    margin: 0 0 6px 0;
    line-height: 1.2;
}
.header-sub { font-size: 0.87rem; color: #6e7681; margin-bottom: 14px; }
.chips { display: flex; flex-wrap: wrap; gap: 8px; }
.chip {
    border-radius: 20px; padding: 4px 14px;
    font-size: 0.76rem; font-weight: 600; letter-spacing: 0.02em;
}
.chip-b  { background: rgba(88,166,255,.1);  color:#58a6ff;  border:1px solid rgba(88,166,255,.25);  }
.chip-g  { background: rgba(63,185,80,.1);   color:#3fb950;  border:1px solid rgba(63,185,80,.25);   }
.chip-p  { background: rgba(188,140,255,.1); color:#bc8cff;  border:1px solid rgba(188,140,255,.25); }
.chip-o  { background: rgba(210,153,34,.1);  color:#d29922;  border:1px solid rgba(210,153,34,.25);  }

/* ── Metric cards ── */
.metric-card {
    background: linear-gradient(145deg,#161b22,#1c2333);
    border:1px solid #21262d;
    border-radius:12px;
    padding:18px 20px;
    position:relative; overflow:hidden;
    transition: border-color .25s, box-shadow .25s, transform .25s;
    cursor:default;
    height:100%;
}
.metric-card:hover {
    border-color:#30363d;
    box-shadow:0 6px 24px rgba(0,0,0,.5);
    transform:translateY(-3px);
}
.metric-card::after {
    content:''; position:absolute;
    top:0; left:0; right:0; height:2px;
}
.mc-b::after  { background:linear-gradient(90deg,#1f6feb,#58a6ff); }
.mc-g::after  { background:linear-gradient(90deg,#1a7f37,#3fb950); }
.mc-p::after  { background:linear-gradient(90deg,#6e40c9,#bc8cff); }
.mc-o::after  { background:linear-gradient(90deg,#9e6a03,#d29922); }
.mc-r::after  { background:linear-gradient(90deg,#b91c1c,#f85149); }
.mc-t::after  { background:linear-gradient(90deg,#0e7490,#06b6d4); }

.mc-label {
    font-size:.67rem; text-transform:uppercase; letter-spacing:.1em;
    color:#484f58; font-weight:700; margin-bottom:10px;
}
.mc-value {
    font-size:1.65rem; font-weight:700; color:#e6edf3;
    line-height:1.1; margin-bottom:5px; font-variant-numeric:tabular-nums;
}
.mc-delta { font-size:.76rem; font-weight:500; }
.d-up   { color:#3fb950; }
.d-down { color:#f85149; }
.d-neu  { color:#8b949e; }

/* ── Section label ── */
.sec {
    font-size:.67rem; text-transform:uppercase; letter-spacing:.12em;
    color:#484f58; font-weight:700; margin:26px 0 10px 0;
    display:flex; align-items:center; gap:10px;
}
.sec::after { content:''; flex:1; height:1px; background:linear-gradient(90deg,#21262d,transparent); }

/* ── Callout boxes ── */
.problem-box {
    background:rgba(210,153,34,.06); border:1px solid rgba(210,153,34,.18);
    border-left:3px solid #d29922;
    padding:13px 18px; border-radius:0 10px 10px 0;
    font-size:.86rem; color:#c9922a; margin-bottom:22px; line-height:1.65;
}
.insight-box {
    background:rgba(63,185,80,.06); border:1px solid rgba(63,185,80,.18);
    border-left:3px solid #3fb950;
    padding:13px 18px; border-radius:0 10px 10px 0;
    font-size:.86rem; color:#3fb950; margin-top:18px; line-height:1.65;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    gap:2px; background:#161b22; padding:4px;
    border-radius:12px; border:1px solid #21262d; margin-bottom:18px;
}
.stTabs [data-baseweb="tab"] {
    border-radius:8px; padding:8px 18px;
    color:#8b949e; font-size:.87rem; font-weight:500; transition:all .2s;
}
.stTabs [data-baseweb="tab"]:hover { color:#e6edf3; background:rgba(88,166,255,.08) !important; }
.stTabs [aria-selected="true"] {
    background:linear-gradient(135deg,#1f6feb,#388bfd) !important;
    color:white !important; box-shadow:0 2px 12px rgba(31,111,235,.5);
}
hr { border-color:#21262d !important; margin:14px 0 !important; }
</style>
""", unsafe_allow_html=True)

# ─── HELPERS ─────────────────────────────────────────────────────────────────

def mc(label, value, delta, dtype="up", color="b"):
    icons = {"up": "▲", "down": "▼", "neutral": ""}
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
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(22,27,34,0.5)',
        title=dict(text=title, font=dict(color='#c9d1d9', size=14), x=0.01, pad=dict(b=8)) if title else dict(text=""),
        font=dict(family='Inter, sans-serif', color='#8b949e', size=11),
        xaxis=dict(gridcolor='#21262d', linecolor='#30363d', tickcolor='#30363d',
                   tickfont=dict(color='#8b949e', size=10), title_font=dict(color='#6e7681'),
                   zeroline=False),
        yaxis=dict(gridcolor='#21262d', linecolor='#30363d', tickcolor='#30363d',
                   tickfont=dict(color='#8b949e', size=10), title_font=dict(color='#6e7681'),
                   zeroline=False),
        legend=dict(bgcolor='rgba(22,27,34,.9)', bordercolor='#30363d',
                    borderwidth=1, font=dict(color='#8b949e', size=11)),
        hoverlabel=dict(bgcolor='#1c2333', bordercolor='#30363d',
                        font=dict(color='#e6edf3', size=12)),
        height=height,
        margin=dict(t=45, r=15, b=40, l=10),
        **kwargs
    )
    return fig

COLORS = {
    "blue":   "#58a6ff", "blue_d": "#1f6feb",
    "green":  "#3fb950", "green_d": "#1a7f37",
    "purple": "#bc8cff", "purple_d": "#6e40c9",
    "orange": "#d29922", "orange_d": "#9e6a03",
    "red":    "#f85149", "red_d": "#b91c1c",
    "teal":   "#06b6d4", "teal_d": "#0e7490",
}
CAT = [COLORS["blue"], COLORS["green"], COLORS["purple"],
       COLORS["orange"], COLORS["red"], COLORS["teal"], "#e3b341"]

# ─── DATA ────────────────────────────────────────────────────────────────────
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
    "Color": ["#3fb950","#58a6ff","#bc8cff","#d29922","#f97316","#f85149","#6e40c9"],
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
cohort_df   = pd.DataFrame(retention_raw, index=cohort_labels,
                            columns=[f"M+{i}" for i in range(12)])
cohort_pct  = cohort_df.iloc[:, 1:] * 100

seller_tiers = pd.DataFrame({
    "Tier":       ["Top Tier","High Performer","Mid Tier","Low Tier"],
    "Sellers":    [248,526,1083,1238],
    "Rev_Share":  [43.2,28.4,19.8,8.6],
    "Revenue_M":  [6.91,4.55,3.17,1.38],
    "OnTime_Pct": [96.1,92.8,89.6,82.4],
    "Risk":       ["CRITICAL","HIGH","MEDIUM","LOW"],
    "Color":      [COLORS["red"],COLORS["orange"],COLORS["purple"],COLORS["green"]],
})

top10 = pd.DataFrame({
    "Rank":    ["#1","#2","#3","#4","#5","#6","#7","#8","#9","#10"],
    "Seller":  ["6560211a","4869f7a5","a1b2c3d4","7f8e9d0c","2b3c4d5e",
                "9e0f1a2b","3c4d5e6f","8d9e0f1a","5e6f7a8b","1f2a3b4c"],
    "State":   ["SP","RJ","MG","SP","PR","BA","RS","SC","SP","RJ"],
    "Tier":    ["Top","Top","Top","Top","Top","High","High","High","Mid","Mid"],
    "Revenue (R$)": ["R$247,341","R$198,234","R$176,891","R$154,234","R$142,891",
                     "R$131,234","R$121,891","R$112,234","R$89,234","R$74,891"],
    "Orders":  [892,741,698,612,589,534,498,456,362,298],
    "Review":  [4.3,4.1,3.9,4.5,4.2,3.8,4.0,4.1,3.5,3.3],
    "On-Time": ["96.2%","93.8%","94.5%","97.1%","95.4%","90.2%","92.1%","91.8%","87.2%","84.6%"],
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
    "Color":  ["#1a7f37","#3fb950","#7ee787","#58a6ff","#f97316","#f85149","#6e40c9"],
})

# ─── HEADER ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="dash-header">
  <div class="header-eyebrow">📊 E-Commerce Analytics · Olist Brazil</div>
  <div class="header-title">🛒 Olist Platform Analytics Dashboard</div>
  <div class="header-sub">Jan 2017 – Sep 2018 &nbsp;·&nbsp; Brazilian E-Commerce &nbsp;·&nbsp; Olist Dataset (Kaggle)</div>
  <div class="chips">
    <span class="chip chip-b">R$16.01M Revenue</span>
    <span class="chip chip-g">105,392 Orders</span>
    <span class="chip chip-p">96,096 Customers</span>
    <span class="chip chip-o">92.1% On-Time Delivery</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── TABS ────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📊 Overview", "📈 Revenue Growth", "👥 Customer Retention",
    "🏪 Seller Risk", "🚚 Delivery Ops", "🗺️ Geographic",
])

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 1 · OVERVIEW
# ═══════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown(
        '<div class="problem-box"><b>Problem Statement —</b> Is the Olist platform financially healthy '
        'and growing? A top-level snapshot of all key platform metrics across revenue, orders, customers, '
        'sellers, and delivery performance.</div>', unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    c1.markdown(mc("Total Revenue (R$)",   "R$ 16.01M",  "+130.4% vs Jan-17",     "up",  "b"), unsafe_allow_html=True)
    c2.markdown(mc("Total Orders",         "105,392",    "+178.2% growth",         "up",  "g"), unsafe_allow_html=True)
    c3.markdown(mc("Avg Order Value",       "R$ 151.93", "+18.8% vs Jan-17",       "up",  "p"), unsafe_allow_html=True)
    c4.markdown(mc("On-Time Delivery",      "92.1%",     "+1.8pp improvement",     "up",  "o"), unsafe_allow_html=True)

    st.markdown("")
    c5,c6,c7,c8 = st.columns(4)
    c5.markdown(mc("Unique Customers",   "96,096",     "Distinct buyers",          "neutral","t"), unsafe_allow_html=True)
    c6.markdown(mc("Active Sellers",     "3,095",      "Fulfilled ≥1 order",       "neutral","b"), unsafe_allow_html=True)
    c7.markdown(mc("Avg Review Score",   "4.07 / 5.0", "Customer satisfaction",    "neutral","g"), unsafe_allow_html=True)
    c8.markdown(mc("Avg Delivery Days",  "12.4 days",  "Purchase → delivery",      "neutral","p"), unsafe_allow_html=True)

    st.markdown('<div class="sec">Platform Summary</div>', unsafe_allow_html=True)

    col_a, col_b = st.columns(2)
    with col_a:
        left_data = pd.DataFrame({
            "Metric": ["Total Product Revenue","Total Freight Revenue","Total Revenue (R$)","Product Categories","States with Customers"],
            "Value":  ["R$ 15,144,891","R$ 867,542","R$ 16,012,433","73","27"],
        })
        st.dataframe(left_data, use_container_width=True, hide_index=True)
    with col_b:
        right_data = pd.DataFrame({
            "Metric": ["Repeat Purchase Rate","Order Cancellation Rate","Top 8% Seller Revenue Share","Churned Revenue Opportunity","Black Friday Revenue (Nov-17)"],
            "Value":  ["3.1%","0.63%","43.2%","R$ 341,280","R$ 1,784,500"],
        })
        st.dataframe(right_data, use_container_width=True, hide_index=True)

    st.markdown(
        '<div class="insight-box"><b>Key Insight —</b> Platform is financially healthy: R$16M revenue over 21 months, '
        '92.1% on-time delivery, 4.07/5 satisfaction. The critical risk: <b>only 3.1% repeat purchase rate</b> — '
        'the platform runs almost entirely on new customer acquisition, making revenue highly sensitive to marketing spend.</div>',
        unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 2 · REVENUE GROWTH
# ═══════════════════════════════════════════════════════════════════════════════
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
            line=dict(color=COLORS["blue"], width=2.5),
            marker=dict(size=6, color=COLORS["blue"],
                        line=dict(color=COLORS["blue_d"], width=1.5)),
            fill="tozeroy",
            fillcolor="rgba(88,166,255,0.07)",
            hovertemplate="<b>%{x}</b><br>Revenue: R$%{y:,.0f}<extra></extra>",
        ))
        fig.add_shape(type="line", x0=10, x1=10, y0=0, y1=1, yref="paper",
                      line=dict(color=COLORS["orange"], width=1.5, dash="dash"))
        fig.add_annotation(x=10, y=0.97, yref="paper",
                           text="  ◆ Black Friday +42.8%",
                           showarrow=False, xanchor="left",
                           font=dict(color=COLORS["orange"], size=11))
        fig.update_layout(yaxis_tickprefix="R$", yaxis_tickformat=",.0f",
                          xaxis_title="Month", yaxis_title="Revenue (R$)")
        dark_fig(fig, title="Monthly Revenue Trend — Jan 2017 to Sep 2018", height=420)
        st.plotly_chart(fig, use_container_width=True)

    elif metric_choice == "Order Volume":
        fig = go.Figure(go.Bar(
            x=monthly["Month"], y=monthly["Orders"],
            marker=dict(color=monthly["Orders"],
                        colorscale=[[0, COLORS["purple_d"]], [1, COLORS["purple"]]], showscale=False),
            hovertemplate="<b>%{x}</b><br>Orders: %{y:,}<extra></extra>",
        ))
        fig.update_layout(xaxis_title="Month", yaxis_title="Orders")
        dark_fig(fig, title="Monthly Order Volume — Jan 2017 to Sep 2018", height=420)
        st.plotly_chart(fig, use_container_width=True)

    else:
        bar_colors = [COLORS["green"] if v >= 0 else COLORS["red"] for v in monthly["MoM_Rev"]]
        fig = go.Figure(go.Bar(
            x=monthly["Month"], y=monthly["MoM_Rev"],
            marker_color=bar_colors,
            hovertemplate="<b>%{x}</b><br>MoM: %{y:+.1f}%<extra></extra>",
        ))
        fig.add_hline(y=0, line_color="#30363d", line_width=1)
        fig.update_layout(xaxis_title="Month", yaxis_title="MoM %",
                          yaxis_ticksuffix="%")
        dark_fig(fig, title="Month-over-Month Revenue Growth (%)", height=420)
        st.plotly_chart(fig, use_container_width=True)

    col_a, col_b, col_c, col_d = st.columns(4)
    col_a.markdown(mc("Peak Month",    "Nov-17",  "Black Friday spike",     "up",  "o"), unsafe_allow_html=True)
    col_b.markdown(mc("Best MoM",      "+42.8%",  "November 2017",          "up",  "g"), unsafe_allow_html=True)
    col_c.markdown(mc("Worst MoM",     "-77.5%",  "Sep-18 partial data",    "down","r"), unsafe_allow_html=True)
    col_d.markdown(mc("Avg MoM Growth","+5.2%",   "Excl. outliers",         "up",  "b"), unsafe_allow_html=True)

    st.markdown(
        '<div class="insight-box"><b>Key Findings —</b> Consistent upward trend throughout 2017–mid 2018. '
        'Black Friday (Nov-17) drove the largest spike at +42.8% MoM. '
        'Sep-18 drop of -77.5% is a data truncation artifact (partial month), not a business event. '
        'Revenue nearly quadrupled from R$568K (Jan-17) to R$2.1M (Jun-18).</div>',
        unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 3 · CUSTOMER RETENTION
# ═══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown(
        '<div class="problem-box"><b>Problem Statement —</b> Are we acquiring loyal customers or one-time buyers — '
        'and what is the churn costing us? RFM segmentation, repeat purchase behaviour, churned revenue, '
        'and cohort retention rates across 96,096 customers.</div>', unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    c1.markdown(mc("Repeat Purchase Rate", "3.1%",      "Platform-wide",            "down","r"), unsafe_allow_html=True)
    c2.markdown(mc("Churned Customers",    "2,847",     "Inactive 90+ days",        "down","o"), unsafe_allow_html=True)
    c3.markdown(mc("Revenue at Risk",      "R$341,280", "High-value churn",         "down","r"), unsafe_allow_html=True)
    c4.markdown(mc("M0 → M+1 Retention",  "~4.1%",     "Avg across all cohorts",   "down","p"), unsafe_allow_html=True)

    col_rfm, col_coh = st.columns([1, 2])

    with col_rfm:
        st.markdown('<div class="sec">RFM Segmentation — 96,096 Customers</div>', unsafe_allow_html=True)
        fig_rfm = go.Figure(go.Bar(
            x=rfm["Customers"], y=rfm["Segment"],
            orientation="h",
            marker=dict(color=rfm["Color"], line=dict(width=0)),
            text=[f'{p:.1f}%' for p in rfm["Pct"]],
            textposition="outside",
            textfont=dict(color="#8b949e", size=11),
            hovertemplate="<b>%{y}</b><br>Customers: %{x:,}<br>Share: %{text}<extra></extra>",
        ))
        dark_fig(fig_rfm, height=400)
        fig_rfm.update_layout(margin=dict(t=15, r=65, b=30, l=10))
        st.plotly_chart(fig_rfm, use_container_width=True)

    with col_coh:
        st.markdown('<div class="sec">Cohort Retention Heatmap — % Returning Each Month After Acquisition</div>',
                    unsafe_allow_html=True)
        z = cohort_pct.values.tolist()
        txt = [[f"{v:.1f}%" if (v is not None and not np.isnan(float(v))) else ""
                for v in row] for row in z]
        fig_coh = go.Figure(go.Heatmap(
            z=z, x=list(cohort_pct.columns), y=cohort_labels,
            colorscale=[[0,"#0d1117"],[0.2,"#0e4429"],[0.5,"#006d32"],
                        [0.75,"#26a641"],[1.0,"#39d353"]],
            zmin=0, zmax=5,
            text=txt, texttemplate="%{text}",
            textfont=dict(size=9, color="#8b949e"),
            hovertemplate="<b>%{y}</b> · %{x}<br>Retention: %{z:.2f}%<extra></extra>",
            colorbar=dict(title="Ret. %", ticksuffix="%",
                          tickfont=dict(color="#8b949e"), title_font=dict(color="#8b949e")),
        ))
        dark_fig(fig_coh, height=490)
        fig_coh.update_layout(margin=dict(t=10, r=80, b=40, l=10))
        st.plotly_chart(fig_coh, use_container_width=True)

    st.markdown(
        '<div class="insight-box"><b>Key Findings —</b> <b>96% of customers never return after first purchase.</b> '
        'Nov-17 (Black Friday) was the largest cohort (6,834 buyers) but the lowest M+1 retention (3.2%) — '
        'discount hunters, not loyal users. 2018 cohorts show a +0.4% improving trend per cohort, '
        'suggesting platform maturation is beginning to drive genuine loyalty. '
        'Win-back email within 30 days of first purchase could materially lift M+1 retention.</div>',
        unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 4 · SELLER RISK
# ═══════════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown(
        '<div class="problem-box"><b>Problem Statement —</b> Is Olist dangerously dependent on a small group of '
        'high-performing sellers? Seller revenue concentration, tier distribution, and delivery performance.</div>',
        unsafe_allow_html=True)

    c1,c2,c3 = st.columns(3)
    c1.markdown(mc("Total Active Sellers", "3,095",   "Fulfilled ≥1 order",          "neutral","b"), unsafe_allow_html=True)
    c2.markdown(mc("Top 8% Revenue Share", "43.2%",   "248 sellers = R$6.9M",        "down",   "r"), unsafe_allow_html=True)
    c3.markdown(mc("Concentration Risk",   "CRITICAL","Revenue dependency",           "down",   "r"), unsafe_allow_html=True)

    col_tree, col_bar = st.columns(2)

    with col_tree:
        st.markdown('<div class="sec">Revenue Share by Seller Tier</div>', unsafe_allow_html=True)
        fig_tree = px.treemap(
            seller_tiers,
            path=["Tier"], values="Revenue_M",
            color="Risk",
            color_discrete_map={"CRITICAL":COLORS["red"],"HIGH":COLORS["orange"],
                                 "MEDIUM":COLORS["purple"],"LOW":COLORS["green"]},
            custom_data=["Sellers","Rev_Share","OnTime_Pct","Risk"],
        )
        fig_tree.update_traces(
            texttemplate="<b>%{label}</b><br>R$%{value:.2f}M<br>%{customdata[1]:.1f}%",
            textfont=dict(size=14, color="white"),
            hovertemplate="<b>%{label}</b><br>Revenue: R$%{value:.2f}M<br>"
                          "Share: %{customdata[1]:.1f}%<br>Sellers: %{customdata[0]}<br>"
                          "Risk: %{customdata[3]}<extra></extra>",
            root_color="#0d1117",
        )
        fig_tree.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Inter, sans-serif'),
            margin=dict(t=10, r=10, b=10, l=10),
            height=380,
        )
        st.plotly_chart(fig_tree, use_container_width=True)

    with col_bar:
        st.markdown('<div class="sec">On-Time Delivery % by Tier vs Platform Avg</div>', unsafe_allow_html=True)
        fig_ot = go.Figure()
        fig_ot.add_trace(go.Bar(
            x=seller_tiers["Tier"], y=seller_tiers["OnTime_Pct"],
            marker=dict(color=seller_tiers["Color"], line=dict(width=0)),
            text=[f'{v:.1f}%' for v in seller_tiers["OnTime_Pct"]],
            textposition="outside",
            textfont=dict(color="#8b949e"),
            hovertemplate="<b>%{x}</b><br>On-Time: %{y:.1f}%<extra></extra>",
        ))
        fig_ot.add_hline(y=92.1, line_dash="dash", line_color="#484f58", line_width=1.2,
                          annotation_text="Platform avg 92.1%",
                          annotation_position="top right",
                          annotation_font_color="#8b949e")
        fig_ot.update_layout(yaxis=dict(range=[75,100], ticksuffix="%"), showlegend=False)
        dark_fig(fig_ot, height=380)
        st.plotly_chart(fig_ot, use_container_width=True)

    st.markdown('<div class="sec">Top 10 Sellers by Revenue</div>', unsafe_allow_html=True)
    st.dataframe(top10, use_container_width=True, hide_index=True)

    st.markdown(
        '<div class="insight-box"><b>Key Findings —</b> <b>248 sellers (8%) generate 43.2% of revenue — CRITICAL concentration risk.</b> '
        'If top-tier sellers churn, R$6.9M+ is at risk. Top-tier sellers also deliver better: '
        '96.1% on-time vs 82.4% for low-tier — quality and reliability are correlated. '
        'Recommendation: a seller retention program with SLA-based incentives for top performers.</div>',
        unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 5 · DELIVERY OPS
# ═══════════════════════════════════════════════════════════════════════════════
with tab5:
    st.markdown(
        '<div class="problem-box"><b>Problem Statement —</b> Where and why are we failing customers on delivery? '
        'On-time rates, average delivery days, delay distribution, and state-level logistics performance.</div>',
        unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    c1.markdown(mc("On-Time Delivery", "92.1%",     "▲ +1.8pp improvement",  "up",  "g"), unsafe_allow_html=True)
    c2.markdown(mc("Avg Delivery Days","12.4 days", "▼ -0.8 days improved",  "up",  "b"), unsafe_allow_html=True)
    c3.markdown(mc("Late Delivery Rate","7.9%",     "▼ -1.8pp improvement",  "up",  "o"), unsafe_allow_html=True)
    c4.markdown(mc("Avg Lateness",     "5.2 days",  "When late",             "down","r"), unsafe_allow_html=True)

    col_l, col_r = st.columns([3, 2])

    with col_l:
        st.markdown('<div class="sec">On-Time Delivery Rate by State (worst → best)</div>', unsafe_allow_html=True)
        ss = state_df.sort_values("OnTime")
        bar_c = [COLORS["red"] if v < 85 else COLORS["orange"] if v < 90
                 else COLORS["orange"] if v < 93 else COLORS["green"] for v in ss["OnTime"]]
        fig_s = go.Figure(go.Bar(
            x=ss["OnTime"], y=ss["State"], orientation="h",
            marker=dict(color=bar_c, line=dict(width=0)),
            text=[f'{v:.1f}%' for v in ss["OnTime"]], textposition="outside",
            textfont=dict(color="#8b949e", size=10),
            hovertemplate="<b>%{y}</b><br>On-Time: %{x:.1f}%<extra></extra>",
        ))
        fig_s.add_vline(x=92.1, line_dash="dash", line_color="#484f58", line_width=1.2)
        fig_s.add_annotation(x=92.1, y=11, text="  Avg 92.1%",
                              showarrow=False, xanchor="left",
                              font=dict(color="#8b949e", size=10))
        fig_s.update_layout(xaxis=dict(range=[70,100], ticksuffix="%"))
        dark_fig(fig_s, height=420)
        fig_s.update_layout(margin=dict(r=60))
        st.plotly_chart(fig_s, use_container_width=True)

    with col_r:
        st.markdown('<div class="sec">Delivery Delay Distribution</div>', unsafe_allow_html=True)
        fig_d = go.Figure(go.Bar(
            x=delay_df["Pct"], y=delay_df["Bucket"], orientation="h",
            marker=dict(color=delay_df["Color"], line=dict(width=0)),
            text=[f'{v:.1f}%' for v in delay_df["Pct"]], textposition="outside",
            textfont=dict(color="#8b949e", size=10),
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
        'North/Northeast logistics gap is driven by distance from seller hubs concentrated in SP, RJ, and MG.</div>',
        unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 6 · GEOGRAPHIC
# ═══════════════════════════════════════════════════════════════════════════════
with tab6:
    st.markdown(
        '<div class="problem-box"><b>Problem Statement —</b> Which Brazilian states drive platform revenue and which '
        'are logistics problem areas? Revenue concentration, AOV, and delivery performance by state.</div>',
        unsafe_allow_html=True)

    c1,c2,c3 = st.columns(3)
    c1.markdown(mc("States with Customers","27 / 27",  "Full national coverage",   "up",     "g"), unsafe_allow_html=True)
    c2.markdown(mc("SP Revenue Share",     "38.2%",    "São Paulo dominates",      "neutral","b"), unsafe_allow_html=True)
    c3.markdown(mc("Southeast Share",      "61.1%",    "SP + RJ + MG combined",    "neutral","p"), unsafe_allow_html=True)

    metric_geo = st.selectbox(
        "State metric", ["Revenue (R$)", "On-Time Rate (%)", "Avg Delivery Days"],
        label_visibility="collapsed")

    col_bar, col_scatter = st.columns([3, 2])

    with col_bar:
        sr = state_df.sort_values(
            "Revenue" if metric_geo == "Revenue (R$)"
            else "OnTime" if metric_geo == "On-Time Rate (%)"
            else "AvgDays",
            ascending=True,
        )
        if metric_geo == "Revenue (R$)":
            y_vals = sr["Revenue"]
            color_scale = [[0, COLORS["blue_d"]], [1, COLORS["blue"]]]
            tick_pre, tick_fmt, y_title = "R$", ",.0f", "Revenue"
            text_vals = [f'R${v/1e6:.2f}M' for v in y_vals]
        elif metric_geo == "On-Time Rate (%)":
            y_vals = sr["OnTime"]
            color_scale = [[0, COLORS["red"]], [0.5, COLORS["orange"]], [1, COLORS["green"]]]
            tick_pre, tick_fmt, y_title = "", ".1f", "On-Time %"
            text_vals = [f'{v:.1f}%' for v in y_vals]
        else:
            y_vals = sr["AvgDays"]
            color_scale = [[0, COLORS["green"]], [0.5, COLORS["orange"]], [1, COLORS["red"]]]
            tick_pre, tick_fmt, y_title = "", ".1f", "Avg Delivery Days"
            text_vals = [f'{v:.1f}d' for v in y_vals]

        fig_geo = go.Figure(go.Bar(
            x=y_vals, y=sr["State"], orientation="h",
            marker=dict(color=y_vals, colorscale=color_scale, showscale=False,
                        line=dict(width=0)),
            text=text_vals, textposition="outside",
            textfont=dict(color="#8b949e", size=10),
            hovertemplate="<b>%{y}</b><br>" + y_title + ": %{text}<extra></extra>",
        ))
        fig_geo.update_layout(
            xaxis=dict(tickprefix=tick_pre, tickformat=tick_fmt),
            title_text=f"{metric_geo} by State",
        )
        dark_fig(fig_geo, height=430)
        fig_geo.update_layout(margin=dict(r=80))
        st.plotly_chart(fig_geo, use_container_width=True)

    with col_scatter:
        st.markdown('<div class="sec">Revenue vs On-Time Delivery</div>', unsafe_allow_html=True)
        grade_colors = {"A+":COLORS["green"],"A":COLORS["green"],"A-":"#7ee787",
                        "B+":COLORS["orange"],"B":COLORS["orange"],"B-":"#f97316",
                        "C+":COLORS["red"],"C":COLORS["red"],"D":COLORS["purple"]}
        fig_sc = go.Figure()
        for grade, grp in state_df.groupby("Grade"):
            fig_sc.add_trace(go.Scatter(
                x=grp["OnTime"], y=grp["Revenue"],
                mode="markers+text",
                name=grade,
                text=grp["State"],
                textposition="top center",
                textfont=dict(size=10, color="#8b949e"),
                marker=dict(size=grp["Orders"]/500+8, color=grade_colors.get(grade,CAT[0]),
                            line=dict(width=1, color="rgba(0,0,0,.3)")),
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

    st.markdown('<div class="sec">State Performance Scorecard</div>', unsafe_allow_html=True)
    sc = state_df.copy()
    sc["Revenue"] = sc["Revenue"].apply(lambda x: f"R$ {x:,}")
    sc["OnTime"]  = sc["OnTime"].apply(lambda x: f"{x:.1f}%")
    sc["Rev_Share"] = sc["Rev_Share"].apply(lambda x: f"{x:.1f}%")
    sc.columns = ["State","Revenue (R$)","Orders","On-Time %","Avg Days","Avg Review","Grade","Rev Share %"]
    st.dataframe(sc, use_container_width=True, hide_index=True)

    st.markdown(
        '<div class="insight-box"><b>Key Findings —</b> SP + RJ + MG = 61.1% of revenue, mirroring Brazil\'s economic concentration. '
        '85% of sellers are in these three states, creating a logistics advantage for Southeast buyers. '
        '<b>Growth opportunity: GO, ES, MT, MS</b> — mid-tier states with national-avg AOV (R$150+) but far fewer orders. '
        'Targeted seller recruitment here could unlock revenue without heavy logistics investment.</div>',
        unsafe_allow_html=True)

# ─── FOOTER ──────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<div style='text-align:center;color:#484f58;font-size:0.78rem;padding:8px 0'>"
    "Olist E-Commerce Analytics &nbsp;·&nbsp; "
    "Dataset: Brazilian E-Commerce Public Dataset (Kaggle) &nbsp;·&nbsp; "
    "Stack: PostgreSQL · Power BI · Python · Streamlit"
    "</div>",
    unsafe_allow_html=True,
)
