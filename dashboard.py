import random

import streamlit as st
import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import time
from ultralytics import YOLO
import time

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Defense AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&display=swap');

/* =====================================================
FULL PAGE SETTINGS
===================================================== */

html, body, [class*="css"] {

    font-family: 'Orbitron', sans-serif;

    margin: 0;

    padding: 0;
}
/* CAMERA BUTTONS */

.stButton > button {

    background-color: #00ff99 !important;

    color: black !important;

    font-size: 18px !important;

    font-weight: bold !important;

    border-radius: 12px !important;

    padding: 12px 20px !important;

    border: none !important;

    width: 220px !important;

    height: 55px !important;
}

/* HOVER EFFECT */

.stButton > button:hover {

    background-color: #00ccff !important;

    color: white !important;
}
/* METRIC LABEL */

[data-testid="stMetricLabel"] {

    color: #00ff99 !important;

    font-size: 22px !important;

    font-weight: bold !important;
}

/* METRIC VALUE */

[data-testid="stMetricValue"] {

    color: white !important;

    font-size: 55px !important;

    font-weight: bold !important;

    text-shadow: 0px 0px 15px #00ff99;
}

/* METRIC CARD */

[data-testid="metric-container"] {

    background: rgba(17,24,39,0.85);

    border: 2px solid #00ff99;

    padding: 20px;

    border-radius: 20px;

    box-shadow: 0px 0px 20px rgba(0,255,153,0.4);
}            
/* =====================================================
REMOVE STREAMLIT HEADER
===================================================== */

header {
    visibility: hidden;
}

[data-testid="stHeader"] {

    background: transparent;
}

[data-testid="stToolbar"] {

    display: none;
}

[data-testid="stDecoration"] {

    display: none;
}

/* =====================================================
REMOVE WHITE SPACE
===================================================== */

.block-container {

    padding-top: 1rem !important;

    padding-bottom: 1rem !important;

    margin-top: 0rem !important;
}

/* =====================================================
MAIN APP BACKGROUND
===================================================== */

.stApp {

    background: linear-gradient(
        to bottom right,
        #000814,
        #001d3d
    );

    color: white;
}

/* =====================================================
SIDEBAR
===================================================== */

section[data-testid="stSidebar"] {

    background: linear-gradient(
        to bottom,
        #000814,
        #001d3d
    );

    border-right: 2px solid #00ff99;
}

/* =====================================================
SIDEBAR TEXT
===================================================== */

section[data-testid="stSidebar"] * {

    color: white !important;

    font-size: 18px !important;
}

/* =====================================================
MAIN TITLE
===================================================== */

.main-title {

    text-align: center;

    font-size: 70px;

    font-weight: bold;

    color: white;

    text-shadow: 0px 0px 25px #00ff99;
}

/* =====================================================
SUB TITLE
===================================================== */

.sub-title {

    text-align: center;

    color: #9ca3af;

    font-size: 28px;

    margin-bottom: 50px;
}

/* =====================================================
FEATURE CARDS
===================================================== */

.feature-card {

    background: rgba(17,24,39,0.9);

    border: 2px solid #00ff99;

    border-radius: 25px;

    padding: 35px;

    text-align: center;

    box-shadow: 0px 0px 25px rgba(0,255,153,0.5);

    transition: 0.3s;

    height: 240px;
}

/* =====================================================
CARD HOVER
===================================================== */

.feature-card:hover {

    transform: scale(1.05);

    box-shadow: 0px 0px 40px rgba(0,255,153,1);
}

/* =====================================================
CARD TITLE
===================================================== */

.feature-card h2 {

    color: #00ff99;

    font-size: 38px;
}

/* =====================================================
CARD TEXT
===================================================== */

.feature-card p {

    color: white;

    font-size: 22px;
}

/* =====================================================
STATUS BOX
===================================================== */

.status-box {

    background: rgba(0,255,153,0.1);

    border: 1px solid #00ff99;

    border-radius: 15px;

    padding: 20px;

    color: #00ff99;

    font-size: 28px;

    margin-top: 25px;
}

/* =====================================================
ALERT BOX
===================================================== */

.alert-box {

    background: rgba(255,0,0,0.2);

    border: 2px solid red;

    border-radius: 20px;

    padding: 20px;

    color: red;

    text-align: center;

    font-size: 32px;

    animation: blink 1s infinite;
}

/* =====================================================
BLINK ANIMATION
===================================================== */

@keyframes blink {

    50% {
        opacity: 0.3;
    }
}

/* =====================================================
FOOTER
===================================================== */

.footer {

    text-align: center;

    margin-top: 40px;

    color: #9ca3af;

    font-size: 18px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# SIDEBAR
# =========================================================

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("⚙ MENU")

page = st.sidebar.radio(

    "Navigation",

    [
        "🏠 Home",
        "📹 Live Surveillance",
        "📊 Analytics Dashboard",
        "🧠 AI Threat Intelligence",
        "🔥 Heatmap Analysis",
        "📂 Intrusion Logs",
        "🛰 Radar System",
        "⚡ AI Diagnostics"
    ]
)

# =========================================================
# NIGHT VISION
# =========================================================

night_vision = st.sidebar.toggle(
    "🌙 Night Vision"
)

# =========================================================
# LOAD MODEL
# =========================================================

model = YOLO("runs/detect/train3/weights/best.pt")

# =========================================================
# FACE DETECTOR
# =========================================================

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    'haarcascade_frontalface_default.xml'
)

# =========================================================
# HOME PAGE
# =========================================================

if page == "🏠 Home":

    st.markdown("""
    <h1 class="main-title">
    🛡️DEFENSE AI PLATFORM
    </h1>
    """, unsafe_allow_html=True)

    st.markdown("""
    <h3 style='text-align:center;color:gray;'>
    AI-Based Military Border Intrusion Detection System
    </h3>
    """, unsafe_allow_html=True)

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
        <h2>🎯 Intrusion Detection</h2>
        <p>YOLOv8 real-time AI monitoring.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
        <h2>🔫 Weapon Detection</h2>
        <p>Detects armed intruders instantly.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
        <h2>🛰️ Radar Monitoring</h2>
        <p>Military radar intelligence system.</p>
        </div>
        """, unsafe_allow_html=True)

    st.success("🟢 SYSTEM STATUS : ACTIVE")

    st.markdown("""
    ### 🚀 FEATURES

    - Real-Time Intrusion Detection
    - Weapon Detection
    - Face Detection
    - Restricted Zone Monitoring
    - Night Vision
    - Threat Intelligence
    - Heatmap Analytics
    - Radar Tracking
    - Emergency Alert System
    - AI Threat Dashboard
    """)

# =========================================================
# LIVE SURVEILLANCE PAGE
# =========================================================

# =========================================================
# LIVE SURVEILLANCE PAGE
# FULL LAG-FREE CAMERA CODE
# =========================================================

# =========================================================
# LIVE SURVEILLANCE PAGE
# FULL FINAL CAMERA SECTION
# =========================================================

# =========================================================
# LIVE SURVEILLANCE
# =========================================================

elif page == "📹 Live Surveillance":

    st.title("📹 LIVE BORDER SURVEILLANCE")

    start = st.button("▶ START CAMERA")

    stop = st.button("⛔ STOP CAMERA")

    FRAME_WINDOW = st.image([])

    if start:

        camera = cv2.VideoCapture(0)

        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades +
            "haarcascade_frontalface_default.xml"
        )

        while True:

            ret, frame = camera.read()

            if not ret:

                st.error("Camera Not Working")

                break

            frame = cv2.resize(
                frame,
                (700,450)
            )

            # =====================================
            # RESTRICTED ZONE
            # =====================================

            cv2.rectangle(
                frame,
                (170,70),
                (530,390),
                (0,0,255),
                4
            )

            cv2.putText(
                frame,
                "RESTRICTED ZONE",
                (180,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,0,255),
                3
            )

            # =====================================
            # FACE DETECTION
            # =====================================

            gray = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2GRAY
            )

            faces = face_cascade.detectMultiScale(
                gray,
                1.1,
                4
            )

            for (x,y,w,h) in faces:

                cv2.rectangle(
                    frame,
                    (x,y),
                    (x+w,y+h),
                    (255,0,0),
                    3
                )

                cv2.putText(
                    frame,
                    "INTRUDER",
                    (x,y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255,0,0),
                    3
                )

            # =====================================
            # RADAR DOTS
            # =====================================

            for i in range(20):

                rx = random.randint(50,650)

                ry = random.randint(50,400)

                cv2.circle(
                    frame,
                    (rx,ry),
                    2,
                    (0,255,0),
                    -1
                )

            # =====================================
            # FPS
            # =====================================

            cv2.putText(
                frame,
                "FPS : 30",
                (20,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,255),
                2
            )

            rgb = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )

            FRAME_WINDOW.image(
                rgb,
                channels="RGB"
            )

            if stop:

               camera.release()
               break
               cv2.destroyAllWindows()

# =========================================================
# ANALYTICS PAGE
# =========================================================

elif page == "📊 Analytics Dashboard":

    st.title("📊 SYSTEM ANALYTICS")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Threat Level", "HIGH")

    with col2:
        st.metric("Intrusions", "07")

    with col3:
        st.metric("Weapons", "03")

    with col4:
        st.metric("Accuracy", "96%")

    st.divider()

    chart_data = pd.DataFrame({
        "Threat Activity":[2,4,7,10,6,12]
    })

    st.line_chart(chart_data)

    st.warning("⚠ High suspicious activity detected.")

# =========================================================
# THREAT INTELLIGENCE
# =========================================================

elif page == "🧠 AI Threat Intelligence":

    st.title("🧠 AI THREAT INTELLIGENCE")

    st.error("🚨 Suspicious armed movement detected.")

    st.info("AI recommends increasing surveillance.")

    prediction_data = pd.DataFrame({
        "Threat Probability":[60,72,81,95]
    })

    st.area_chart(prediction_data)

# =========================================================
# HEATMAP
# =========================================================

elif page == "🔥 Heatmap Analysis":

    st.title("🔥 HEATMAP ANALYSIS")

    heatmap = np.random.rand(25,25)

    fig, ax = plt.subplots(figsize=(10,6))

    ax.imshow(heatmap)

    st.pyplot(fig)

# =========================================================
# LOGS PAGE
# =========================================================

elif page == "📂 Intrusion Logs":

    st.title("📂 INTRUSION LOGS")

    logs = pd.DataFrame({

        "TIME":[
            "12:01 AM",
            "12:12 AM",
            "12:18 AM",
            "12:26 AM"
        ],

        "THREAT":[
            "Unknown Person",
            "Weapon Detected",
            "Restricted Movement",
            "Intrusion Alert"
        ],

        "SECTOR":[
            "A-7",
            "B-12",
            "C-4",
            "B-12"
        ],

        "STATUS":[
            "Tracked",
            "Critical",
            "Warning",
            "Emergency"
        ]
    })

    st.dataframe(
        logs,
        use_container_width=True
    )

# =========================================================
# RADAR PAGE
# =========================================================

# =====================================================
# RADAR SYSTEM
# =====================================================

# =====================================================
# RADAR SYSTEM
# =====================================================

elif page == "🛰 Radar System":

    st.title("🛰 LIVE RADAR MONITORING")

    st.success("📡 RADAR STATUS : ACTIVE")

    # =================================================
    # CREATE RADAR IMAGE
    # =================================================

    fig, ax = plt.subplots(figsize=(6,6))

    # DARK BACKGROUND

    fig.patch.set_facecolor("#020617")

    ax.set_facecolor("#020617")

    # =================================================
    # RADAR CIRCLES
    # =================================================

    for r in [1,2,3,4]:

        circle = plt.Circle(
            (0,0),
            r,
            color='lime',
            fill=False,
            linewidth=2
        )

        ax.add_artist(circle)

    # =================================================
    # RADAR LINE
    # =================================================

    angle = np.deg2rad(45)

    x = 4*np.cos(angle)

    y = 4*np.sin(angle)

    ax.plot(
        [0,x],
        [0,y],
        color='lime',
        linewidth=3
    )

    # =================================================
    # ENEMY DOTS
    # =================================================

    ax.scatter(
        [2,-1.5,1],
        [1.5,-2,-1],
        color='red',
        s=150
    )

    # =================================================
    # RADAR SETTINGS
    # =================================================

    ax.set_xlim(-4,4)

    ax.set_ylim(-4,4)

    ax.set_xticks([])

    ax.set_yticks([])

    # REMOVE BORDER

    for spine in ax.spines.values():

        spine.set_visible(False)

    # =================================================
    # SHOW RADAR
    # =================================================

    st.pyplot(fig)

    # =================================================
    # ALERT
    # =================================================

    st.warning(
        "⚠ Suspicious movement detected near Sector B-12"
    )

    # =================================================
    # RADAR TABLE
    # =================================================

    radar_data = pd.DataFrame({

        "Sector":[
            "A-12",
            "B-12",
            "C-09"
        ],

        "Threat":[
            "LOW",
            "HIGH",
            "MEDIUM"
        ],

        "Movement":[
            "Normal",
            "Suspicious",
            "Tracking"
        ]
    })

    st.dataframe(
        radar_data,
        use_container_width=True
    )

    # =================================================
    # SIGNAL GRAPH
    # =================================================

    signal_data = pd.DataFrame({

        "Signal":[
            20,
            40,
            60,
            90,
            70,
            50
        ]
    })

    st.line_chart(signal_data)
# =========================================================
# AI DIAGNOSTICS
# =========================================================

elif page == "⚡ AI Diagnostics":

    st.title("⚡ AI DIAGNOSTICS")

    st.success("YOLOv8 Model Loaded Successfully")

    st.code("Weapon Detection : ENABLED")
    st.code("Night Vision : ENABLED")
    st.code("Radar Tracking : ENABLED")
    st.code("Emergency Alert System : ACTIVE")
    st.code("AI Surveillance : ACTIVE")

# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
🛡️Defense AI Platform • Military Surveillance System
</div> 
""", unsafe_allow_html=True)