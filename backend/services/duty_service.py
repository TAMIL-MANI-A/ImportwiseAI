import requests
import time

# Cache storage
_cache: dict = {
    "rates": None,
    "fetched_at": None
}

CACHE_DURATION = 900   # 15 minutes


def _fetch_rates():
    """
    Fetch fresh exchange rates from API
    Base currency = USD
    """

    url = "https://open.er-api.com/v6/latest/USD"

    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    _cache["rates"] = data["rates"]
    _cache["fetched_at"] = time.time()

    return _cache["rates"]


def _get_rates():
    """
    Return cached rates if they are still valid
    Otherwise fetch fresh ones
    """

    if _cache["rates"] and (time.time() - _cache["fetched_at"] < CACHE_DURATION):
        return _cache["rates"]

    return _fetch_rates()


def get_exchange_rate(from_currency: str, to_currency: str = "INR"):
    """
    Returns exchange rate between two currencies
    Uses cross-currency formula if needed
    """

    rates = _get_rates()

    if from_currency == "USD":
        return rates[to_currency]

    usd_to_from = rates[from_currency]
    usd_to_to = rates[to_currency]

    return usd_to_to / usd_to_from


def convert_to_inr(amount: float, currency: str):
    """
    Convert any currency amount into INR
    """

    rate = get_exchange_rate(currency, "INR")

    inr_value = amount * rate

    return {
        "original_amount": amount,
        "currency": currency,
        "rate_used": rate,
        "inr_amount": round(inr_value, 2)
    }


def safe_convert(amount: float, currency: str):
    """
    Safe wrapper so program never crashes
    """

    try:
        return convert_to_inr(amount, currency)
    except Exception as e:
        print("Currency conversion error:", e)
        return {
            "original_amount": amount,
            "currency": currency,
            "rate_used": None,
            "inr_amount": None
        }


if __name__ == "__main__":

    print("Test USD → INR")
    print(safe_convert(45.99, "USD"))

    print("Test EUR → INR")
    print(safe_convert(45.99, "EUR"))

    print("Test GBP → INR")
    print(safe_convert(45.99, "GBP"))
from decimal import Decimal, ROUND_HALF_UP


# -----------------------------
# CONSTANT TAX RATES
# -----------------------------

LANDING_CHARGE_RATE = Decimal("0.01")   # 1% landing charge
SWS_RATE = Decimal("0.10")              # 10% Social Welfare Surcharge


# Basic Customs Duty rates
BCD_RATES = {
    "electronics": Decimal("0.15"),
    "clothing": Decimal("0.10"),
    "furniture": Decimal("0.20"),
    "toys": Decimal("0.20"),
    "books": Decimal("0.00"),      # books duty free
    "machinery": Decimal("0.075"),
    "beauty": Decimal("0.10"),
    "default": Decimal("0.15")
}


# IGST rates
IGST_RATES = {
    "electronics": Decimal("0.18"),
    "clothing": Decimal("0.12"),
    "furniture": Decimal("0.18"),
    "toys": Decimal("0.18"),
    "books": Decimal("0.00"),
    "machinery": Decimal("0.18"),
    "beauty": Decimal("0.18"),
    "default": Decimal("0.18")
}


# -----------------------------
# MAIN DUTY CALCULATION
# -----------------------------

def calculate_duty(price_inr, category="default"):
    """
    Calculates import duty for India.
    Returns a full duty breakdown.
    """

    price = Decimal(str(price_inr))

    # Step 1: Landing charge
    landing_charge = price * LANDING_CHARGE_RATE

    # Step 2: Assessable value
    assessable_value = price + landing_charge

    # Step 3: BCD
    bcd_rate = BCD_RATES.get(category, BCD_RATES["default"])
    bcd = assessable_value * bcd_rate

    # Step 4: SWS
    sws = bcd * SWS_RATE

    # Step 5: IGST base
    igst_base = assessable_value + bcd + sws

    # Step 6: IGST
    igst_rate = IGST_RATES.get(category, IGST_RATES["default"])
    igst = igst_base * igst_rate

    # Step 7: Total duty
    total_duty = bcd + sws + igst

    # Step 8: Landed cost
    landed_cost = price + total_duty

    q = Decimal("0.01")

    result = {
        "price_inr": float(price.quantize(q, ROUND_HALF_UP)),
        "assessable_value": float(assessable_value.quantize(q, ROUND_HALF_UP)),
        "bcd": float(bcd.quantize(q, ROUND_HALF_UP)),
        "sws": float(sws.quantize(q, ROUND_HALF_UP)),
        "igst": float(igst.quantize(q, ROUND_HALF_UP)),
        "total_duty": float(total_duty.quantize(q, ROUND_HALF_UP)),
        "landed_cost": float(landed_cost.quantize(q, ROUND_HALF_UP)),
        "category": category
    }

    return result


# -----------------------------
# SAFE WRAPPER
# -----------------------------

def safe_calculate(price, category="default"):
    """
    Prevents crash if calculation fails
    """

    try:
        return calculate_duty(price, category)

    except Exception as e:

        print("Duty calculation error:", e)

        return {
            "price_inr": price,
            "assessable_value": None,
            "bcd": None,
            "sws": None,
            "igst": None,
            "total_duty": None,
            "landed_cost": None,
            "category": category
        }


# -----------------------------
# CATEGORY LIST
# -----------------------------

def get_categories():
    """
    Returns available duty categories
    """

    return list(BCD_RATES.keys())


# -----------------------------
# FORMAT DUTY RECEIPT
# -----------------------------

def format_breakdown(data):

    print("\n------ Import Duty Breakdown ------")

    print(f"Product Price      : ₹{data['price_inr']:>10,.2f}")
    print(f"Assessable Value   : ₹{data['assessable_value']:>10,.2f}")
    print(f"Basic Customs Duty : ₹{data['bcd']:>10,.2f}")
    print(f"SWS (10%)          : ₹{data['sws']:>10,.2f}")
    print(f"IGST               : ₹{data['igst']:>10,.2f}")
    print(f"Total Duty         : ₹{data['total_duty']:>10,.2f}")
    print(f"Landed Cost        : ₹{data['landed_cost']:>10,.2f}")


# -----------------------------
# TEST BLOCK
# -----------------------------

if __name__ == "__main__":

    print("Test 1 — Electronics (Sony Headphones)")

    result = safe_calculate(23369, "electronics")
    format_breakdown(result)


    print("\nTest 2 — Clothing")

    result = safe_calculate(5000, "clothing")
    format_breakdown(result)


    print("\nTest 3 — Machinery")

    result = safe_calculate(15000, "machinery")
    format_breakdown(result)


    print("\nTest 4 — Books (Duty Free)")

    result = safe_calculate(2000, "books")
    format_breakdown(result)