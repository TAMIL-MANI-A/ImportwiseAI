# 🌍 ImportWise AI

**Next-Gen Import Profitability & Customs Engine**

ImportWise AI is a powerful intelligence platform designed to help Indian e-commerce sellers, dropshippers, and consumers calculate the true landed cost of importing products. It instantly scrapes product data from international URLs, calculates accurate customs duties and IGST, evaluates shipping costs, and uses advanced AI to synthesize a "Buy vs. Import" recommendation based on real-time Indian marketplace prices.

Built for the **2026 Hackathon**.

![Dashboard Preview](https://via.placeholder.com/800x400?text=ImportWise+AI+Dashboard)

---

## 🚀 Key Features

*   **URL Intelligence Scraping:** Paste any international Amazon/eBay link. Our robust regex parsing engine instantly extracts product names and category slugs without relying on fragile external web scrapers.
*   **Precision Duty Math Engine:** Built-in calculators for Indian Basic Customs Duty (BCD), Social Welfare Surcharge (SWS 10%), and IGST (18%) across multiple product categories (Electronics, Clothing, Furniture, Books, Machinery).
*   **Global Shipping Estimator:** Calculates flat-rate or weight-based shipping and dynamically projects delivery timelines based on the country of origin (China, USA, UK, Germany, Japan).
*   **Multi-Site Price Comparison:** A unified search engine that simultaneously queries AI models for estimated comparative prices across Amazon.com, eBay, Amazon.in, and Flipkart to find the absolute cheapest sourcing option.
*   **HuggingFace AI Recommendations:** Powered by `gpt-oss-120b:groq`, the app analyzes the financial data and automatically flags import restrictions (e.g., banned items) and calculates your exact profit margin vs. buying locally.
*   **Premium Glassmorphism UI:** A stunning, modern, dark-mode dashboard built in Streamlit featuring neon accents, responsive metric cards, and CSS-optimized layout.
*   **Interactive AI Chat:** A contextual AI assistant embedded directly in the dashboard that remembers your analyzed product and answers specific questions about Indian import regulations.

---

## 🛠️ Technology Stack

*   **Frontend:** Streamlit, Vanilla CSS (Glassmorphism design system)
*   **Backend:** Python 3, Flask REST API
*   **AI Models:** HuggingFace Inference API (`openai/gpt-oss-120b:groq`)
*   **Data Processing:** `re`, `urllib.parse`, `json`, Currency Exchange API
*   **Math Calculations:** Python `Decimal` library (to prevent floating-point duty errors)

---

## 🏗️ Project Architecture

```
hackton/
│
├── backend/
│   ├── main.py                  # Core Flask REST server linking all modules
│   ├── .env                     # Environment variables (HF_TOKEN, etc.)
│   │
│   ├── forntend/                  
│   │   └── app.py               # Streamlit UI Dashboard
│   │
│   ├── scraper/
│   │   ├── amazon_scraper.py    # Robust URL regex parser
│   │   └── product_scraper.py   # Main scraper orchestrator
│   │
│   └── services/
│       ├── ai_agent_service.py     # HuggingFace analytical prompts & wrappers
│       ├── price_search_service.py # Multi-site comparative price estimation
│       ├── duty_service.py         # Tax & Tariff math (BCD, SWS, IGST)
│       ├── delivery_service.py     # Logistics estimates
│       └── currency_service.py     # USD/EUR/GBP to INR conversions
```

---

## ⚙️ How It Works (The Pipeline)

1.  **Input:** User pastes a product URL (e.g., `amazon.com/dp/...`) into the Streamlit UI.
2.  **Scraping:** The Flask backend `scrape_product` endpoint parses the URL slug to identify the product.
3.  **Financials:** 
    *   `currency_service.py` converts the listed price to INR.
    *   `delivery_service.py` estimates shipping.
    *   `duty_service.py` calculates exactly how much Indian customs will charge.
4.  **Market Analysis:** The app generates comparative prices for local Indian markets.
5.  **AI Synthesis:** The HuggingFace LLM ingests all the math and outputs a human-readable recommendation ("🚢 Import it" or "🏪 Buy locally") and checks the product against restricted lists.
6.  **Display:** Streamlit renders the breakdown visually.

*We also built a fail-safe system! If the AI server times out while finding comparison prices, the app automatically generates synthetic mathematical fallbacks so the UI never crashes.*

---

## 💻 Installation & Setup

### Prerequisites
*   Python 3.9+
*   HuggingFace API Key (for the `gpt-oss-120b:groq` model)
*   ExchangeRate-API Key (Optional, defaults to 85 INR fallback)

### Instructions

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/yourusername/importwise-ai.git
    cd importwise-ai/backend
    ```

2.  **Set up Virtual Environment**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use: venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install flask streamlit requests python-dotenv openai beautifulsoup4
    ```

4.  **Configure Environment Variables**
    Create a `.env` file in the `backend/` directory:
    ```ini
    HF_TOKEN="your_huggingface_token_here"
    EXCHANGE_API_KEY="your_exchange_key_here"
    ```

5.  **Run the Servers (Simultaneously)**
    
    *Terminal 1 (Flask Backend):*
    ```bash
    python main.py
    ```
    
    *Terminal 2 (Streamlit Frontend):*
    ```bash
    streamlit run forntend/app.py
    ```

6.  **Access the Dashboard**
    Open your browser to `http://localhost:8503`

---

## 🚧 Future Roadmap
*   Direct API integration with Indian Customs (ICEGATE) databases for live HSM code lookups.
*   User authentication via Supabase to save import calculation history.
*   Browser extension to overlay ImportWise data directly on Amazon.com pages.
