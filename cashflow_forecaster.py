#!/usr/bin/env python3
"""
AI Cash Flow Forecaster for Indian MSMEs
Starter script demonstrating practical cash-flow analysis and working capital estimation.

This is a self-contained demo using sample data. Extend it by:
- Loading real transaction CSVs
- Adding scikit-learn / statsmodels forecasting
- Integrating with accounting or bank APIs
"""

from datetime import datetime, timedelta
from collections import defaultdict
from typing import List, Dict

# Sample transaction data typical of an Indian MSME
# Positive amounts = inflows (sales, UPI receipts), negative = outflows (expenses, GST)
SAMPLE_TRANSACTIONS: List[Dict] = [
    {"date": "2026-12-01", "description": "Customer payment - Invoice #101 (UPI)", "amount": 45000.0, "category": "sales"},
    {"date": "2026-12-02", "description": "Vendor payment - Raw materials", "amount": -18000.0, "category": "expense"},
    {"date": "2026-12-03", "description": "Customer payment - Invoice #102", "amount": 32000.0, "category": "sales"},
    {"date": "2026-12-05", "description": "GST payment", "amount": -7500.0, "category": "tax"},
    {"date": "2026-12-08", "description": "Customer payment - Invoice #103 (UPI)", "amount": 28000.0, "category": "sales"},
    {"date": "2026-12-10", "description": "Salary & wages", "amount": -22000.0, "category": "expense"},
    {"date": "2026-12-12", "description": "Customer payment - Invoice #104", "amount": 51000.0, "category": "sales"},
    {"date": "2026-12-14", "description": "Utility bills", "amount": -4200.0, "category": "expense"},
    {"date": "2026-12-15", "description": "Customer payment - Invoice #105 (UPI)", "amount": 19000.0, "category": "sales"},
]

def parse_date(date_str: str) -> datetime:
    """Convert YYYY-MM-DD string to datetime."""
    return datetime.strptime(date_str, "%Y-%m-%d")

def analyze_cashflow(transactions: List[Dict]) -> Dict:
    """
    Analyze transactions and return cash flow summary.
    Returns current balance, totals by category, and simple forecast.
    """
    if not transactions:
        return {"error": "No transactions provided"}

    # Sort by date
    sorted_tx = sorted(transactions, key=lambda t: parse_date(t["date"]))

    running_balance = 0.0
    category_totals = defaultdict(float)
    daily_balances = []

    for tx in sorted_tx:
        running_balance += tx["amount"]
        category_totals[tx["category"]] += tx["amount"]
        daily_balances.append({
            "date": tx["date"],
            "amount": tx["amount"],
            "balance": running_balance,
            "description": tx["description"]
        })

    # Simple forecast: average daily net over the period, project 30 days
    if len(sorted_tx) > 1:
        start_date = parse_date(sorted_tx[0]["date"])
        end_date = parse_date(sorted_tx[-1]["date"])
        days = (end_date - start_date).days or 1
        avg_daily_net = running_balance / days
        forecast_30d = running_balance + (avg_daily_net * 30)
    else:
        avg_daily_net = running_balance
        forecast_30d = running_balance

    # Working capital estimate: rough (current assets proxy - current liabilities proxy)
    # Here we use positive inflows vs negative outflows as proxies
    sales_total = category_totals.get("sales", 0)
    expense_total = abs(category_totals.get("expense", 0) + category_totals.get("tax", 0))
    working_capital_estimate = sales_total - expense_total  # Simplified

    return {
        "current_balance": round(running_balance, 2),
        "category_totals": {k: round(v, 2) for k, v in category_totals.items()},
        "avg_daily_net": round(avg_daily_net, 2),
        "forecast_30_days": round(forecast_30d, 2),
        "working_capital_estimate": round(working_capital_estimate, 2),
        "transaction_count": len(transactions),
        "period": f"{sorted_tx[0]['date']} to {sorted_tx[-1]['date']}",
        "daily_summary": daily_balances[-5:]  # last 5 for brevity
    }

def print_report(analysis: Dict):
    """Print a clear, founder-friendly cash flow report."""
    print("=" * 60)
    print(" MSME AI Cash Flow Forecaster — Demo Report")
    print("=" * 60)
    print(f"Analysis Period     : {analysis['period']}")
    print(f"Transactions        : {analysis['transaction_count']}")
    print(f"Current Cash Balance: ₹{analysis['current_balance']:,.2f}")
    print()
    print("Category Totals:")
    for cat, total in analysis["category_totals"].items():
        print(f"  {cat.capitalize():<12} : ₹{total:,.2f}")
    print()
    print(f"Average Daily Net   : ₹{analysis['avg_daily_net']:,.2f}")
    print(f"30-Day Forecast     : ₹{analysis['forecast_30_days']:,.2f}")
    print(f"Working Capital Est.: ₹{analysis['working_capital_estimate']:,.2f}")
    print()
    if analysis["forecast_30_days"] < 0:
        print("⚠️  Warning: Forecast indicates potential cash shortfall in 30 days.")
        print("   Consider accelerating collections or arranging short-term working capital.")
    else:
        print("✅ Cash position looks stable based on recent trends.")
    print("=" * 60)

def main():
    print("Running AI Cash Flow Forecaster for Indian MSMEs...")
    print("Using sample UPI / invoice transaction data.\n")

    analysis = analyze_cashflow(SAMPLE_TRANSACTIONS)
    if "error" in analysis:
        print(analysis["error"])
        return

    print_report(analysis)

    print("\nNext steps for production use:")
    print("- Replace SAMPLE_TRANSACTIONS with real data from bank/UPI exports")
    print("- Add machine learning forecasting (e.g., Prophet or simple linear regression)")
    print("- Integrate GST invoice parsing for better expense categorization")
    print("- Connect to accounting software APIs")

if __name__ == "__main__":
    main()
