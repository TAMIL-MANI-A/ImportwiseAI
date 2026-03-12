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
    product_url = st.text_input("🔗 PASTE PRODUCT URL", "https://www.amazon.com/dp/B09XS7JWHH")
    analyze_click = st.button("RUN SMART ANALYSIS")
    st.markdown('</div>', unsafe_allow_html=True)

# ---------- Analysis Logic ----------

if analyze_click:
    with st.spinner("Decoding Regulations & Market Data..."):
        time.sleep(1.2)
        try:
            response = requests.post( "http://127.0.0.1:5000/analyze", json={"url": product_url} )
            if response.status_code == 200:
                data = response.json()
                
                # Context for chat
                st.session_state["product_context"] = f"Product: {data.get('product', 'Unknown')}, Landed: ₹{data.get('duty_calculation', {}).get('landed_cost')}, Market: ₹{data.get('price_comparison', {}).get('selling_price')}"
                st.session_state["messages"] = [
                    {"role": "system", "content": "You are ImportWise AI. " + st.session_state["product_context"]}
                ]

                # --- Results Dashboard ---
                st.markdown(f"### 📦 {data.get('product', 'Product Analysis')}")
                
                grid_l, grid_m, grid_r = st.columns(3)
                
                metrics = [
                    ("LANDED COST", f"₹{data['duty_calculation']['landed_cost']}", grid_l),
                    ("PROFIT POTENTIAL", f"₹{data['price_comparison']['profit']}", grid_m),
                    ("ROI MARGIN", f"{data['price_comparison']['margin_percent']}%", grid_r)
                ]

                for label, val, col in metrics:
                    with col:
                        st.markdown(f"""
                        <div class="glass-card metric-container">
                            <div class="metric-label">{label}</div>
                            <div class="metric-value">{val}</div>
                            <div class="neon-border"></div>
                        </div>
                        """, unsafe_allow_html=True)

                # --- AI Core Recommendation ---
                st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                st.markdown("#### 🧠 AI INTELLIGENCE REPORT")
                st.info(data["ai_recommendation"])
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Update task.md progress if needed here if doing it via script
                
            else:
                st.error("Analysis Failed. Please check the URL.")
        except Exception as e:
            st.error(f"Backend Error: {str(e)}")

# ---------- Footer ----------

st.markdown("---")
st.markdown("<p style='text-align:center; color:#64748b;'>Made with ❤️ for Hackathon 2026</p>", unsafe_allow_html=True)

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
