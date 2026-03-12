# delivery_service.py

from decimal import Decimal, ROUND_HALF_UP


# -----------------------------
# SHIPPING RATE TABLE
# -----------------------------

# Base shipping rates per kg (example estimates)
SHIPPING_RATES = {
    "china": Decimal("450"),
    "usa": Decimal("850"),
    "uk": Decimal("750"),
    "germany": Decimal("800"),
    "japan": Decimal("700"),
    "default": Decimal("900")
}


# Estimated delivery days
DELIVERY_DAYS = {
    "china": 7,
    "usa": 10,
    "uk": 9,
    "germany": 10,
    "japan": 8,
    "default": 12
}


# Packaging charge
PACKAGING_COST = Decimal("120")


# -----------------------------
# SHIPPING COST CALCULATION
# -----------------------------

def calculate_delivery(weight_kg, origin_country="default"):

    weight = Decimal(str(weight_kg))

    rate = SHIPPING_RATES.get(origin_country, SHIPPING_RATES["default"])

    shipping_cost = weight * rate

    total_shipping = shipping_cost + PACKAGING_COST

    delivery_days = DELIVERY_DAYS.get(origin_country, DELIVERY_DAYS["default"])

    q = Decimal("0.01")

    return {
        "weight_kg": float(weight.quantize(q, ROUND_HALF_UP)),
        "shipping_rate_per_kg": float(rate),
        "shipping_cost": float(shipping_cost.quantize(q, ROUND_HALF_UP)),
        "packaging_cost": float(PACKAGING_COST),
        "total_shipping_cost": float(total_shipping.quantize(q, ROUND_HALF_UP)),
        "estimated_delivery_days": delivery_days,
        "origin_country": origin_country
    }


# -----------------------------
# SAFE WRAPPER
# -----------------------------

def safe_calculate_delivery(weight, origin_country="default"):

    try:

        return calculate_delivery(weight, origin_country)

    except Exception as e:

        print("Delivery calculation error:", e)

        return {
            "weight_kg": weight,
            "shipping_rate_per_kg": None,
            "shipping_cost": None,
            "packaging_cost": None,
            "total_shipping_cost": None,
            "estimated_delivery_days": None,
            "origin_country": origin_country
        }


# -----------------------------
# FORMAT DELIVERY RECEIPT
# -----------------------------

def format_delivery(data):

    print("\n------ Delivery Estimate ------")

    print(f"Origin Country      : {data['origin_country']}")
    print(f"Weight              : {data['weight_kg']} kg")
    print(f"Shipping Cost       : ₹{data['shipping_cost']:>10,.2f}")
    print(f"Packaging Cost      : ₹{data['packaging_cost']:>10,.2f}")
    print(f"Total Shipping      : ₹{data['total_shipping_cost']:>10,.2f}")
    print(f"Delivery Time       : {data['estimated_delivery_days']} days")


# -----------------------------
# TEST BLOCK
# -----------------------------

if __name__ == "__main__":

    print("Test 1 — China Shipping")

    result = safe_calculate_delivery(1.2, "china")

    format_delivery(result)


    print("\nTest 2 — USA Shipping")

    result = safe_calculate_delivery(0.8, "usa")

    format_delivery(result)