import streamlit as st
import requests
from sklearn.datasets import load_breast_cancer

# 1. Page Configuration
st.set_page_config(
    page_title="Breast Cancer Diagnostic",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Advanced Multi-Color Styling & Live CSS Animations
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700;800;900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }

    /* Live Animated Dynamic Multi-Color Gradient Mesh Background */
    .stApp {
        background: linear-gradient(-45deg, #ee7752, #e73c7e, #23a6d5, #23d5ab);
        background-size: 400% 400%;
        animation: gradientShift 15s ease infinite;
        color: #1e293b;
    }

    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* Floating Glassmorphism Hero Card */
    .hero-container {
        background: rgba(255, 255, 255, 0.88);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 2px solid rgba(255, 255, 255, 0.7);
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.15);
        border-radius: 24px;
        padding: 2.2rem;
        margin-bottom: 2rem;
        text-align: center;
        animation: floatCard 6s ease-in-out infinite;
    }

    @keyframes floatCard {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-7px); }
    }

    .main-title {
        font-size: 3rem;
        font-weight: 900;
        background: linear-gradient(90deg, #ff007f, #7928ca, #0070f3, #00dfd8);
        background-size: 300% 300%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: titleGlow 8s ease infinite;
        letter-spacing: -1px;
        margin-bottom: 0.3rem;
    }

    @keyframes titleGlow {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .subtitle {
        font-size: 1.15rem;
        font-weight: 600;
        color: #334155;
    }

    /* Live Animated Status Badge */
    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: #ecfdf5;
        color: #065f46;
        padding: 6px 16px;
        border-radius: 50px;
        font-size: 0.85rem;
        font-weight: 700;
        border: 1.5px solid #a7f3d0;
        margin-top: 10px;
    }

    .pulsing-dot {
        width: 10px;
        height: 10px;
        background: #10b981;
        border-radius: 50%;
        box-shadow: 0 0 0 rgba(16, 185, 129, 0.7);
        animation: pulseEffect 1.8s infinite;
    }

    @keyframes pulseEffect {
        0% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.8); }
        70% { box-shadow: 0 0 0 10px rgba(16, 185, 129, 0); }
        100% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }
    }

    /* Glass Container for Inputs & Forms */
    [data-testid="stForm"] {
        background: rgba(255, 255, 255, 0.92) !important;
        backdrop-filter: blur(20px);
        border: 2px solid rgba(255, 255, 255, 0.8);
        border-radius: 24px !important;
        padding: 2.2rem !important;
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.12) !important;
    }

    /* High-Contrast Bold Feature Labels */
    label p {
        font-size: 1rem !important;
        font-weight: 800 !important;
        color: #0f172a !important;
        letter-spacing: -0.2px;
    }

    /* Custom Number Input Fields with Vibrant Accents */
    [data-testid="stNumberInput"] input {
        border-radius: 14px !important;
        border: 2px solid #e2e8f0 !important;
        font-weight: 700 !important;
        color: #0f172a !important;
        padding: 0.65rem 1rem !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        background: #f8fafc !important;
    }

    [data-testid="stNumberInput"] input:focus {
        border-color: #7928ca !important;
        box-shadow: 0 0 0 4px rgba(121, 40, 202, 0.18) !important;
        background: #ffffff !important;
        transform: translateY(-2px);
    }

    /* Vibrant Multi-Color Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background: rgba(255, 255, 255, 0.5);
        padding: 8px;
        border-radius: 16px;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 12px;
        font-weight: 700;
        font-size: 0.95rem;
        padding: 8px 20px;
        color: #475569;
        background: rgba(255, 255, 255, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.9);
        transition: all 0.3s ease;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #7928ca 0%, #ff0080 100%) !important;
        color: white !important;
        box-shadow: 0 6px 15px rgba(255, 0, 128, 0.35) !important;
    }

    /* Glowing, Bold, Multi-Color Submit Button */
    div.stButton > button {
        background: linear-gradient(90deg, #ff007f, #7928ca, #0070f3, #00dfd8) !important;
        background-size: 300% 300% !important;
        color: #ffffff !important;
        font-size: 1.25rem !important;
        font-weight: 900 !important;
        letter-spacing: 0.5px !important;
        padding: 1rem 2.5rem !important;
        border-radius: 18px !important;
        border: none !important;
        width: 100% !important;
        cursor: pointer !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 10px 25px rgba(121, 40, 202, 0.4) !important;
        animation: buttonGradient 5s ease infinite !important;
        text-transform: uppercase !important;
    }

    @keyframes buttonGradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    div.stButton > button:hover {
        transform: translateY(-3px) scale(1.01) !important;
        box-shadow: 0 15px 35px rgba(255, 0, 128, 0.55) !important;
    }

    div.stButton > button:active {
        transform: translateY(1px) scale(0.99) !important;
    }

    /* Result Cards */
    .result-card-benign {
        background: linear-gradient(135deg, #059669 0%, #10b981 100%);
        color: white;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 15px 30px rgba(16, 185, 129, 0.35);
        animation: popIn 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        text-align: center;
    }

    .result-card-malignant {
        background: linear-gradient(135deg, #dc2626 0%, #ef4444 100%);
        color: white;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 15px 30px rgba(239, 68, 68, 0.35);
        animation: popIn 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        text-align: center;
    }

    @keyframes popIn {
        0% { opacity: 0; transform: scale(0.9); }
        100% { opacity: 1; transform: scale(1); }
    }

    /* Sidebar Glassmorphism */
    [data-testid="stSidebar"] {
        background: rgba(255, 255, 255, 0.85) !important;
        backdrop-filter: blur(15px);
        border-right: 2px solid rgba(255, 255, 255, 0.6);
    }
</style>
""", unsafe_allow_html=True)

# 3. Load Feature Names
data = load_breast_cancer()
feature_names = data.feature_names

# 4. Header Section with Floating Card & Animated Text
st.markdown("""
<div class="hero-container">
    <div class="main-title">🧬 Breast Cancer Diagnostic</div>
    <div class="subtitle">AI-Powered Deep Neural Classifier for Instant Tissue Analysis</div>
    <div class="status-badge">
        <span class="pulsing-dot"></span>
        <span>ANN Model Engine Active & Synced</span>
    </div>
</div>
""", unsafe_allow_html=True)

# 5. Sidebar Controls & Extra Tools
with st.sidebar:
    st.markdown("### ⚙️ Diagnostic Console")
    st.write("Control connection parameters and quick presets.")
    
    api_url = st.text_input("Backend API Endpoint", value="http://127.0.0.1:8000/predict")
    
    st.markdown("---")
    st.markdown("### 🎨 Quick Presets")
    
    # Preset quick-load buttons
    col_preset1, col_preset2 = st.columns(2)
    with col_preset1:
        load_mean = st.button("📊 Mean Specimen")
    with col_preset2:
        load_extreme = st.button("⚠️ Extreme Specimen")
        
    st.markdown("---")
    st.info("💡 **Instructions:** Click on the categorized measurement tabs, review or tune the patient measurements, and launch the prediction engine.")

# 6. Categorize the 30 Features into Organized Tabs
mean_features = [f for f in feature_names if f.startswith("mean")]
se_features = [f for f in feature_names if "error" in f]
worst_features = [f for f in feature_names if f.startswith("worst")]

# 7. Main Input Form
with st.form("breast_cancer_diagnostic_form"):
    st.markdown("### 📋 Enter Patient Diagnostic Features")
    st.caption("Organized into clinical parameter categories for swift review:")
    
    tab1, tab2, tab3 = st.tabs([
        "🔬 Mean Characteristics (10)",
        "📊 Standard Errors (10)",
        "⚠️ Extreme / Worst Cases (10)"
    ])
    
    feature_values_dict = {}

    def render_feature_inputs(features_subset):
        cols = st.columns(2)
        for idx, feat in enumerate(features_subset):
            feat_idx = list(feature_names).index(feat)
            if load_extreme:
                default_val = float(data.data[:, feat_idx].max())
            else:
                default_val = float(data.data[:, feat_idx].mean())
                
            clean_label = feat.replace("_", " ").title()
            with cols[idx % 2]:
                val = st.number_input(
                    f"**{clean_label}**",
                    value=default_val,
                    format="%.4f",
                    key=f"input_{feat}"
                )
                feature_values_dict[feat] = val

    with tab1:
        render_feature_inputs(mean_features)
    with tab2:
        render_feature_inputs(se_features)
    with tab3:
        render_feature_inputs(worst_features)
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Bold, High-Color Submit Button
    submitted = st.form_submit_button("⚡ Run Full Diagnostic Prediction 🚀")

# 8. Handling Prediction Results with Vibrant Visuals
if submitted:
    # Ensure ordered list matching original dataset order
    input_features = [feature_values_dict[f] for f in feature_names]
    payload = {"features": input_features}
    
    with st.spinner("Processing tissue parameters through the Artificial Neural Network..."):
        try:
            response = requests.post(api_url, json=payload, timeout=5)
            if response.status_code == 200:
                result = response.json()
                prediction = result["prediction"]
                probability = result["probability"]
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Check malignant vs benign
                if prediction.lower() == "benign":
                    confidence = probability * 100
                    st.markdown(f"""
                    <div class="result-card-benign">
                        <h1 style="margin: 0; font-size: 2.4rem; font-weight: 800;">✅ DIAGNOSIS: BENIGN</h1>
                        <p style="font-size: 1.25rem; font-weight: 600; margin: 10px 0;">Model Confidence: <strong>{confidence:.2f}%</strong> (Probability: {probability:.4f})</p>
                        <hr style="border-color: rgba(255,255,255,0.3); margin: 15px 0;">
                        <span style="font-size: 1rem; opacity: 0.95;">The neural network detected cellular structure consistent with non-cancerous/benign tissue.</span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    confidence = (1.0 - probability) * 100
                    st.markdown(f"""
                    <div class="result-card-malignant">
                        <h1 style="margin: 0; font-size: 2.4rem; font-weight: 800;">⚠️ DIAGNOSIS: MALIGNANT</h1>
                        <p style="font-size: 1.25rem; font-weight: 600; margin: 10px 0;">Risk Indicator Confidence: <strong>{confidence:.2f}%</strong> (Probability: {probability:.4f})</p>
                        <hr style="border-color: rgba(255,255,255,0.3); margin: 15px 0;">
                        <span style="font-size: 1rem; opacity: 0.95;">The neural network detected features consistent with malignant tissue. Immediate oncological assessment recommended.</span>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.error(f"Server returned an error status code: {response.status_code}")
        except Exception as e:
            st.error(f"Could not connect to FastAPI server at `{api_url}`. Make sure `uvicorn app:app --reload` is running.\n\nError details: `{e}`")