import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Puri Vuri | Smart Canteen Solutions", page_icon="🍛", layout="wide"
)

# Custom Styling for Pitch Deck Look
st.markdown(
    """
    <style>
        .hero-title {
            font-size: 3.5rem;
            font-weight: 800;
            color: #1e293b;
            line-height: 1.2;
        }
        .hero-subtitle {
            font-size: 1.25rem;
            color: #64748b;
            margin-bottom: 2rem;
        }
        .problem-card {
            background-color: #fef2f2;
            border-left: 4px solid #ef4444;
            padding: 20px;
            border-radius: 8px;
            height: 100%;
        }
        .solution-card {
            background-color: #f0fdf4;
            border-left: 4px solid #22c55e;
            padding: 20px;
            border-radius: 8px;
            height: 100%;
        }
        .cta-container {
            background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
            padding: 40px;
            border-radius: 16px;
            text-align: center;
            border: 2px dashed #f59e0b;
            margin-top: 40px;
        }
    </style>
""",
    unsafe_allow_html=True,
)

# --- HERO SECTION ---
st.markdown("<br>", unsafe_allow_html=True)
col_text, col_img = st.columns([3, 2])

with col_text:
    st.markdown(
        "<span style='background:#fef3c7; color:#b45309; padding:6px 14px; border-radius:20px; font-size:13px; font-weight:700;'>VIT-AP EXCLUSIVE INNOVATION</span>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<h1 class='hero-title' style='margin-top: 15px;'>Digitizing Puri Vuri, One Chaat at a Time.</h1>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<p class='hero-subtitle'>Eliminate chaotic paper queues, track daily stock seamlessly, and speed up orders during peak university hours.</p>",
        unsafe_allow_html=True,
    )
    st.markdown("🚀 **Built specifically for the Puri Vuri stall at VIT-AP.**")

with col_img:
    st.markdown(
        """
        <div style="background: #fff; padding: 30px; border-radius: 20px; border: 1px solid #e2e8f0; text-align: center; box-shadow: 0 10px 25px -5px rgba(0,0,0,0.05);">
            <h1 style="font-size: 64px; margin: 0;">🍛⚡</h1>
            <h3 style="color: #b45309; margin-top: 10px;">Puri Vuri OS</h3>
            <p style="color: #64748b; font-size: 13px;">The future of campus street food ordering.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<hr style='margin: 50px 0;'>", unsafe_allow_html=True)

# --- THE HOOK: PROBLEM VS SOLUTION ---
st.markdown(
    "<h2 style='text-align: center; margin-bottom: 30px;'>Why Upgrade Puri Vuri?</h2>",
    unsafe_allow_html=True,
)

col_p, col_s = st.columns(2)

with col_p:
    st.markdown(
        """
        <div class='problem-card'>
            <h3 style='color: #991b1b; margin-top: 0;'>❌ The Current Struggles</h3>
            <ul style='color: #7f1d1d; line-height: 1.8; margin-bottom: 0;'>
                <li><strong>Long Physical Queues:</strong> Students crowd the stall during breaks, causing blockages.</li>
                <li><strong>Token Chaos:</strong> Paper slips get lost, leading to confusion over whose turn it is.</li>
                <li><strong>Inventory Surprises:</strong> Students order items like Sev Puri without knowing they sold out 10 minutes ago.</li>
                <li><strong>Mental Calculation Stress:</strong> Managing cash, change, and multiple items during heavy rush.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col_s:
    st.markdown(
        """
        <div class='solution-card'>
            <h3 style='color: #166534; margin-top: 0;'>✅ The Puri Vuri App Solution</h3>
            <ul style='color: #14532d; line-height: 1.8; margin-bottom: 0;'>
                <li><strong>Digital Token Stream:</strong> Students get a unique daily token instantly on their phones.</li>
                <li><strong>Live Menu Control:</strong> Vendor can toggle items off with one click the second they sell out.</li>
                <li><strong>Order Capacity Caps:</strong> Set a max limit (e.g., 100 orders) so the vendor never gets overwhelmed.</li>
                <li><strong>Zero Paper Waste:</strong> Everything runs smoothly through a lightning-fast cloud web app.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<hr style='margin: 50px 0;'>", unsafe_allow_html=True)

# --- HOW IT WORKS (FOR THE VENDOR) ---
st.markdown(
    "<h2 style='text-align: center; margin-bottom: 30px;'>How It Works for You</h2>",
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(
        "### 1. Morning Setup\nLog in using your secure vendor passcode (`employee` / `vitap@321`) to set how many total orders you want to take today."
    )
with c2:
    st.markdown(
        "### 2. Live Control\nIf Bhel Puri runs out of ingredients, instantly flip the toggle switch—it vanishes from student screens immediately."
    )
with c3:
    st.markdown(
        "### 3. Smooth Serving\nStudents walk up showing their digital token number (`#105`). No arguments, no crowding, maximum speed."
    )

# --- CALL TO ACTION ---
st.markdown(
    """
    <div class='cta-container'>
        <h2 style='color: #78350f; margin-top: 0;'>Ready to see it live in action?</h2>
        <p style='color: #92400e;'>Switch over to the prototype app and test it out right now on your phone.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
