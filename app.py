import streamlit as st
from PIL import Image
import numpy as np
import io
from detection import detect_particles

st.set_page_config(layout="wide", page_title="AI To Detect Microplastic In Water")

# ---------------------- DARK NEON THEME CSS ----------------------
css = """
<style>
/* ---- Shrink all input boxes ---- */
.small-input .stTextInput>div>div>input {
    width: 300px !important;   /* Controls input size */
}

.small-input {
    width: 350px;              /* Controls container size */
    margin: auto;
}

[data-testid="stAppViewContainer"]{
    
    background-image: url("https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=1920&q=80");
    background-size: cover !important;
    background-position: center !important;
    background-repeat: no-repeat !important;
    animation: moveBg 20s ease-in-out infinite alternate;
    color: #ffffff;
}

/* Background Animation */
@keyframes moveBg {
    0% {
        background-position: center 0%;
    }
    100% {
        background-position: center 20%;
    }
}

}
;
}

.neon-card{
    background: rgba(10, 12, 30, 0.8);
    border-radius: 16px;
    padding: 30px;
    border: 1px solid rgba(0, 255, 255, 0.4);
    box-shadow: 0 0 25px rgba(0,255,255,0.35), inset 0 0 20px rgba(0,255,255,0.15);
    margin-top: 25px;
}

h1, h2, h3, h4, h5, p, span, label {
    color: #000000 !important;  /* TEXT IS NOW BLACK */
    text-shadow: 0px 0px 10px rgba(0,255,255,0.6) !important;  /* NEON GLOW KEPT */
}

}

input, textarea, select {
    background: rgba(255,255,255,0.1) !important;
    border-radius: 12px !important;
    padding: 10px !important;
    border: 1px solid rgba(0,255,255,0.3) !important;
    color: #000000 !important;   /* <-- BLACK TEXT */
}

input::placeholder {
    color: #000000 !important;   /* <-- BLACK PLACEHOLDER */
}


.stButton>button{
    background: rgba(0,255,255,0.2) !important;
    border: 1px solid rgba(0,255,255,0.8) !important;
    color: cyan !important;
    padding: 12px 25px;
    border-radius: 10px;
    font-size: 16px;
    font-weight: 600;
    box-shadow: 0 0 20px rgba(0,255,255,0.4);
    cursor: pointer;
}
.stButton>button:hover{
    background: rgba(0,255,255,0.4) !important;
}

.navbar{
    background: rgba(0,0,0,0.4);
    padding: 15px 28px;
    border-radius: 16px;
    display: flex;
    justify-content: space-between;
    border: 1px solid cyan;
    box-shadow: 0 0 20px cyan;
    margin-bottom: 20px;
}

.nav-btn{
    color: cyan;
    font-size: 18px;
    padding: 8px 16px;
    border-radius: 10px;
}

.nav-btn:hover{
    background: rgba(0,255,255,0.25);
    color: white;
}
/* ----------------------------------------------------- */
/* FIX: Make Upload-Box text & filename visible (BLACK)  */
/* ----------------------------------------------------- */
[data-testid="stFileUploader"] section div span {
    color: black !important;
}

[data-testid="stFileUploader"] section div {
    color: black !important;
}

[data-testid="stFileUploader"] label {
    color: #d8f7ff !important;
}
/* ----------------------------------------------------- */
/* ----------------------------------------------------- */
/* ----------------------------------------------------- */
/* FINAL FIX: Make all text inside the file uploader BLACK */
/* ----------------------------------------------------- */

/* Main "Drag and drop file here" text */
[data-testid="stFileUploader"] * {
    color: black !important;
}

/* Upload box background */
[data-testid="stFileUploader"] section {
    background-color: rgba(255,255,255,0.9) !important;
    border-radius: 10px !important;
}

/* "Browse files" button text */
[data-testid="stFileUploader"] button {
    color: black !important;
}

/* Upload description text */
[data-testid="stFileUploader"] small {
    color: black !important;
}

/* Uploaded filename */
[data-testid="stFileUploader"] span {
    color: black !important;
}




</style>
"""
st.markdown(css, unsafe_allow_html=True)


# ---------------------- REGISTRATION PAGE ----------------------
# ---------------------- SESSION INITIALIZATION ----------------------
if "registered" not in st.session_state:
    st.session_state.registered = False

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "page" not in st.session_state:
    st.session_state.page = "start"

if "user_data" not in st.session_state:
    st.session_state.user_data = {}
    
# GPS Location Storage
if "location" not in st.session_state:
    st.session_state.location = {"latitude": None, "longitude": None, "description": ""}



# ---------------------- START PAGE ----------------------
def start_page():

    st.markdown("<h1 style='text-align:center;'>Register / Login</h1>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([2,1.2,2])
    with col2:

        # Registration fields shown on START PAGE
        email = st.text_input("Email", key="reg_email")
        username = st.text_input("Username", key="reg_user")
        password = st.text_input("Password", type="password", key="reg_pass")

        if st.button("Register"):
            if email and username and password:
                st.session_state.user_data = {
                    "email": email,
                    "username": username,
                    "password": password
                }
                st.session_state.registered = True
                st.success("Registration successful! Please login.")
                st.session_state.page = "login"
                st.rerun()
            else:
                st.error("Please fill all fields to register.")

        st.markdown("<hr>", unsafe_allow_html=True)

        # Login button in start page (no need to fill fields)
        if st.button("Already registered? Login"):
            st.session_state.page = "login"
            st.rerun()


# ---------------------- LOGIN PAGE ----------------------
def login_page():

    st.markdown("<h1 style='text-align:center;'>Login</h1>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([2,1.2,2])
    with col2:

        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", key="login_pass")

        if st.button("Login Now"):
            if (username == st.session_state.user_data.get("username") and
                password == st.session_state.user_data.get("password")):

                st.session_state.logged_in = True
                st.success("Login Successful!")
                st.session_state.page = "home"
                st.rerun()
            else:
                st.error("Incorrect username or password.")

        if st.button("Back"):
            st.session_state.page = "start"
            st.rerun()


# ---------------------- HOME PAGE ----------------------
def home_page():

    st.markdown("<h1 style='text-align:center;'>Welcome AI To Detect Microplastic In Water</h1>", unsafe_allow_html=True)

    st.markdown(
        f"<h2 style='text-align:center; color:#00e6e6;'>Hello, {st.session_state.user_data['username']} 👋</h2>",
        unsafe_allow_html=True
    )

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.page = "start"
        st.rerun()


# ---------------------- ROUTER ----------------------
if st.session_state.page == "start":
    start_page()

elif st.session_state.page == "login":
    login_page()

elif st.session_state.page == "home":
    home_page()
    # 🚫 STOP showing navbar/pages before login
if not st.session_state.logged_in:
    st.stop()


# ---------------------- WORKING PAGE NAVIGATION ----------------------
st.markdown("""
<div class="navbar">
    <div style="font-size:22px;font-weight:700;">AI To Detect Microplastic In Water</div>
</div>
""", unsafe_allow_html=True)

page = st.radio(
    "Navigation",
    ["Home", "About", "Upload", "Summary"],
    horizontal=True
)




# ---------------------- LOGOUT ----------------------
if page == "Logout":
    st.session_state.registered = False
    st.rerun()


# ---------------------- HOME PAGE ----------------------
if page == "Home":
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)

    # Animated neon heading
    st.markdown("""
    <h1 style="
        font-size: 40px; 
        text-align: center; 
        font-weight: 800; 
        color: white;
        text-shadow: 0 0 15px #00eaff, 0 0 30px #00eaff;
        margin-bottom: 10px;
    ">
        Welcome AI To Detect Microplastic In Water
    </h1>
    """, unsafe_allow_html=True)

    # Divider line
    st.markdown("""
    <hr style="border: 1px solid rgba(255,255,255,0.4); 
               margin-top: -10px; margin-bottom: 20px;">
    """, unsafe_allow_html=True)

    # Description text
    st.markdown("""
    <p style="text-align: center; font-size: 18px;">
        Analyze water samples using powerful YOLO-based deep learning.<br>
        Detect, count, and visualize microplastics instantly.
    </p>
    """, unsafe_allow_html=True)

    # 3-card layout
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.18); 
            backdrop-filter: blur(14px);
            padding: 20px; border-radius: 15px;
            text-align: center;
            border: 1px solid rgba(255,255,255,0.35);
        ">
            <h3> What it Does</h3>
            <li>Number of microplastics in the sample</li>
            <li>Approximate size of each particle</li>
            <li>Position of detected particles</li>
            <li>Overall contamination level</li>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.18); 
            backdrop-filter: blur(14px);
            padding: 20px; border-radius: 15px;
            text-align: center;
            border: 1px solid rgba(255,255,255,0.35);
        ">
            <h3> Upload Guidelines</h3>
            <li>Use a clear and bright image with good lighting.</li>
            <li>Avoid shadows or water reflections.</li>
            <li>Use a white or light background under the sample.</li>
            <li>Keep the camera steady; avoid blurred images.</li>
            <li>Accepted formats: JPG, JPEG, PNG.</li>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.18); 
            backdrop-filter: blur(14px);
            padding: 20px; border-radius: 15px;
            text-align: center;
            border: 1px solid rgba(255,255,255,0.35);
        ">
            <h3> YOLO Model</h3>
           <li>High-accuracy detection of small particles</li>
            <li>Fast processing speed using neural networks</li>
            <li>Bounding box visualization for each microplastic</li>
            <li>Optimized final model: <b>best.pt</b></li>
        </div>
        """, unsafe_allow_html=True)

    # CTA Button
    st.markdown("<br>", unsafe_allow_html=True)
    st.write("### 👉 Ready to analyze your image!?")
    st.write("**Go to the Upload page to start detection!**")

    st.markdown('</div>', unsafe_allow_html=True)




# ---------------------- ABOUT PAGE ----------------------
elif page == "About":
    st.markdown('<div class="neon-card">', unsafe_allow_html=True)

    st.markdown("""
    <h1 style="text-align:center; color:#00e6e6;">About Microplastics</h1>

    <p style="font-size:18px; line-height:1.6;">
        Microplastics are tiny plastic particles less than <b>5 mm</b> in size.  
        They come from broken plastic waste, synthetic clothes, cosmetics, bottles, and industrial processes.  
        These particles enter water bodies and pose risk to <b>human health</b> and <b>marine life</b>.
    </p>

    <h2 style="color:#00e6e6;"> Sources of Microplastics</h2>
    <ul style="font-size:17px; line-height:1.8;">
        <li> Personal care products (face scrubs, body wash)</li>
        <li> Synthetic clothing like polyester & nylon</li>
        <li> Plastic bags, bottles & packaging</li>
        <li> Tire wear particles on roads</li>
        <li> Industrial waste and microbeads</li>
    </ul>

    <h2 style="color:#00e6e6;"> Why Are Microplastics Dangerous?</h2>
    <ul style="font-size:17px; line-height:1.8;">
        <li> They accumulate inside fish, entering the human food chain.</li>
        <li> Linked to hormonal imbalance, cancer risk, and organ toxicity.</li>
        <li> Pollute oceans, rivers, soil, and even drinking water.</li>
        <li> Microplastics carry harmful chemicals and bacteria.</li>
    </ul>

    <h2 style="color:#00e6e6;"> How This AI System Helps</h2>
    <p style="font-size:17px; line-height:1.6;">
        This project uses a <b>YOLO-based deep learning model</b> to automatically detect microplastics in water samples.
        The AI:
    </p>
    <ul style="font-size:17px; line-height:1.8;">
        <li> Identifies tiny particles that are difficult to see manually.</li>
        <li> Measures particle size & area.</li>
        <li> Counts total microplastics instantly.</li>
        <li> Provides fast, accurate, automated analysis.</li>
    </ul>

    <h2 style="color:#00e6e6;">✔ Tips to Reduce Microplastics</h2>
    <ul style="font-size:17px; line-height:1.8;">
        <li> Avoid single-use plastics</li>
        <li> Use natural fiber clothing (cotton, linen)</li>
        <li> Recycle responsibly</li>
        <li> Carry reusable bags and bottles</li>
        <li> Choose eco-friendly cosmetic products</li>
    </ul>
    """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)



# ---------------------- UPLOAD PAGE ----------------------
# ---------------------- UPLOAD PAGE ----------------------
elif page == "Upload":
    st.markdown('<div class="neon-card">', unsafe_allow_html=True)
    st.header("Upload Image for Detection")

    # ---------------------- GPS AUTO-DETECT ONLY ----------------------
    st.subheader(" Auto Detect Sampling Location")

    gps_script = """
    <script>
    function sendLocation() {
        navigator.geolocation.getCurrentPosition(
            (pos) => {
                const lat = pos.coords.latitude;
                const lon = pos.coords.longitude;

                const streamlitMsg = {
                    "type": "streamlit:setComponentValue",
                    "value": {"lat": lat, "lon": lon}
                };
                window.parent.postMessage(streamlitMsg, "*");
            },
            (err) => {
                alert("GPS Permission Denied. Please enable location access.");
            }
        );
    }
    sendLocation();
    </script>
    """

    gps_data = st.components.v1.html(gps_script, height=0)

    # Read GPS values from Streamlit event
    location_input = st.session_state.get("component_value", None)

    if location_input:
        st.session_state.location = {
            "latitude": location_input["lat"],
            "longitude": location_input["lon"],
            "description": "Auto-detected Location"
        }

    # Show detected GPS
    if st.session_state.location["latitude"]:
        st.success(
            f" Current GPS Location → "
            f"Lat: {st.session_state.location['latitude']} | "
            f"Lon: {st.session_state.location['longitude']}"
        )
    else:
        st.warning(" Detecting GPS… Please allow browser location access.")

    # ---------------------- IMAGE UPLOAD ----------------------
    uploaded = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])

    if uploaded:
        img_bytes = uploaded.read()
        image = Image.open(io.BytesIO(img_bytes)).convert("RGB")

        st.image(image, caption="Uploaded Image", use_column_width=True)

        # YOLO detection
        result = detect_particles(np.array(image))
        st.session_state.last_result = result

        annotated = Image.fromarray(result["annotated"])

        st.subheader("Detection Results")
        st.image(annotated, caption="Detected Microplastics", use_column_width=True)
        st.write(f"Total Detected: **{len(result['boxes'])}**")

    st.markdown("</div>", unsafe_allow_html=True)
    

# ---------------------- SUMMARY PAGE ----------------------
elif page == "Summary":
    import pdfkit
    from datetime import datetime
    import pandas as pd
    import tempfile
    import qrcode
    import os
    import time
    import streamlit as st

    st.markdown('<div class="neon-card">', unsafe_allow_html=True)
    st.header("Detection Summary")

    # ---------------- LOCATION DISPLAY ----------------
    st.subheader(" Sampling Location")

    loc = st.session_state.location

    if loc["latitude"]:
        st.write(f"**Latitude:** {loc['latitude']}")
        st.write(f"**Longitude:** {loc['longitude']}")
        st.write(f"**Description:** {loc['description']}")
    else:
        st.warning("No location added for this sample.")

    # ---------------- Validate session ----------------
    if "last_result" not in st.session_state:
        st.warning("No detection done yet. Upload an image first.")
        st.stop()

    boxes = st.session_state.last_result["boxes"]
    total = len(boxes)

    # ---------------- RISK CHECK ----------------
    if total == 0:
        risk = "🟢 SAFE"
        msg = "No microplastics detected. Your water sample is clean."
    else:
        risk = "🔴 RISK"
        msg = f"{total} microplastics detected. Water is contaminated."

    st.subheader(f"Risk Level: {risk}")
    st.info(msg)

    if total > 0:
        st.table(boxes)

    # ---------------- PDF GENERATION ----------------
    if st.button("📄 Generate PDF Report"):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        clean_risk = risk.replace("🟢", "").replace("🔴", "")

        # ---------- Build HTML ----------
        html = f"""
        <h1>Microplastic Detection Report</h1>
        <p><b>Date:</b> {now}</p>

        <h3>📍 Sampling Location</h3>
        <p><b>Latitude:</b> {loc['latitude']}</p>
        <p><b>Longitude:</b> {loc['longitude']}</p>
        <p><b>Description:</b> {loc['description']}</p>

        <p><b>Total Microplastics Detected:</b> {total}</p>
        <p><b>Risk Level:</b> {clean_risk}</p>
        <p><b>Comments:</b> {msg}</p>
        """

        if total > 0:
            df = pd.DataFrame(boxes)
            html += "<h3>Detection Details</h3>"
            html += df.to_html(index=False)

        # ---------- Create Temp HTML + PDF ----------
        temp_html = tempfile.NamedTemporaryFile(delete=False, suffix=".html")
        temp_html_path = temp_html.name
        temp_html.close()

        temp_pdf = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
        temp_pdf_path = temp_pdf.name
        temp_pdf.close()

        with open(temp_html_path, "w", encoding="utf-8") as f:
            f.write(html)

        path_wkhtmltopdf = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
        config = pdfkit.configuration(wkhtmltopdf=path_wkhtmltopdf)

        pdfkit.from_file(temp_html_path, temp_pdf_path, configuration=config)

        time.sleep(0.3)

        static_folder = "static_reports"
        os.makedirs(static_folder, exist_ok=True)

        local_pdf_path = os.path.join(static_folder, "Microplastic_Report.pdf")

        if os.path.exists(local_pdf_path):
            try:
                os.remove(local_pdf_path)
            except PermissionError:
                st.error("⚠ Please CLOSE the existing PDF before generating a new one.")
                st.stop()

        os.replace(temp_pdf_path, local_pdf_path)

        download_url = f"http://localhost:8501/{local_pdf_path}"

        qr = qrcode.make(download_url)
        qr_path = os.path.join(static_folder, "qr_code.png")
        qr.save(qr_path)

        st.success("✅ PDF Report Generated Successfully! Scan the QR below to download:")
        st.image(qr_path, width=250)

        with open(local_pdf_path, "rb") as pdf_file:
            st.download_button(
                label="⬇ Download PDF Report",
                data=pdf_file,
                file_name="Microplastic_Report.pdf",
                mime="application/pdf"
            )
