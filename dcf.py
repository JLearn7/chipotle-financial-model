"""
Discounted Cash Flow model for Chipotle Mexican Grill.
5-year projection (2025-2029) with terminal value.
"""
import numpy as np
from data import DCF_DEFAULTS


def run_dcf(
    revenue_growth_rates: list[float] | None = None,
    operating_margin: float = DCF_DEFAULTS["operating_margin"],
    tax_rate: float = DCF_DEFAULTS["tax_rate"],
    capex_pct: float = DCF_DEFAULTS["capex_pct_revenue"],
    da_pct: float = DCF_DEFAULTS["da_pct_revenue"],
    wacc: float = DCF_DEFAULTS["wacc"],
    terminal_growth: float = DCF_DEFAULTS["terminal_growth"],
    shares: float = DCF_DEFAULTS["shares_outstanding"],
    base_revenue: float = DCF_DEFAULTS["base_revenue"],
    margin_improvement_bps: float = 0.0,
    extra_revenue: list[float] | None = None,
    cogs_impact_bps: float = 0.0,
) -> dict:
    """
    Run a 5-year DCF valuation.

    Parameters
    ----------
    revenue_growth_rates : list of 5 floats, annual revenue growth rates
    operating_margin : base operating margin
    margin_improvement_bps : bps of margin improvement from automation (Automate scenario)
    extra_revenue : list of 5 floats, additional revenue per year (Accelerate scenario)
    cogs_impact_bps : bps of COGS headwind from tariffs (Arbitrage scenario, positive = bad)

    Returns
    -------
    dict with projection tables and valuation summary
    """
    if revenue_growth_rates is None:
        revenue_growth_rates = [0.12, 0.11, 0.10, 0.09, 0.08]

    if extra_revenue is None:
        extra_revenue = [0.0] * 5

    years = list(range(2025, 2030))
    revenues = []
    ebit = []
    nopat = []
    fcf = []

    prev_rev = base_revenue

    for i in range(5):
        rev = prev_rev * (1 + revenue_growth_rates[i]) + extra_revenue[i]
        revenues.append(rev)

        adj_margin = operating_margin + (margin_improvement_bps / 10000) - (cogs_impact_bps / 10000)
        adj_margin = max(adj_margin, 0.01)

        ebit_val = rev * adj_margin
        ebit.append(ebit_val)

        nopat_val = ebit_val * (1 - tax_rate)
        nopat.append(nopat_val)

        da = rev * da_pct
        capex = rev * capex_pct
        fcf_val = nopat_val + da - capex
        fcf.append(fcf_val)

        prev_rev = rev

    # Terminal value (Gordon Growth)
    terminal_fcf = fcf[-1] * (1 + terminal_growth)
    terminal_value = terminal_fcf / (wacc - terminal_growth)

    # Discount everything back
    discount_factors = [(1 + wacc) ** (i + 1) for i in range(5)]
    pv_fcfs = [f / d for f, d in zip(fcf, discount_factors)]
    pv_terminal = terminal_value / discount_factors[-1]

    enterprise_value = sum(pv_fcfs) + pv_terminal

    # Chipotle has no debt, so equity value ≈ enterprise value
    # Add back cash ($749M) + short-term investments ($674M)
    net_cash = 749.4 + 673.6
    equity_value = enterprise_value + net_cash

    price_per_share = equity_value / shares

    return {
        "years": years,
        "revenues": revenues,
        "ebit": ebit,
        "nopat": nopat,
        "fcf": fcf,
        "discount_factors": discount_factors,
        "pv_fcfs": pv_fcfs,
        "terminal_value": terminal_value,
        "pv_terminal": pv_terminal,
        "enterprise_value": enterprise_value,
        "net_cash": net_cash,
        "equity_value": equity_value,
        "shares": shares,
        "price_per_share": price_per_share,
        "wacc": wacc,
        "terminal_growth": terminal_growth,
        "operating_margin": operating_margin,
        "margin_improvement_bps": margin_improvement_bps,
        "cogs_impact_bps": cogs_impact_bps,
    }


def sensitivity_table(
    base_wacc: float = 0.095,
    base_tg: float = 0.03,
    **kwargs,
) -> tuple[list[float], list[float], list[list[float]]]:
    """
    Generate a WACC vs terminal growth sensitivity table for price/share.
    Returns (wacc_range, tg_range, price_matrix).
    """
    wacc_range = [base_wacc - 0.02, base_wacc - 0.01, base_wacc, base_wacc + 0.01, base_wacc + 0.02]
    tg_range = [base_tg - 0.01, base_tg - 0.005, base_tg, base_tg + 0.005, base_tg + 0.01]

    matrix = []
    for w in wacc_range:
        row = []
        for tg in tg_range:
            if w <= tg:
                row.append(float("nan"))
            else:
                result = run_dcf(wacc=w, terminal_growth=tg, **kwargs)
                row.append(result["price_per_share"])
        matrix.append(row)

    return wacc_range, tg_range, matrix
