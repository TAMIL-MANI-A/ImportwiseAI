import streamlit as st
import requests
import time

st.set_page_config(
    page_title="ImportWise AI | Premium",
    page_icon="💎",
    layout="wide"
)

# ---------- Premium UI Theme (Glassmorphism & Neon) ----------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');

* {
    font-family: 'Outfit', sans-serif;
}

.stApp {
    background: radial-gradient(circle at top right, #1e293b, #0f172a, #020617);
    color: #f8fafc;
}

[data-testid="stHeader"] {
    background: rgba(0,0,0,0);
}

/* Glassmorphism Card Base */
.glass-card {
    background: rgba(30, 41, 59, 0.4);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 20px;
    padding: 2rem;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    margin-bottom: 2rem;
    transition: all 0.3s ease;
}

.glass-card:hover {
    border: 1px solid rgba(59, 130, 246, 0.5);
    transform: translateY(-5px);
    box-shadow: 0 12px 40px 0 rgba(59, 130, 246, 0.2);
}

/* Metrics Cards */
.metric-container {
    padding: 1.5rem;
    text-align: center;
}

.metric-label {
    font-size: 0.9rem;
    font-weight: 300;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.metric-value {
    font-size: 2.2rem;
    font-weight: 700;
    background: linear-gradient(90deg, #22c55e, #3b82f6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-top: 5px;
}

.neon-border {
    border-bottom: 2px solid #3b82f6;
    width: 40px;
    margin: 10px auto;
}

/* Titles */
.hero-title {
    font-size: 4rem;
    font-weight: 800;
    text-align: center;
    background: linear-gradient(90deg, #f8fafc, #94a3b8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0;
}

.hero-subtitle {
    text-align: center;
    color: #64748b;
    font-size: 1.2rem;
    margin-bottom: 3rem;
    letter-spacing: 2px;
}

/* Animated Button */
.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #3b82f6, #8b5cf6) !important;
    border: none !important;
    color: white !important;
    padding: 0.8rem !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    box-shadow: 0 4px 15px rgba(59, 130, 246, 0.4) !important;
    transition: all 0.3s ease !important;
}

.stButton > button:hover {
    transform: scale(1.02) !important;
    box-shadow: 0 8px 25px rgba(59, 130, 246, 0.6) !important;
}

/* Input Styling */
.stTextInput > label {
    display: none !important;
}
.stTextInput > div > div > input {
    background: rgba(15, 23, 42, 0.8) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    color: white !important;
    border-radius: 12px !important;
}

</style>
""", unsafe_allow_html=True)

# ---------- Header ----------

st.markdown('<p class="hero-title">IMPORTWISE <span style="color:#3b82f6">AI</span></p>', unsafe_allow_html=True)
st.markdown('<p class="hero-subtitle">NEXT-GEN IMPORT PROFITABILITY ENGINE</p>', unsafe_allow_html=True)

# ---------- Input Hero Section ----------

col_l, col_m, col_r = st.columns([1, 2, 1])

with col_m:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    product_url = st.text_input(
        "🔗 PASTE PRODUCT URL",
        "https://www.amazon.com/dp/B09XS7JWHH"
    )
    analyze_click = st.button("RUN SMART ANALYSIS")
    st.markdown('</div>', unsafe_allow_html=True)

# ---------- Analysis Logic ----------

if analyze_click:
    with st.spinner("🔍 Scraping product · Calculating duties · Comparing markets..."):
        time.sleep(1.0)
        try:
            response = requests.post("http://127.0.0.1:5000/analyze", json={"url": product_url})
            if response.status_code == 200:
                data = response.json()
                duty  = data.get("duty_calculation", {})
                deliv = data.get("delivery_estimate", {})
                comp  = data.get("price_comparison", {})
                ai_rec = data.get("ai_recommendation", "")

                # Save context for chat
                st.session_state["product_context"] = (
                    f"Product: {data.get('product','Unknown')}, "
                    f"Landed: ₹{duty.get('landed_cost')}, "
                    f"Market: ₹{comp.get('selling_price')}"
                )
                st.session_state["messages"] = [
                    {"role": "system", "content": "You are ImportWise AI. " + st.session_state["product_context"]}
                ]

                # ── Product Title ──
                st.markdown(f"## 📦 {data.get('product', 'Product Analysis')}")

                # ── 3 Hero Metric Cards ──
                c1, c2, c3 = st.columns(3)
                for col, label, val in [
                    (c1, "TOTAL LANDED COST", f"₹{duty.get('landed_cost', 0):,.0f}"),
                    (c2, "IMPORT DUTY + GST",  f"₹{duty.get('total_duty',  0):,.0f}"),
                    (c3, "ROI MARGIN",          f"{comp.get('margin_percent', 0):+.1f}%"),
                ]:
                    with col:
                        st.markdown(f"""
                        <div class="glass-card metric-container">
                            <div class="metric-label">{label}</div>
                            <div class="metric-value">{val}</div>
                            <div class="neon-border"></div>
                        </div>""", unsafe_allow_html=True)

                # ── Full Duty & Cost Breakdown ──
                st.markdown("""<div class="glass-card">
                <h4 style="margin-top:0">📋 Complete Import Cost Breakdown</h4>""", unsafe_allow_html=True)

                b1, b2 = st.columns(2)
                with b1:
                    st.markdown(f"""
                    <table style="width:100%;color:#f8fafc;font-size:0.95rem;border-collapse:collapse;">
                    <tr><td style="padding:8px 0;color:#94a3b8;">🏷️ Product price (converted)</td>
                        <td style="text-align:right;font-weight:600;">₹{duty.get('price_inr',0):,.0f}</td></tr>
                    <tr><td style="padding:8px 0;color:#94a3b8;">📦 Assessable value (incl. 1% landing)</td>
                        <td style="text-align:right;font-weight:600;">₹{duty.get('assessable_value',0):,.0f}</td></tr>
                    <tr><td style="padding:8px 0;color:#94a3b8;">🏛️ Basic Customs Duty (BCD)</td>
                        <td style="text-align:right;font-weight:600;">₹{duty.get('bcd',0):,.0f}</td></tr>
                    <tr><td style="padding:8px 0;color:#94a3b8;">➕ Social Welfare Surcharge (SWS 10%)</td>
                        <td style="text-align:right;font-weight:600;">₹{duty.get('sws',0):,.0f}</td></tr>
                    <tr style="border-top:1px solid rgba(255,255,255,0.1)">
                        <td style="padding:8px 0;color:#f59e0b;font-weight:700;">💰 GST on Import (IGST 18%)</td>
                        <td style="text-align:right;font-weight:700;color:#f59e0b;">₹{duty.get('igst',0):,.0f}</td></tr>
                    <tr style="border-top:2px solid #3b82f6;">
                        <td style="padding:10px 0;color:#22c55e;font-weight:800;font-size:1.05rem;">🎯 TOTAL LANDED COST</td>
                        <td style="text-align:right;font-weight:800;color:#22c55e;font-size:1.05rem;">₹{duty.get('landed_cost',0):,.0f}</td></tr>
                    </table>""", unsafe_allow_html=True)

                with b2:
                    delivery_days = deliv.get('estimated_delivery_days', 'N/A')
                    shipping_cost = deliv.get('total_shipping_cost', 0)
                    origin = deliv.get('origin_country', 'N/A').upper()
                    market_price = comp.get('selling_price', 0)
                    profit = comp.get('profit', 0)
                    verdict = comp.get('recommendation', '')
                    verdict_color = "#22c55e" if "EXCELLENT" in verdict or "GOOD" in verdict else "#f59e0b" if "LOW" in verdict else "#ef4444"

                    st.markdown(f"""
                    <table style="width:100%;color:#f8fafc;font-size:0.95rem;border-collapse:collapse;">
                    <tr><td style="padding:8px 0;color:#94a3b8;">🚢 Shipping cost ({origin})</td>
                        <td style="text-align:right;font-weight:600;">₹{shipping_cost:,.0f}</td></tr>
                    <tr><td style="padding:8px 0;color:#94a3b8;">⏱️ Estimated delivery</td>
                        <td style="text-align:right;font-weight:600;">{delivery_days} days</td></tr>
                    <tr><td style="padding:8px 0;color:#94a3b8;">🏪 Indian market price</td>
                        <td style="text-align:right;font-weight:600;">₹{market_price:,.0f}</td></tr>
                    <tr><td style="padding:8px 0;color:#94a3b8;">💹 Profit vs market</td>
                        <td style="text-align:right;font-weight:600;">₹{profit:,.0f}</td></tr>
                    <tr style="border-top:1px solid rgba(255,255,255,0.1)">
                        <td style="padding:8px 0;color:#94a3b8;">📦 Import category</td>
                        <td style="text-align:right;font-weight:600;">{duty.get('category','N/A').upper()}</td></tr>
                    <tr style="border-top:2px solid #3b82f6;">
                        <td colspan="2" style="padding:10px 0;font-weight:800;font-size:1rem;color:{verdict_color};">
                        📊 {verdict}</td></tr>
                    </table>""", unsafe_allow_html=True)

                st.markdown("</div>", unsafe_allow_html=True)

                # ── Import Restrictions Check ──
                restriction_keywords = ["banned", "prohibited", "restricted", "not allowed", "cannot import"]
                has_restriction = any(kw in ai_rec.lower() for kw in restriction_keywords)
                if has_restriction:
                    st.warning("⚠️ **Import Restriction Detected** — Check AI report below for details.")
                else:
                    st.success("✅ **No Import Restrictions Detected** — Product appears importable to India.")

                # ── Market Verdict Banner ──
                if profit is not None and profit > 0:
                    st.info(f"🚢 **Total landed cost ₹{duty.get('landed_cost',0):,.0f}. Same product on Indian market costs ₹{market_price:,.0f}. You can make ₹{profit:,.0f} profit. Recommendation: Import it.**")
                else:
                    st.info(f"🏪 **Total landed cost ₹{duty.get('landed_cost',0):,.0f}. Same product on Indian market costs ₹{market_price:,.0f}. Recommendation: Buy locally.**")

                # ── AI Intelligence Report ──
                st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                st.markdown("#### 🧠 AI INTELLIGENCE REPORT")
                st.markdown(ai_rec)
                st.markdown('</div>', unsafe_allow_html=True)

            else:
                err = response.json().get("error", "Unknown error")
                st.error(f"Analysis Failed: {err}")
        except Exception as e:
            st.error(f"Backend Error: {str(e)}")

# ---------- Footer ----------

st.markdown("---")
st.markdown("<p style='text-align:center; color:#64748b;'>Made with ❤️ for Hackathon 2026</p>", unsafe_allow_html=True)


# ---------- Multi-Site Price Comparison ----------

st.markdown("---")
st.markdown('<p style="font-size:1.8rem; font-weight:800; text-align:center; background:linear-gradient(90deg,#f8fafc,#94a3b8);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">🌐 COMPARE PRICES ACROSS SITES</p>', unsafe_allow_html=True)
st.markdown('<p style="text-align:center; color:#94a3b8; margin-bottom:1.5rem;">Search Amazon, Flipkart, eBay — we find the cheapest option & tell you whether to import or buy locally</p>', unsafe_allow_html=True)

cmp_l, cmp_m, cmp_r = st.columns([1, 2, 1])
with cmp_m:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    product_search = st.text_input(
        "🔍 PRODUCT NAME TO COMPARE",
        placeholder="e.g. Sony WH-1000XM5, iPhone 15 Pro, MacBook Air M2"
    )
    compare_click = st.button("🌐 FIND CHEAPEST OPTION", key="compare_btn")
    st.markdown('</div>', unsafe_allow_html=True)

if compare_click:
    if not product_search.strip():
        st.warning("Please enter a product name to compare.")
    else:
        with st.spinner(f"Searching across Amazon, Flipkart, eBay for **{product_search}**... This may take ~30 seconds ⏳"):
            try:
                cmp_resp = requests.post(
                    "http://127.0.0.1:5000/compare-prices",
                    json={"product_name": product_search},
                    timeout=120
                )
                if cmp_resp.status_code == 200:
                    cmp_data = cmp_resp.json()
                    results = cmp_data.get("results", [])
                    recommendation = cmp_data.get("recommendation", "")

                    # Recommendation banner
                    if recommendation:
                        if "BUY LOCALLY" in recommendation or "locally" in recommendation.lower():
                            st.success(f"🏆 **{recommendation}**")
                        else:
                            st.info(f"🚢 **{recommendation}**")

                    # Results table
                    if results:
                        st.markdown("#### 📊 Price Breakdown by Platform")

                        # Build rows
                        rows_html = ""
                        for i, r in enumerate(results):
                            if r.get("error"):
                                rows_html += f"""
                                <tr style="opacity:0.4;">
                                    <td>{r['platform']}</td>
                                    <td colspan="4" style="text-align:center;">Could not fetch data</td>
                                </tr>"""
                                continue

                            rank_badge = ""
                            if i == 0:
                                rank_badge = '<span style="background:#22c55e;color:#fff;border-radius:6px;padding:2px 8px;font-size:0.75rem;font-weight:700;">CHEAPEST</span>'

                            dest_tag = "🚢 Import" if r.get("is_international") else "🏪 Local"
                            orig = f"{r.get('currency','')} {r.get('original_price',''):,.0f}" if r.get("original_price") else "—"
                            duty_str = f"₹{r.get('import_duty',0):,.0f}" if r.get("is_international") else "—"
                            landed = f"₹{r.get('landed_cost_inr',0):,.0f}"

                            rows_html += f"""
                            <tr style="border-bottom:1px solid rgba(255,255,255,0.07);">
                                <td style="padding:12px 8px;">{rank_badge} {r['platform']}</td>
                                <td style="text-align:center;">{dest_tag}</td>
                                <td style="text-align:center;">{orig}</td>
                                <td style="text-align:center;">{duty_str}</td>
                                <td style="text-align:center;font-weight:700;color:#22c55e;">{landed}</td>
                            </tr>"""

                        st.markdown(f"""
                        <div class="glass-card" style="padding:1.2rem;">
                        <table style="width:100%;border-collapse:collapse;color:#f8fafc;font-size:0.95rem;">
                            <thead>
                                <tr style="border-bottom:2px solid #3b82f6;color:#94a3b8;font-weight:600;text-transform:uppercase;letter-spacing:1px;">
                                    <th style="padding:10px 8px;text-align:left;">Platform</th>
                                    <th style="text-align:center;">Type</th>
                                    <th style="text-align:center;">Original Price</th>
                                    <th style="text-align:center;">Import Duty</th>
                                    <th style="text-align:center;">Total Cost (INR)</th>
                                </tr>
                            </thead>
                            <tbody>{rows_html}</tbody>
                        </table>
                        <p style="margin-top:1rem;font-size:0.8rem;color:#64748b;">
                            * Import costs include ~30% duty + IGST + ₹1,500 flat shipping. Local prices are as-is.
                        </p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.warning("No results found. Try a different product name.")
                else:
                    st.error(f"Comparison failed: {cmp_resp.json().get('error', 'Unknown error')}")
            except Exception as e:
                st.error(f"Error: {str(e)}")

# ---------- Chat Interface ----------

st.divider()
st.subheader("💬 Ask ImportWise AI")

if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "system", "content": "You are ImportWise, a helpful assistant specialized in Indian customs, duties, and import regulations."}
    ]

for dict_msg in st.session_state.messages:
    if dict_msg["role"] != "system":
        with st.chat_message(dict_msg["role"]):
            st.markdown(dict_msg["content"])

if prompt := st.chat_input("Ask a question about this import..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                chat_response = requests.post(
                    "http://127.0.0.1:5000/chat",
                    json={"messages": st.session_state.messages}
                )
                if chat_response.status_code == 200:
                    reply = chat_response.json().get("reply", "I couldn't process that.")
                    st.markdown(reply)
                    st.session_state.messages.append({"role": "assistant", "content": reply})
                else:
                    st.error("AI failed to respond.")
            except Exception as e:
                st.error("Chat Error.")
