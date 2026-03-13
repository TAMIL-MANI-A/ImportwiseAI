from flask import Flask, request, jsonify

from services.currency_service import safe_convert
from services.delivery_service import safe_calculate_delivery
from services.duty_service import safe_calculate
from services.price_compare_service import safe_compare
from services.ai_agent_service import safe_ai_analysis
from services.price_search_service import compare_prices_across_sites
from scraper.product_scraper import scrape_product


app = Flask(__name__)


# ---------------------------------
# HEALTH CHECK
# ---------------------------------

@app.route("/")
def home():
    return {
        "status": "ImportWise AI Backend Running"
    }


# ---------------------------------
# MAIN ANALYSIS ENDPOINT
# ---------------------------------

@app.route("/analyze", methods=["POST"])
def analyze_product():

    data = request.json

    url = data.get("url")
    weight = data.get("weight", 1.2)
    origin_country = data.get("origin_country", "china")
    category = data.get("category", "electronics")
    market_price = data.get("market_price", 39999)

    # 1️⃣ Scrape product details from URL
    if not url:
         return {"error": "Product URL is required"}, 400
         
    scraped_data = scrape_product(url)
    
    if "error" in scraped_data:
        return {"error": scraped_data["error"]}, 400
        
    product_name = scraped_data.get("name", "Unknown Product")
    
    # Extract numerical price from raw scraped string (e.g. '$299.00' -> 299.0)
    raw_price = scraped_data.get("price", "0")
    import re
    price_numbers = re.findall(r"[\d\.]+", raw_price)
    price = float(price_numbers[0]) if price_numbers else 0.0
    
    # Determine currency from prefix, defaulting to USD
    currency = "USD"
    if "€" in raw_price: currency = "EUR"
    elif "£" in raw_price: currency = "GBP"

    # 2️⃣ Convert currency
    converted = safe_convert(price, currency)

    price_inr = converted["inr_amount"]

    # 2️⃣ Calculate delivery
    delivery = safe_calculate_delivery(weight, origin_country)

    shipping_cost = delivery["total_shipping_cost"]

    # 3️⃣ Calculate duty
    duty = safe_calculate(price_inr + shipping_cost, category)

    landed_cost = duty["landed_cost"]

    # 4️⃣ Compare market price
    comparison = safe_compare(landed_cost, market_price)

    profit_margin = comparison["margin_percent"]

    # 5️⃣ AI analysis
    ai_data = {
        "product_name": product_name,
        "category": category,
        "international_price": price_inr,
        "shipping_cost": shipping_cost,
        "import_duty": duty["total_duty"],
        "bcd_duty": duty.get("bcd", 0),
        "igst": duty.get("igst", 0),
        "delivery_days": delivery.get("estimated_delivery_days", 7),
        "landed_cost": landed_cost,
        "market_price": market_price,
        "profit_margin": profit_margin
    }

    ai_result = safe_ai_analysis(ai_data)

    # ---------------------------------
    # FINAL RESPONSE
    # ---------------------------------

    result = {
        "product": product_name,

        "currency_conversion": converted,

        "delivery_estimate": delivery,

        "duty_calculation": duty,

        "price_comparison": comparison,

        "ai_recommendation": ai_result
    }

    return jsonify(result)



# ---------------------------------
# MULTI-SITE PRICE COMPARISON
# ---------------------------------

@app.route("/compare-prices", methods=["POST"])
def compare_prices():
    data = request.json
    product_name = data.get("product_name", "").strip()

    if not product_name:
        return {"error": "product_name is required"}, 400

    try:
        result = compare_prices_across_sites(product_name)
        return jsonify(result)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"error": f"Comparison failed: {str(e)}"}, 500


# ---------------------------------
# CHAT ENDPOINT
# ---------------------------------

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    messages = data.get("messages", [])

    if not messages:
        return {"error": "Messages are required"}, 400

    try:
        from openai import OpenAI
        import os
        
        client = OpenAI(
            base_url="https://router.huggingface.co/v1",
            api_key=os.environ.get("HF_TOKEN"),
        )
        
        # Inject our system prompt if missing
        if not any(m.get("role") == "system" for m in messages):
            messages.insert(0, {
                "role": "system", 
                "content": "You are ImportWise, a helpful assistant specialized in Indian customs, duties, and import regulations. Answer questions concisely based on the user's previously analyzed product."
            })

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b:groq",
            messages=messages,
            max_tokens=500
        )

        reply = response.choices[0].message.content
        return {"reply": reply}

    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"error": f"AI Chat Failed: {str(e)}"}, 500


# ---------------------------------
# RUN SERVER
# ---------------------------------

if __name__ == "__main__":

    app.run(debug=True, port=5000)