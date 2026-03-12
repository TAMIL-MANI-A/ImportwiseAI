# price_compare_service.py

from decimal import Decimal, ROUND_HALF_UP


# -----------------------------
# PROFIT CALCULATION
# -----------------------------

def calculate_profit(import_cost, selling_price):

    cost = Decimal(str(import_cost))
    price = Decimal(str(selling_price))

    profit = price - cost

    margin = (profit / cost) * Decimal("100")

    q = Decimal("0.01")

    return {
        "import_cost": float(cost.quantize(q, ROUND_HALF_UP)),
        "selling_price": float(price.quantize(q, ROUND_HALF_UP)),
        "profit": float(profit.quantize(q, ROUND_HALF_UP)),
        "margin_percent": float(margin.quantize(q, ROUND_HALF_UP))
    } # type: ignore


# -----------------------------
# MARKET COMPARISON
# -----------------------------

def compare_price(import_cost, market_price):

    result = calculate_profit(import_cost, market_price)

    margin = result["margin_percent"]

    if margin > 30:
        recommendation = "EXCELLENT IMPORT OPPORTUNITY"

    elif margin > 15:
        recommendation = "GOOD PROFIT POTENTIAL"

    elif margin > 5:
        recommendation = "LOW PROFIT"

    else:
        recommendation = "NOT PROFITABLE"

    result["recommendation"] = recommendation

    return result


# -----------------------------
# SAFE WRAPPER
# -----------------------------

def safe_compare(import_cost, market_price):

    try:

        return compare_price(import_cost, market_price)

    except Exception as e:

        print("Price comparison error:", e)

        return {
            "import_cost": import_cost,
            "selling_price": market_price,
            "profit": None,
            "margin_percent": None,
            "recommendation": "ERROR"
        }


# -----------------------------
# RECEIPT FORMAT
# -----------------------------

def format_comparison(data):

    print("\n------ Price Comparison ------")

    print(f"Import Cost       : ₹{data['import_cost']:>10,.2f}")
    print(f"Market Price      : ₹{data['selling_price']:>10,.2f}")
    print(f"Profit            : ₹{data['profit']:>10,.2f}")
    print(f"Profit Margin     : {data['margin_percent']:>10,.2f}%")
    print(f"Recommendation    : {data['recommendation']}")


# -----------------------------
# TEST BLOCK
# -----------------------------

if __name__ == "__main__":

    print("Test 1 — Headphones")

    import_cost = 32446.61
    indian_market_price = 39999

    result = safe_compare(import_cost, indian_market_price)

    format_comparison(result)


    print("\nTest 2 — Low margin example")

    import_cost = 30000
    indian_market_price = 32000

    result = safe_compare(import_cost, indian_market_price)

    format_comparison(result)