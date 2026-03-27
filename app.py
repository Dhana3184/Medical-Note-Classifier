import streamlit as st
from predict import predict_medical_text
import time

# Page configuration
st.set_page_config(
    page_title="Plexus AI - Clinical Analysis",
    page_icon="🧬",
    layout="centered"
)

# Simplified, Box-less CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #f0f4ff 0%, #dce5ff 100%) !important;
    }
    
    .main-title {
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3.5em;
        font-weight: 700;
        text-align: center;
        margin-bottom: 0.1em;
        padding-top: 50px;
    }
    
    .main-subtitle {
        color: #4a5568;
        font-size: 1.2em;
        text-align: center;
        margin-bottom: 50px;
    }
    
    /* New flat results style (no boxes) */
    .result-section {
        margin-top: 40px;
        padding-top: 30px;
        border-top: 1px solid rgba(0,0,0,0.1);
    }
    
    .result-item {
        margin-bottom: 30px;
    }
    
    .result-label {
        font-size: 0.9em;
        color: #718096;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        font-weight: 600;
        margin-bottom: 8px;
    }
    
    .result-value {
        font-size: 2em;
        font-weight: 700;
        color: #1e3c72;
    }
    
    .marker-chip {
        display: inline-block;
        color: #553c9a;
        font-weight: 600;
        margin-right: 15px;
        font-size: 1.25em;
    }
    
    .confidence-text {
        font-size: 2em;
        font-weight: 700;
        color: #2f855a;
    }

    /* Customized Inputs */
    .stTextArea textarea {
        background: rgba(255, 255, 255, 0.6) !important;
        border: none !important;
        border-bottom: 2px solid #3182ce !important;
        border-radius: 0px !important;
        font-size: 1.2em !important;
        padding: 20px !important;
        box-shadow: none !important;
    }
    
    .stButton>button {
        background: #1e3c72 !important;
        color: white !important;
        border-radius: 50px !important;
        padding: 12px 40px !important;
        font-weight: 600 !important;
        border: none !important;
        transition: all 0.3s ease !important;
        display: block !important;
        margin: 0 auto !important;
    }
    
    .stButton>button:hover {
        background: #2a5298 !important;
        transform: scale(1.05);
    }
    </style>
""", unsafe_allow_html=True)

# Layout
st.markdown('<h1 class="main-title">🩺 Medical Note Classifier</h1>', unsafe_allow_html=True)
st.markdown('<p class="main-subtitle">AI-Powered Clinical Text Categorization</p>', unsafe_allow_html=True)

# Input
medical_text = st.text_area(
    "Label",
    placeholder="Enter detailed patient observations...",
    height=200,
    label_visibility="collapsed"
)

st.markdown("<br>", unsafe_allow_html=True)

if st.button("EXECUTE ANALYSIS"):
    if medical_text.strip():
        with st.spinner("Analyzing data sequence..."):
            time.sleep(0.6)
            result = predict_medical_text(medical_text)
            st.session_state['plexus_output'] = result
    else:
        st.warning("Input required for analysis.")

# Unified Results View (No Boxes)
if 'plexus_output' in st.session_state:
    res = st.session_state['plexus_output']
    
    if "error" in res:
        st.error(res["error"])
    else:
        st.markdown('<div class="result-section">', unsafe_allow_html=True)
        
        # Condition
        st.markdown(f'''
            <div class="result-item">
                <div class="result-label">Predicted Condition</div>
                <div class="result-value">{res["condition"]}</div>
            </div>
        ''', unsafe_allow_html=True)
        
        # Confidence
        st.markdown(f'''
            <div class="result-item">
                <div class="result-label">Confidence Probability</div>
                <div class="confidence-text">{res["confidence"]*100:.1f}%</div>
            </div>
        ''', unsafe_allow_html=True)
        
        # Markers
        markers_html = ", ".join([f'<span class="marker-chip">{s}</span>' for s in res["symptoms"]])
        st.markdown(f'''
            <div class="result-item">
                <div class="result-label">Detected Symptoms</div>
                <div class="result-value">{markers_html}</div>
            </div>
        ''', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        st.success("Analysis Complete.")
