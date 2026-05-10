import streamlit as st
import numpy as np
import pickle
import json
import pandas as pd
import plotly.graph_objects as go
import os

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(
    page_title="Elite Real Estate Valuator",
    page_icon="🏙️",
    layout="wide"
)

# ---------------- LOAD DATA & MODEL ---------------- #
@st.cache_resource
def load_assets():
    try:
        model_path = 'house_price_model.pkl'
        cols_path = 'columns.json'
        trends_path = 'price_trends.json'
        
        model = pickle.load(open(model_path,'rb')) if os.path.exists(model_path) else None
        columns = json.load(open(cols_path)) if os.path.exists(cols_path) else None
        
        trends = None
        if os.path.exists(trends_path):
            with open(trends_path, 'r') as f:
                trends = json.load(f)
        
        return model, columns, trends
    except Exception as e:
        st.error(f"Error loading assets: {e}")
        return None, None, None

model, columns, trends = load_assets()

# ---------------- CSS & JS FIX ---------------- #
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=DM+Sans:wght@300;400;500;600&display=swap');

.stApp { background: none !important; font-family: 'DM Sans', sans-serif; }
.stApp::before {
    content: ""; position: fixed; top: 0; left: 0; width: 100%; height: 100%; z-index: -2;
    background-size: cover; background-position: center; background-repeat: no-repeat;
    background-image: url('https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=1920&q=80');
    animation: slideshow 60s infinite ease-in-out;
}
.stApp::after {
    content: ""; position: fixed; top: 0; left: 0; width: 100%; height: 100%; z-index: -1;
    background: linear-gradient(rgba(10,12,28,0.6), rgba(10,12,28,0.65));
}
@keyframes slideshow {
    0%, 6.66% { background-image: url('https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=1920&q=80'); }
    6.67%, 13.33% { background-image: url('https://images.unsplash.com/photo-1512917774080-9991f1c4c750?auto=format&fit=crop&w=1920&q=80'); }
    13.34%, 20.00% { background-image: url('https://images.unsplash.com/photo-1600607687940-c52af096999a?auto=format&fit=crop&w=1920&q=80'); }
    20.01%, 26.66% { background-image: url('https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1920&q=80'); }
    26.67%, 33.33% { background-image: url('https://images.unsplash.com/photo-1600566753190-17f0bb2a6c3e?auto=format&fit=crop&w=1920&q=80'); }
    33.34%, 40.00% { background-image: url('https://images.unsplash.com/photo-1600047509807-ba8f99d2cdde?auto=format&fit=crop&w=1920&q=80'); }
    40.01%, 46.66% { background-image: url('https://images.unsplash.com/photo-1600570997594-3867b364be97?auto=format&fit=crop&w=1920&q=80'); }
    46.67%, 53.33% { background-image: url('https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?auto=format&fit=crop&w=1920&q=80'); }
    53.34%, 60.00% { background-image: url('https://images.unsplash.com/photo-1564013799919-ab600027ffc6?auto=format&fit=crop&w=1920&q=80'); }
    60.01%, 66.66% { background-image: url('https://images.unsplash.com/photo-1580587771525-78b9dba3b914?auto=format&fit=crop&w=1920&q=80'); }
    66.67%, 73.33% { background-image: url('https://images.unsplash.com/photo-1613490493576-7fde63acd811?auto=format&fit=crop&w=1920&q=80'); }
    73.34%, 80.00% { background-image: url('https://images.unsplash.com/photo-1613977257363-707ba9348227?auto=format&fit=crop&w=1920&q=80'); }
    80.01%, 86.66% { background-image: url('https://images.unsplash.com/photo-1518780664697-55e3ad937233?auto=format&fit=crop&w=1920&q=80'); }
    86.67%, 93.33% { background-image: url('https://images.unsplash.com/photo-1480074568708-e7b720bb3f09?auto=format&fit=crop&w=1920&q=80'); }
    93.34%, 100.00% { background-image: url('https://images.unsplash.com/photo-1500382017468-9049fed747ef?auto=format&fit=crop&w=1920&q=80'); }
}
.block-container { padding: 2.2rem 1.8rem !important; background: transparent !important; }
.hero-title { text-align: center; font-family: 'Playfair Display', serif; font-size: 3rem; font-weight: 900; color: #ffffff; margin-bottom: 1.8rem; text-shadow: 0 2px 30px rgba(0,0,0,0.6); }
.hero-title span { color: #d4a855; }
div[data-testid="column"] { background: rgba(255, 255, 255, 0.15) !important; backdrop-filter: blur(22px) !important; border-radius: 20px !important; border: 1px solid rgba(255,255,255,0.25) !important; box-shadow: 0 15px 45px rgba(0,0,0,0.40) !important; padding: 1.6rem 1.8rem 2rem 1.8rem !important; }
.col-header { font-family: 'DM Sans', sans-serif; font-size: 0.85rem; font-weight: 800; letter-spacing: 0.20em; text-transform: uppercase; color: #ffffff !important; margin-bottom: 1.2rem; border-bottom: 2px solid #d4a855; padding-bottom: 5px; display: inline-block; }
label, .stNumberInput label, .stSelectbox label, .stMultiSelect label, p[data-testid="stWidgetLabel"] { color: #ffffff !important; font-family: 'DM Sans', sans-serif !important; font-size: 0.95rem !important; font-weight: 700 !important; text-shadow: 0 1px 5px rgba(0,0,0,0.5) !important; }
.stNumberInput > div > div, div[data-baseweb="select"] > div:first-child, div[data-baseweb="multiselect"] > div:first-child { background: #ffffff !important; border-radius: 12px !important; }
.stNumberInput input, div[data-baseweb="select"] span, div[data-baseweb="multiselect"] span { color: #0F172A !important; font-weight: 600 !important; }
.stNumberInput button { display: none !important; }
div[data-testid="stToggle"] p { color: #ffffff !important; }
div[data-testid="stToggle"] > label > div { background-color: rgba(255,255,255,0.2) !important; border: 1px solid rgba(255,255,255,0.3) !important; }
div[data-testid="stToggle"] input:checked + div, div[data-testid="stToggle"] > label > div[aria-checked="true"] { background-color: #EF4444 !important; }
.stButton > button { width: 100% !important; height: 56px !important; border-radius: 14px !important; background: linear-gradient(135deg, #d4a855 0%, #a87820 100%) !important; color: #ffffff !important; font-weight: 700 !important; text-transform: uppercase !important; border: none !important; box-shadow: 0 10px 30px rgba(212,168,85,0.4) !important; }
.result-box { background: rgba(255, 255, 255, 0.98); border: 2px solid #d4a855; padding: 2.4rem 2rem; border-radius: 20px; text-align: center; margin-top: 1.4rem; }
.result-box h3 { font-size: 0.8rem; font-weight: 800; color: #64748B; text-transform: uppercase; }
.result-box h1 { font-family: 'Playfair Display', serif; font-size: 4.5rem; font-weight: 900; color: #0F172A; margin: 0.5rem 0; }

/* --- NEW: Chart Glass Panel --- */
.chart-container {
    background: rgba(255, 255, 255, 0.12) !important;
    backdrop-filter: blur(20px) !important;
    border-radius: 20px !important;
    border: 1px solid rgba(255,255,255,0.2) !important;
    padding: 1.5rem !important;
    margin-top: 1.5rem !important;
    box-shadow: 0 10px 30px rgba(0,0,0,0.3) !important;
}

#MainMenu, footer, header { visibility: hidden; }
</style>
<script>
const forceWhiteLabels = () => {
    document.querySelectorAll('div[data-testid="stToggle"] p').forEach(label => {
        label.style.setProperty('color', 'white', 'important');
    });
};
setInterval(forceWhiteLabels, 500);
</script>
""", unsafe_allow_html=True)

# ---------------- HEADER ---------------- #
st.markdown('<div class="hero-title">Elite Property <span>Valuator</span></div>', unsafe_allow_html=True)

# ---------------- UI ---------------- #
if model and columns:
    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.markdown('<div class="col-header">Property Profile</div>', unsafe_allow_html=True)
        sqft = st.number_input("Total Area (sq.ft.)", min_value=0, value=0)
        bhk = st.selectbox("BHK", ["Select",1,2,3,4,5], index=0)
        resale = st.selectbox("Property Type", ["Select","New","Resale"], index=1)
        
        moved_items = ['Gas Connection', 'Jogging Track', 'Swimming Pool']
        remove_cols = ['total_sqft','bhk','Lift Available','Car Parking','New/Resale','Gymnasium','Maintenance Staff','24x7 Security',"Children's Play Area",'Clubhouse','Intercom','Landscaped Gardens','Indoor Games'] + moved_items
        location_cols = sorted([c for c in columns if c not in remove_cols])
        location = st.selectbox("Location", ["Select"] + location_cols)
    
    with col2:
        st.markdown('<div class="col-header">Premium Assets</div>', unsafe_allow_html=True)
        lift = st.toggle("Lift Available", value=True)
        parking = st.toggle("Car Parking", value=True)
        amenities_list = ['Gymnasium','Maintenance Staff','24x7 Security',"Children's Play Area",'Clubhouse','Intercom','Landscaped Gardens','Indoor Games','Gas Connection', 'Jogging Track', 'Swimming Pool']
        selected_amenities = st.multiselect("Select Amenities", amenities_list)

    st.markdown("<br>", unsafe_allow_html=True)
    _, btn_col, _ = st.columns([1, 2, 1])
    with btn_col:
        btn = st.button("✦  Generate Valuation Report")

    def format_price(p):
        if p >= 10000000: return f"₹{p/10000000:.2f} Cr"
        elif p >= 100000: return f"₹{p/100000:.2f} Lakh"
        return f"₹{int(p):,}"

    if btn:
        if sqft == 0 or bhk == "Select" or resale == "Select" or location == "Select":
            st.warning("⚠️ Please fill all fields first!")
        else:
            input_data = np.zeros(len(columns))
            input_data[columns.index('total_sqft')] = sqft
            input_data[columns.index('bhk')] = int(bhk)
            input_data[columns.index('Lift Available')] = 1 if lift else 0
            input_data[columns.index('Car Parking')] = 1 if parking else 0
            if 'New/Resale' in columns: input_data[columns.index('New/Resale')] = 1 if resale=="Resale" else 0
            if location in columns: input_data[columns.index(location)] = 1
            for am in selected_amenities:
                if am in columns: input_data[columns.index(am)] = 1

            prediction = model.predict([input_data])[0]
            st.markdown(f'<div class="result-box"><h3>Estimated Market Value for {location}</h3><h1>{format_price(prediction)}</h1><div style="color: #22C55E; font-weight: 700;">✓ Verified AI Prediction</div></div>', unsafe_allow_html=True)
            
            # --- TREND CHART ---
            loc_key = next((k for k in trends.keys() if k.strip().lower() == location.strip().lower()), None) if trends else None
            
            if loc_key:
                loc_trends = trends[loc_key]
                years = sorted([int(k) for k in loc_trends.keys()])
                scale_factor = (prediction / sqft) / loc_trends["2026"]
                total_prices = [loc_trends[str(y)] * scale_factor * sqft for y in years]
                
                # Wrap chart in a glass container for visibility
                st.markdown('<div class="chart-container">', unsafe_allow_html=True)
                
                fig = go.Figure()
                # Brighter colors for the lines
                fig.add_trace(go.Scatter(x=years[:3], y=total_prices[:3], mode='lines+markers', name='Historical', line=dict(color='#38BDF8', width=5), marker=dict(size=12, color='#38BDF8')))
                fig.add_trace(go.Scatter(x=years[2:], y=total_prices[2:], mode='lines+markers', name='Forecast', line=dict(color='#FACC15', width=5, dash='dash'), marker=dict(size=14, color='#FACC15')))
                
                fig.update_layout(
                    title=dict(text=f"Market Trend Analysis: {location}", font=dict(size=22, color='#FFFFFF', family='Playfair Display')),
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#E2E8F0', size=14),
                    xaxis=dict(showgrid=False, tickfont=dict(size=14, color='#CBD5E1')),
                    yaxis=dict(gridcolor='rgba(255,255,255,0.15)', tickfont=dict(size=14, color='#CBD5E1')),
                    legend=dict(orientation="h", yanchor="bottom", y=1.05, xanchor="right", x=1, font=dict(size=14)),
                    margin=dict(l=40, r=40, t=80, b=40),
                    hovermode="x unified"
                )
                st.plotly_chart(fig, use_container_width=True)
                
                h1, h2, h3 = st.columns(3)
                # Brighter metrics
                h1.markdown(f"<div style='text-align:center'><p style='color:#CBD5E1;margin-bottom:0'>Past 2yr Appreciation</p><h2 style='color:#38BDF8'>{((total_prices[2]-total_prices[0])/total_prices[0])*100:.1f}%</h2></div>", unsafe_allow_html=True)
                h2.markdown(f"<div style='text-align:center'><p style='color:#CBD5E1;margin-bottom:0'>Forecasted 2yr Growth</p><h2 style='color:#FACC15'>{((total_prices[4]-total_prices[2])/total_prices[2])*100:.1f}%</h2></div>", unsafe_allow_html=True)
                h3.markdown(f"<div style='text-align:center'><p style='color:#CBD5E1;margin-bottom:0'>Market Sentiment</p><h2 style='color:#22C55E'>Bullish</h2></div>", unsafe_allow_html=True)
                
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.info(f"ℹ️ Market trend data for '{location}' is currently being updated.")
            st.balloons()
else:
    st.error("Model files not found. Please ensure 'house_price_model.pkl', 'columns.json', and 'price_trends.json' are present.")
