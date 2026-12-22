import streamlit as st
import streamlit.components.v1 as components
import os

# -----------------------------------------------------------------------------
# Sayfa Konfigürasyonu
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title=" HEDEF AVM LİMİT ÖĞREN",
    page_icon="🏆",
    layout="wide"
)

# -----------------------------------------------------------------------------
# Tam Ekran ve Header/Footer Gizleme CSS
# -----------------------------------------------------------------------------
st.markdown("""
    <style>
        /* Streamlit Header, Footer ve Menüyü gizle */
        header {visibility: hidden;}
        footer {visibility: hidden;}
        #MainMenu {visibility: hidden;}
        .stDeployButton {display:none;}

        /* Ana sayfanın (Streamlit container'ı) kaydırma çubuğunu gizle */
        /* Böylece çift scroll bar oluşmaz */
        body {
            overflow: hidden; 
            margin: 0;
            padding: 0;
        }
        
        /* Streamlit'in iç konteyner boşluklarını sıfırla */
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
        }

        /* iframe'i ekranın tamamına sabitle */
        iframe {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            height: 100dvh;
            border: none;
            z-index: 999999;
            display: block; /* Boşlukları önlemek için */
        }
    </style>
    """, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Formu Gösterme
# -----------------------------------------------------------------------------
# Form, görselleriyle birlikte "form" klasöründen gerçek bir sayfa olarak sunulur.
form_klasoru = os.path.join(os.path.dirname(os.path.abspath(__file__)), "form")

if os.path.exists(os.path.join(form_klasoru, "index.html")):
    limit_formu = components.declare_component("limit_formu", path=form_klasoru)
    limit_formu()
else:
    st.error("form/index.html bulunamadı! Lütfen form klasörünün app.py ile aynı yerde olduğundan emin olun.")
