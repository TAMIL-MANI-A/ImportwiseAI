# ai_agent_service.py

import os
from dotenv import load_dotenv

try:
    from openai import OpenAI
except ImportError:
    pass

load_dotenv()
# -----------------------------
# PROMPT BUILDER
# -----------------------------

def build_prompt(data):

    prompt = f"""
You are an expert import compliance and profitability analyzer.
The user wants to know the exact breakdown of importing this product to India.
Provide your answer EXACTLY following this format and do not add extra conversational text before or after:

• Estimated customs duty
• GST on import
• Total landed cost in INR
• Import restrictions
• Estimated delivery time
• Comparison with Indian marketplace prices

Output example:
"Total landed cost ₹X. Same product on Amazon India costs ₹Y. Recommendation: [Buy locally / Import it]."

--- DATA START ---
Product Name: {data.get('product_name', 'Unknown product')}
Category: {data.get('category', 'electronics')}

Estimated Customs Duty (BCD + SWS): ₹{data.get('bcd_duty', 'Calculated by logic')}
GST on Import (IGST): ₹{data.get('igst', 'Calculated by logic')}
Total Landed Cost: ₹{data.get('landed_cost', 'Unknown')}
Estimated Delivery: {data.get('delivery_days', 7)} days
Indian Market Price: ₹{data.get('market_price', 'Unknown')}
--- DATA END ---

Generate the response now:
"""

    return prompt


# -----------------------------
# CALL HUGGINGFACE AI
# -----------------------------

def analyze_product(data):

    prompt = build_prompt(data)

    from openai import OpenAI
    client = OpenAI(
        base_url="https://router.huggingface.co/v1",
        api_key=os.environ.get("HF_TOKEN"),
    )

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b:groq",
        messages=[
            {"role": "system", "content": "You are a helpful assistant specialized in Indian customs, duties, and import regulations. You provide concise, direct answers based on provided data."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=500
    )

    result = response.choices[0].message.content

    return result


# -----------------------------
# SAFE WRAPPER
# -----------------------------

def safe_ai_analysis(data):

    try:
        return analyze_product(data)

    except Exception as e:

        print("AI analysis error:", e)

        return "AI analysis failed"


# -----------------------------
# TEST BLOCK
# -----------------------------

if __name__ == "__main__":

    test_data = {
        "product_name": "Sony WH-1000XM5 Headphones",
        "international_price": 23369,
        "shipping_cost": 660,
        "import_duty": 8443,
        "landed_cost": 32446,
        "market_price": 39999,
        "profit_margin": 23.2
    }

    result = safe_ai_analysis(test_data)

    print("\n------ AI Import Recommendation ------\n")

    print(result)