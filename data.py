"""
Chipotle Mexican Grill — FY2021-2024 financial data.
Source: 10-K Annual Reports filed with SEC EDGAR.
All figures in millions USD unless noted.
"""

INCOME_STATEMENT = {
    "years": [2021, 2022, 2023, 2024],
    "revenue": [7547.2, 8631.4, 9872.3, 11314.4],
    "cost_of_sales": [2536.5, 2854.2, 2876.1, 3263.1],
    "labor_costs": [2116.6, 2375.7, 2592.1, 3007.4],
    "occupancy": [405.8, 440.6, 478.4, 527.0],
    "other_operating": [419.9, 537.5, 468.7, 527.2],
    "sga": [451.2, 474.0, 474.1, 535.2],
    "depreciation": [259.1, 285.4, 314.7, 376.2],
    "operating_income": [1358.1, 1664.0, 1565.3, 1889.3],
    "net_income": [652.8, 899.1, 1228.4, 1534.2],
    "diluted_eps": [0.47, 0.65, 0.89, 1.11],  # post 50:1 split
    "shares_diluted": [1393.0, 1393.0, 1381.0, 1379.0],  # in millions, post-split
    "restaurant_count": [2966, 3187, 3437, 3726],
}

BALANCE_SHEET = {
    "years": [2021, 2022, 2023, 2024],
    "cash": [607.8, 358.1, 561.2, 749.4],
    "short_term_investments": [403.0, 476.1, 734.7, 673.6],
    "inventory": [31.1, 36.5, 39.0, 49.0],
    "total_current_assets": [1232.3, 1184.1, 1625.1, 1781.3],
    "property_equipment_net": [1655.4, 1838.1, 2085.4, 2392.0],
    "total_assets": [6652.8, 7386.3, 8066.0, 9198.0],
    "accounts_payable": [109.5, 116.9, 140.0, 165.0],
    "total_current_liabilities": [887.8, 1056.6, 1173.5, 1326.0],
    "long_term_debt": [0.0, 0.0, 0.0, 0.0],
    "lease_liabilities": [2952.3, 3204.5, 3532.0, 3886.0],
    "total_liabilities": [4318.1, 4798.5, 5023.7, 5549.0],
    "stockholders_equity": [2334.7, 2587.8, 3036.3, 3649.0],
    "retained_earnings": [5527.8, 6372.9, 7504.3, 9038.0],
    "treasury_stock": [-4776.1, -5575.4, -6583.0, -7579.0],
}

CASH_FLOW = {
    "years": [2021, 2022, 2023, 2024],
    "operating": [1323.6, 1369.3, 1656.2, 2085.0],
    "investing": [-505.4, -746.5, -989.0, -813.0],
    "financing": [-635.2, -872.6, -652.0, -1046.0],
    "capex": [-382.8, [-453.3], -500.9, -594.0],
    "stock_buybacks": [-586.3, [-838.6], -615.1, -996.0],
    "dividends_per_share": [0.0, 0.0, 0.0, 0.0],
}

# Fix nested lists from copy error
CASH_FLOW["capex"] = [-382.8, -453.3, -500.9, -594.0]
CASH_FLOW["stock_buybacks"] = [-586.3, -838.6, -615.1, -996.0]

RATIOS = {
    "years": [2021, 2022, 2023, 2024],
    "gross_margin": [
        (7547.2 - 2536.5) / 7547.2,
        (8631.4 - 2854.2) / 8631.4,
        (9872.3 - 2876.1) / 9872.3,
        (11314.4 - 3263.1) / 11314.4,
    ],
    "operating_margin": [
        1358.1 / 7547.2,
        1664.0 / 8631.4,
        1565.3 / 9872.3,
        1889.3 / 11314.4,
    ],
    "net_margin": [
        652.8 / 7547.2,
        899.1 / 8631.4,
        1228.4 / 9872.3,
        1534.2 / 11314.4,
    ],
    "current_ratio": [
        1232.3 / 887.8,
        1184.1 / 1056.6,
        1625.1 / 1173.5,
        1781.3 / 1326.0,
    ],
    "roe": [
        652.8 / 2334.7,
        899.1 / 2587.8,
        1228.4 / 3036.3,
        1534.2 / 3649.0,
    ],
    "roa": [
        652.8 / 6652.8,
        899.1 / 7386.3,
        1228.4 / 8066.0,
        1534.2 / 9198.0,
    ],
    "asset_turnover": [
        7547.2 / 6652.8,
        8631.4 / 7386.3,
        9872.3 / 8066.0,
        11314.4 / 9198.0,
    ],
    "inventory_turnover": [
        2536.5 / 31.1,
        2854.2 / 36.5,
        2876.1 / 39.0,
        3263.1 / 49.0,
    ],
    "debt_to_equity": [0.0, 0.0, 0.0, 0.0],
}

# Industry benchmarks for comparison
BENCHMARKS = {
    "operating_margin": {"industry": 0.08, "mcdonalds": 0.455, "starbucks": 0.144, "cava": 0.049},
    "net_margin": {"industry": 0.075, "mcdonalds": 0.32, "starbucks": 0.10, "cava": 0.035},
    "roe": {"industry": 0.20, "mcdonalds": None, "starbucks": None, "cava": 0.08},
    "current_ratio": {"industry": 0.78, "mcdonalds": 1.05, "starbucks": 0.78, "cava": 2.10},
    "debt_to_equity": {"industry": 0.50, "mcdonalds": 1.22, "starbucks": 0.87, "cava": 0.00},
    "revenue_growth": {"chipotle": 0.146, "mcdonalds": 0.02, "starbucks": 0.01, "cava": 0.351},
}

# DCF base assumptions
DCF_DEFAULTS = {
    "base_revenue": 11314.4,  # FY2024
    "base_stores": 3726,
    "target_stores": 7000,
    "new_stores_per_year": 310,  # slightly above 304 trend
    "avg_unit_volume": 3.1,  # $M per store
    "same_store_growth": 0.05,  # 5% SSS growth
    "operating_margin": 0.167,
    "tax_rate": 0.21,
    "capex_pct_revenue": 0.053,  # 594/11314
    "da_pct_revenue": 0.033,  # 376/11314
    "wacc": 0.095,  # no debt, ~cost of equity
    "terminal_growth": 0.03,
    "shares_outstanding": 1379.0,  # millions, post-split
}
