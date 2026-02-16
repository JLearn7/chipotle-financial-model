"""
Chipotle Mexican Grill — Financial Analysis & DCF Valuation
FBLA Financial Statement Analysis 2025-2026
"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from data import INCOME_STATEMENT as IS, BALANCE_SHEET as BS, CASH_FLOW as CF, RATIOS, BENCHMARKS, DCF_DEFAULTS
from dcf import run_dcf, sensitivity_table

# ---------------------------------------------------------------------------
# Page config & styling
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Chipotle Financial Analysis",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed",
)

COLORS = {
    "primary": "#A81612",    # Chipotle red
    "dark": "#1a1a1a",
    "text": "#2d2d2d",
    "muted": "#6b7280",
    "border": "#e5e7eb",
    "bg": "#ffffff",
    "surface": "#f9fafb",
    "green": "#16a34a",
    "amber": "#d97706",
    "blue": "#2563eb",
}

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    .stApp { background-color: #ffffff; }
    html, body, [class*="css"] { font-family: 'Inter', -apple-system, sans-serif; color: #2d2d2d; }

    /* Hide streamlit branding */
    #MainMenu, footer, header { visibility: hidden; }

    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] { gap: 0; border-bottom: 2px solid #e5e7eb; }
    .stTabs [data-baseweb="tab"] {
        padding: 12px 24px; font-weight: 500; color: #6b7280;
        border-bottom: 2px solid transparent; margin-bottom: -2px;
    }
    .stTabs [aria-selected="true"] { color: #A81612; border-bottom-color: #A81612; }

    /* Metric cards */
    .metric-card {
        background: #f9fafb; border: 1px solid #e5e7eb; border-radius: 8px;
        padding: 20px; text-align: center;
    }
    .metric-label { font-size: 13px; color: #6b7280; font-weight: 500; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 4px; }
    .metric-value { font-size: 28px; font-weight: 700; color: #1a1a1a; }
    .metric-delta { font-size: 13px; font-weight: 500; margin-top: 2px; }
    .delta-positive { color: #16a34a; }
    .delta-negative { color: #dc2626; }

    /* Section headers */
    .section-header {
        font-size: 20px; font-weight: 600; color: #1a1a1a;
        padding-bottom: 8px; border-bottom: 2px solid #A81612;
        margin-bottom: 16px; margin-top: 24px;
    }

    /* Sidebar */
    .stSidebar { background: #f9fafb; }

    /* Clean up padding */
    .block-container { padding-top: 2rem; max-width: 1200px; }

    div[data-testid="stMetric"] { background: #f9fafb; border: 1px solid #e5e7eb; border-radius: 8px; padding: 16px; }
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def metric_card(label: str, value: str, delta: str = "", positive: bool = True) -> str:
    delta_class = "delta-positive" if positive else "delta-negative"
    delta_html = f'<div class="metric-delta {delta_class}">{delta}</div>' if delta else ""
    return f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        {delta_html}
    </div>"""


def section(title: str):
    st.markdown(f'<div class="section-header">{title}</div>', unsafe_allow_html=True)


def fmt_m(val: float) -> str:
    if abs(val) >= 1000:
        return f"${val/1000:.1f}B"
    return f"${val:,.0f}M"


def fmt_pct(val: float, decimals: int = 1) -> str:
    return f"{val*100:.{decimals}f}%"


def chart_layout(fig: go.Figure, height: int = 400) -> go.Figure:
    fig.update_layout(
        height=height,
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        font=dict(family="Inter, sans-serif", size=12, color="#2d2d2d"),
        margin=dict(l=40, r=20, t=40, b=40),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, font_size=11),
        xaxis=dict(gridcolor="#f3f4f6", linecolor="#e5e7eb"),
        yaxis=dict(gridcolor="#f3f4f6", linecolor="#e5e7eb"),
    )
    return fig


# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
st.markdown("""
<div style="margin-bottom:20px;">
    <div style="font-size:13px; font-weight:600; color:#A81612; text-transform:uppercase; letter-spacing:1.5px; margin-bottom:2px;">FBLA Financial Statement Analysis</div>
    <div style="font-size:13px; color:#6b7280; margin-bottom:12px;">Jonathan Parran &amp; Matthew Georgiadi</div>
    <div style="font-size:28px; font-weight:700; color:#1a1a1a;">Chipotle Mexican Grill</div>
    <div style="font-size:14px; color:#6b7280;">Financial Analysis & DCF Valuation &mdash; FY2024 | NYSE: CMG</div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Tabs
# ---------------------------------------------------------------------------
tab_overview, tab_statements, tab_ratios, tab_dcf, tab_scenarios = st.tabs([
    "Overview", "Financial Statements", "Ratio Analysis", "DCF Valuation", "Scenario Analysis"
])

# ===== OVERVIEW TAB =====
with tab_overview:
    cols = st.columns(4)
    cards = [
        ("Revenue", fmt_m(IS["revenue"][-1]), "+14.6% YoY", True),
        ("Net Income", fmt_m(IS["net_income"][-1]), "+24.9% YoY", True),
        ("Operating Margin", fmt_pct(RATIOS["operating_margin"][-1]), "+90 bps YoY", True),
        ("Free Cash Flow", fmt_m(CF["operating"][-1] + CF["capex"][-1]), "+25.3% YoY", True),
    ]
    for col, (label, val, delta, pos) in zip(cols, cards):
        col.markdown(metric_card(label, val, delta, pos), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    cols2 = st.columns(4)
    cards2 = [
        ("Restaurants", f"{IS['restaurant_count'][-1]:,}", "+304 net new", True),
        ("Long-term Debt", "$0", "Zero debt", True),
        ("ROE", fmt_pct(RATIOS["roe"][-1]), "vs 20% industry", True),
        ("Current Ratio", f"{RATIOS['current_ratio'][-1]:.2f}x", "vs 0.78x industry", True),
    ]
    for col, (label, val, delta, pos) in zip(cols2, cards2):
        col.markdown(metric_card(label, val, delta, pos), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Revenue + Net Income trend
    section("Revenue & Net Income Trend")
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(
        go.Bar(x=IS["years"], y=IS["revenue"], name="Revenue", marker_color=COLORS["primary"], opacity=0.85),
        secondary_y=False,
    )
    fig.add_trace(
        go.Scatter(x=IS["years"], y=IS["net_income"], name="Net Income", mode="lines+markers",
                   line=dict(color=COLORS["dark"], width=2.5), marker=dict(size=7)),
        secondary_y=True,
    )
    fig.update_yaxes(title_text="Revenue ($M)", secondary_y=False, tickformat="$,.0f")
    fig.update_yaxes(title_text="Net Income ($M)", secondary_y=True, tickformat="$,.0f")
    chart_layout(fig, 380)
    st.plotly_chart(fig, use_container_width=True)

    # Restaurant growth
    section("Restaurant Count")
    fig2 = go.Figure()
    fig2.add_trace(go.Bar(
        x=IS["years"], y=IS["restaurant_count"],
        marker_color=COLORS["primary"], opacity=0.85,
        text=[f"{r:,}" for r in IS["restaurant_count"]], textposition="outside",
    ))
    fig2.update_yaxes(title_text="Total Restaurants", range=[2500, 4200])
    chart_layout(fig2, 350)
    st.plotly_chart(fig2, use_container_width=True)


# ===== FINANCIAL STATEMENTS TAB =====
with tab_statements:
    stmt_tab = st.radio("Select Statement", ["Income Statement", "Balance Sheet", "Cash Flow", "Stockholders' Equity"], horizontal=True)

    if stmt_tab == "Income Statement":
        section("Consolidated Statement of Operations")
        df = pd.DataFrame({
            "Year": IS["years"],
            "Revenue": [fmt_m(v) for v in IS["revenue"]],
            "Cost of Sales": [fmt_m(v) for v in IS["cost_of_sales"]],
            "Labor Costs": [fmt_m(v) for v in IS["labor_costs"]],
            "SG&A": [fmt_m(v) for v in IS["sga"]],
            "Operating Income": [fmt_m(v) for v in IS["operating_income"]],
            "Net Income": [fmt_m(v) for v in IS["net_income"]],
            "Diluted EPS": [f"${v:.2f}" for v in IS["diluted_eps"]],
        })
        st.dataframe(df, use_container_width=True, hide_index=True)

        section("Cost Structure as % of Revenue")
        fig = go.Figure()
        for name, key, color in [
            ("Cost of Sales", "cost_of_sales", COLORS["primary"]),
            ("Labor", "labor_costs", COLORS["blue"]),
            ("SG&A", "sga", COLORS["muted"]),
        ]:
            pcts = [v / r * 100 for v, r in zip(IS[key], IS["revenue"])]
            fig.add_trace(go.Scatter(x=IS["years"], y=pcts, name=name, mode="lines+markers",
                                     line=dict(color=color, width=2.5), marker=dict(size=6)))
        fig.update_yaxes(title_text="% of Revenue", ticksuffix="%")
        chart_layout(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

    elif stmt_tab == "Balance Sheet":
        section("Consolidated Balance Sheet")
        df = pd.DataFrame({
            "Year": BS["years"],
            "Cash": [fmt_m(v) for v in BS["cash"]],
            "Investments": [fmt_m(v) for v in BS["short_term_investments"]],
            "Inventory": [fmt_m(v) for v in BS["inventory"]],
            "PP&E Net": [fmt_m(v) for v in BS["property_equipment_net"]],
            "Total Assets": [fmt_m(v) for v in BS["total_assets"]],
            "Current Liabilities": [fmt_m(v) for v in BS["total_current_liabilities"]],
            "Long-term Debt": [fmt_m(v) for v in BS["long_term_debt"]],
            "Equity": [fmt_m(v) for v in BS["stockholders_equity"]],
        })
        st.dataframe(df, use_container_width=True, hide_index=True)

        section("Assets vs Liabilities vs Equity")
        fig = go.Figure()
        fig.add_trace(go.Bar(x=BS["years"], y=BS["total_assets"], name="Total Assets", marker_color=COLORS["blue"], opacity=0.8))
        fig.add_trace(go.Bar(x=BS["years"], y=BS["total_liabilities"], name="Total Liabilities", marker_color=COLORS["primary"], opacity=0.8))
        fig.add_trace(go.Bar(x=BS["years"], y=BS["stockholders_equity"], name="Equity", marker_color=COLORS["green"], opacity=0.8))
        fig.update_layout(barmode="group")
        fig.update_yaxes(tickformat="$,.0f", title_text="$ Millions")
        chart_layout(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

    elif stmt_tab == "Cash Flow":
        section("Consolidated Statement of Cash Flows")
        df = pd.DataFrame({
            "Year": CF["years"],
            "Operating": [fmt_m(v) for v in CF["operating"]],
            "Investing": [fmt_m(v) for v in CF["investing"]],
            "Financing": [fmt_m(v) for v in CF["financing"]],
            "CapEx": [fmt_m(v) for v in CF["capex"]],
            "Buybacks": [fmt_m(v) for v in CF["stock_buybacks"]],
        })
        st.dataframe(df, use_container_width=True, hide_index=True)

        section("Cash Flow Breakdown")
        fig = go.Figure()
        fig.add_trace(go.Bar(x=CF["years"], y=CF["operating"], name="Operating", marker_color=COLORS["green"], opacity=0.85))
        fig.add_trace(go.Bar(x=CF["years"], y=CF["investing"], name="Investing", marker_color=COLORS["amber"], opacity=0.85))
        fig.add_trace(go.Bar(x=CF["years"], y=CF["financing"], name="Financing", marker_color=COLORS["primary"], opacity=0.85))
        fig.update_layout(barmode="group")
        fig.update_yaxes(tickformat="$,.0f", title_text="$ Millions")
        chart_layout(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

        section("Free Cash Flow")
        fcfs = [o + c for o, c in zip(CF["operating"], CF["capex"])]
        fig2 = go.Figure()
        fig2.add_trace(go.Bar(
            x=CF["years"], y=fcfs, marker_color=COLORS["green"], opacity=0.85,
            text=[fmt_m(v) for v in fcfs], textposition="outside",
        ))
        fig2.update_yaxes(tickformat="$,.0f", title_text="$ Millions")
        chart_layout(fig2, 350)
        st.plotly_chart(fig2, use_container_width=True)

    else:  # Stockholders' Equity
        section("Stockholders' Equity Components (FY2024)")
        eq_data = {
            "Component": ["Common Stock", "Additional Paid-in Capital", "Retained Earnings", "Treasury Stock", "Other", "Total Equity"],
            "Amount ($M)": ["$6", "$2,233", "$9,038", "($7,579)", "($49)", "$3,649"],
        }
        st.dataframe(pd.DataFrame(eq_data), use_container_width=True, hide_index=True)

        section("Equity & Retained Earnings Trend")
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=BS["years"], y=BS["retained_earnings"], name="Retained Earnings",
                                  mode="lines+markers", line=dict(color=COLORS["blue"], width=2.5)))
        fig.add_trace(go.Scatter(x=BS["years"], y=BS["stockholders_equity"], name="Total Equity",
                                  mode="lines+markers", line=dict(color=COLORS["green"], width=2.5)))
        fig.add_trace(go.Scatter(x=BS["years"], y=[abs(v) for v in BS["treasury_stock"]], name="Treasury Stock (abs)",
                                  mode="lines+markers", line=dict(color=COLORS["primary"], width=2.5, dash="dot")))
        fig.update_yaxes(tickformat="$,.0f", title_text="$ Millions")
        chart_layout(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("""
        **Key points:** Zero dividends paid. Capital returned to shareholders via stock buybacks
        ($996M in FY2024). Growth-focused reinvestment strategy.
        """)


# ===== RATIO ANALYSIS TAB =====
with tab_ratios:
    section("Profitability Ratios")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric("Operating Margin", fmt_pct(RATIOS["operating_margin"][-1]), "+90 bps")
        st.caption(f"Industry avg: {fmt_pct(BENCHMARKS['operating_margin']['industry'])}")
    with c2:
        st.metric("Net Profit Margin", fmt_pct(RATIOS["net_margin"][-1]), "+110 bps")
        st.caption(f"Industry avg: {fmt_pct(BENCHMARKS['net_margin']['industry'])}")
    with c3:
        st.metric("Return on Equity", fmt_pct(RATIOS["roe"][-1]), "+260 bps")
        st.caption(f"Industry avg: {fmt_pct(BENCHMARKS['roe']['industry'])}")

    # Margin trends
    fig = go.Figure()
    for name, key, color in [
        ("Operating Margin", "operating_margin", COLORS["primary"]),
        ("Net Margin", "net_margin", COLORS["blue"]),
        ("Gross Margin", "gross_margin", COLORS["muted"]),
    ]:
        fig.add_trace(go.Scatter(
            x=RATIOS["years"], y=[v * 100 for v in RATIOS[key]],
            name=name, mode="lines+markers", line=dict(color=color, width=2.5), marker=dict(size=6),
        ))
    fig.update_yaxes(ticksuffix="%", title_text="Margin %")
    chart_layout(fig, 350)
    st.plotly_chart(fig, use_container_width=True)

    section("Liquidity Ratios")
    c1, c2 = st.columns(2)
    with c1:
        st.metric("Current Ratio", f"{RATIOS['current_ratio'][-1]:.2f}x", "+0.05x")
        st.caption("Industry avg: 0.78x")
    with c2:
        cash_ratio = BS["cash"][-1] / BS["total_current_liabilities"][-1]
        st.metric("Cash Ratio", f"{cash_ratio:.2f}x")
        st.caption("Industry avg: 0.20x")

    section("Efficiency Ratios")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric("Asset Turnover", f"{RATIOS['asset_turnover'][-1]:.2f}x")
        st.caption("Industry avg: 1.0x")
    with c2:
        st.metric("Inventory Turnover", f"{RATIOS['inventory_turnover'][-1]:.1f}x")
        st.caption("Industry avg: 40x")
    with c3:
        st.metric("Return on Assets", fmt_pct(RATIOS["roa"][-1]))
        st.caption("Industry avg: 8-12%")

    section("Solvency")
    c1, c2 = st.columns(2)
    with c1:
        st.metric("Debt-to-Equity", "0.00", "Zero long-term debt")
        st.caption("Industry avg: 0.50")
    with c2:
        st.metric("Interest Coverage", "N/A", "No interest expense")
        st.caption("Industry avg: 5x")

    section("Competitive Benchmarking")
    comp_df = pd.DataFrame({
        "Metric": ["Revenue Growth", "Operating Margin", "Net Margin", "Debt/Equity", "Current Ratio"],
        "Chipotle": ["+14.6%", "16.7%", "13.6%", "0.00", "1.34x"],
        "McDonald's": ["+2.0%", "45.5%*", "31.5%*", "1.22", "1.05x"],
        "Starbucks": ["+1.0%", "14.4%", "10.2%", "0.87", "0.78x"],
        "CAVA": ["+35.1%", "4.9%", "3.5%", "0.00", "2.10x"],
    })
    st.dataframe(comp_df, use_container_width=True, hide_index=True)
    st.caption("*McDonald's margins reflect franchise model (asset-light) — not directly comparable to company-owned restaurants.")


# ===== DCF VALUATION TAB =====
with tab_dcf:
    section("DCF Model Assumptions")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        wacc = st.slider("WACC (%)", 7.0, 14.0, 9.5, 0.5, format="%.1f%%") / 100
    with c2:
        terminal_g = st.slider("Terminal Growth (%)", 1.0, 5.0, 3.0, 0.5, format="%.1f%%") / 100
    with c3:
        op_margin = st.slider("Operating Margin (%)", 12.0, 22.0, 16.7, 0.5, format="%.1f%%") / 100
    with c4:
        base_growth = st.slider("Yr1 Revenue Growth (%)", 5.0, 18.0, 12.0, 0.5, format="%.1f%%") / 100

    # Taper growth rates over 5 years
    growth_rates = [base_growth - i * 0.01 for i in range(5)]
    growth_rates = [max(g, 0.03) for g in growth_rates]

    result = run_dcf(
        revenue_growth_rates=growth_rates,
        operating_margin=op_margin,
        wacc=wacc,
        terminal_growth=terminal_g,
    )

    section("5-Year Projections")
    proj_df = pd.DataFrame({
        "Year": result["years"],
        "Revenue": [fmt_m(v) for v in result["revenues"]],
        "Growth": [fmt_pct(g) for g in growth_rates],
        "EBIT": [fmt_m(v) for v in result["ebit"]],
        "NOPAT": [fmt_m(v) for v in result["nopat"]],
        "Free Cash Flow": [fmt_m(v) for v in result["fcf"]],
        "PV of FCF": [fmt_m(v) for v in result["pv_fcfs"]],
    })
    st.dataframe(proj_df, use_container_width=True, hide_index=True)

    section("Valuation Summary")
    c1, c2, c3, c4 = st.columns(4)
    c1.markdown(metric_card("PV of FCFs", fmt_m(sum(result["pv_fcfs"]))), unsafe_allow_html=True)
    c2.markdown(metric_card("PV of Terminal Value", fmt_m(result["pv_terminal"])), unsafe_allow_html=True)
    c3.markdown(metric_card("Enterprise Value", fmt_m(result["enterprise_value"])), unsafe_allow_html=True)
    c4.markdown(metric_card("Implied Price/Share", f"${result['price_per_share']:.2f}"), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(f"""
    **Breakdown:** Enterprise Value ({fmt_m(result['enterprise_value'])}) + Net Cash ({fmt_m(result['net_cash'])})
    = Equity Value ({fmt_m(result['equity_value'])}) / {result['shares']:,.0f}M shares
    = **${result['price_per_share']:.2f}/share**
    """)

    # Projected revenue chart
    section("Projected Revenue")
    all_years = IS["years"] + result["years"]
    all_rev = IS["revenue"] + result["revenues"]
    colors = [COLORS["primary"]] * 4 + [COLORS["blue"]] * 5

    fig = go.Figure()
    fig.add_trace(go.Bar(x=IS["years"], y=IS["revenue"], name="Actual", marker_color=COLORS["primary"], opacity=0.85))
    fig.add_trace(go.Bar(x=result["years"], y=result["revenues"], name="Projected", marker_color=COLORS["blue"], opacity=0.6))
    fig.update_yaxes(tickformat="$,.0f", title_text="Revenue ($M)")
    chart_layout(fig, 380)
    st.plotly_chart(fig, use_container_width=True)

    # Sensitivity table
    section("Sensitivity Analysis: WACC vs Terminal Growth")
    wacc_r, tg_r, matrix = sensitivity_table(base_wacc=wacc, base_tg=terminal_g, operating_margin=op_margin, revenue_growth_rates=growth_rates)

    sens_df = pd.DataFrame(
        [[f"${v:.2f}" if not np.isnan(v) else "—" for v in row] for row in matrix],
        columns=[f"TG {fmt_pct(tg)}" for tg in tg_r],
        index=[f"WACC {fmt_pct(w)}" for w in wacc_r],
    )
    st.dataframe(sens_df, use_container_width=True)


# ===== SCENARIO ANALYSIS TAB =====
with tab_scenarios:
    st.markdown("""
    Adjust the sliders below to model the impact of each strategic recommendation
    from the **Three A's framework** on Chipotle's valuation.
    """)

    section("Automate — Labor Cost Savings")
    auto_bps = st.slider(
        "Margin improvement from automation (basis points)",
        0, 200, 75, 5,
        help="Deploying Hyphen/Autocado across stores. Your estimate: 50-100 bps."
    )

    section("Accelerate — International Revenue")
    st.markdown("Additional revenue from international expansion (Mexico, Middle East, Canada):")
    c1, c2, c3, c4, c5 = st.columns(5)
    accel = [
        c1.number_input("2025 ($M)", 0, 500, 10, 5),
        c2.number_input("2026 ($M)", 0, 500, 30, 5),
        c3.number_input("2027 ($M)", 0, 500, 60, 5),
        c4.number_input("2028 ($M)", 0, 500, 100, 5),
        c5.number_input("2029 ($M)", 0, 500, 150, 5),
    ]

    section("Arbitrage — Tariff Risk Impact")
    tariff_bps = st.slider(
        "COGS headwind from tariffs (basis points)",
        0, 120, 60, 5,
        help="Management estimate: 60 bps COGS impact from Mexico tariffs."
    )
    mitigate = st.slider(
        "% of tariff risk mitigated by supply chain diversification",
        0, 100, 50, 5,
    )
    net_tariff = tariff_bps * (1 - mitigate / 100)

    section("Combined Scenario Result")

    base = run_dcf()
    scenario = run_dcf(
        margin_improvement_bps=auto_bps,
        extra_revenue=accel,
        cogs_impact_bps=net_tariff,
    )

    c1, c2, c3 = st.columns(3)
    delta_ev = scenario["equity_value"] - base["equity_value"]
    delta_price = scenario["price_per_share"] - base["price_per_share"]
    delta_pct = delta_price / base["price_per_share"] * 100

    c1.markdown(metric_card("Base Case Price", f"${base['price_per_share']:.2f}"), unsafe_allow_html=True)
    c2.markdown(metric_card("Scenario Price", f"${scenario['price_per_share']:.2f}",
                            f"+${delta_price:.2f} ({delta_pct:+.1f}%)", delta_price >= 0), unsafe_allow_html=True)
    c3.markdown(metric_card("Equity Value Change", f"+{fmt_m(delta_ev)}" if delta_ev >= 0 else fmt_m(delta_ev),
                            f"from Three A's", delta_ev >= 0), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Side-by-side FCF comparison
    section("Free Cash Flow: Base vs Scenario")
    fig = go.Figure()
    fig.add_trace(go.Bar(x=base["years"], y=base["fcf"], name="Base Case", marker_color=COLORS["muted"], opacity=0.7))
    fig.add_trace(go.Bar(x=scenario["years"], y=scenario["fcf"], name="With Three A's", marker_color=COLORS["green"], opacity=0.85))
    fig.update_layout(barmode="group")
    fig.update_yaxes(tickformat="$,.0f", title_text="FCF ($M)")
    chart_layout(fig, 380)
    st.plotly_chart(fig, use_container_width=True)

    # Waterfall of impacts
    section("Value Impact Breakdown")
    auto_only = run_dcf(margin_improvement_bps=auto_bps)
    accel_only = run_dcf(extra_revenue=accel)
    arb_only = run_dcf(cogs_impact_bps=-net_tariff)  # negative because mitigated

    auto_impact = auto_only["price_per_share"] - base["price_per_share"]
    accel_impact = accel_only["price_per_share"] - base["price_per_share"]
    arb_impact = -(run_dcf(cogs_impact_bps=tariff_bps)["price_per_share"] - base["price_per_share"])  # risk avoided
    arb_net = arb_impact * (mitigate / 100)

    fig = go.Figure(go.Waterfall(
        x=["Base", "Automate", "Accelerate", "Arbitrage", "Scenario"],
        y=[base["price_per_share"], auto_impact, accel_impact, arb_net, 0],
        measure=["absolute", "relative", "relative", "relative", "total"],
        connector_line_color=COLORS["border"],
        increasing_marker_color=COLORS["green"],
        decreasing_marker_color=COLORS["primary"],
        totals_marker_color=COLORS["blue"],
        text=[f"${base['price_per_share']:.2f}", f"+${auto_impact:.2f}", f"+${accel_impact:.2f}",
              f"+${arb_net:.2f}", f"${scenario['price_per_share']:.2f}"],
        textposition="outside",
    ))
    fig.update_yaxes(title_text="Price per Share ($)", tickformat="$,.2f")
    chart_layout(fig, 400)
    st.plotly_chart(fig, use_container_width=True)


# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.markdown("---")
st.markdown("""
<div style="text-align:center; color:#9ca3af; font-size:12px; padding:8px 0;">
    Sources: Chipotle 10-K FY2024, SEC EDGAR &bull; McDonald's, Starbucks, CAVA 10-K FY2024 &bull; IBISWorld Industry Benchmarks
</div>
""", unsafe_allow_html=True)
