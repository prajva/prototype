import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Puri Vuri | Official Campus Portal", page_icon="🍛", layout="centered"
)

# Custom Professional Styling
st.markdown(
    """
    <style>
        .main { background-color: #f8fafc; }
        .stButton>button {
            width: 100%;
            border-radius: 8px;
            font-weight: 600;
            padding: 0.6rem 1rem;
            transition: all 0.2s ease-in-out;
        }
        .stButton>button:hover { transform: translateY(-1px); }
        .card-box {
            background: #ffffff;
            padding: 24px;
            border-radius: 12px;
            border: 1px solid #e2e8f0;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
            margin-bottom: 20px;
        }
        .token-display {
            background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
            padding: 30px;
            border-radius: 16px;
            text-align: center;
            border: 2px dashed #f59e0b;
            box-shadow: 0 10px 15px -3px rgba(245, 158, 11, 0.1);
        }
        h1, h2, h3 { color: #1e293b; font-family: 'Inter', sans-serif; }
    </style>
""",
    unsafe_allow_html=True,
)

# Initialize Session State
if "menu" not in st.session_state:
    st.session_state.menu = {
        "Bhel Puri": {"price": 40, "available": True},
        "Sev Puri": {"price": 50, "available": True},
        "Masala Puri": {"price": 45, "available": True},
        "Dahi Puri": {"price": 60, "available": False},
        "Pani Puri (6 pcs)": {"price": 30, "available": True},
    }

if "registered_users" not in st.session_state:
    st.session_state.registered_users = {}

if "orders_taken" not in st.session_state:
    st.session_state.orders_taken = 18

if "max_orders" not in st.session_state:
    st.session_state.max_orders = 100

if "token_sequence" not in st.session_state:
    st.session_state.token_sequence = 118

if "logged_in_user" not in st.session_state:
    st.session_state.logged_in_user = None

if "user_role" not in st.session_state:
    st.session_state.user_role = None

if "active_token" not in st.session_state:
    st.session_state.active_token = None

if "navigation_mode" not in st.session_state:
    st.session_state.navigation_mode = "Pitch / Landing View"

# Sidebar Navigation Toggle (Pitch vs App)
with st.sidebar:
    st.markdown("### 🚀 Portal Navigation")
    st.session_state.navigation_mode = st.radio(
        "Select Mode",
        ["Pitch / Landing View", "Live Prototype App"],
        index=1 if st.session_state.logged_in_user else 0,
    )
    st.markdown("<hr>", unsafe_allow_html=True)
    if st.session_state.logged_in_user:
        st.markdown(f"**Active User:** {st.session_state.logged_in_user}")
        if st.button("Log Out Current Session", type="secondary"):
            st.session_state.logged_in_user = None
            st.session_state.user_role = None
            st.session_state.active_token = None
            st.rerun()

# ----------------------------------------------------
# MODE 1: PITCH & HOOK VIEW (Great for showing vendors)
# ----------------------------------------------------
if st.session_state.navigation_mode == "Pitch / Landing View":
    # Hero Section
    col_text, col_img = st.columns([3, 2])

    with col_text:
        st.markdown(
            "<span style='background:#fef3c7; color:#b45309; padding:6px 14px; border-radius:20px; font-size:13px; font-weight:700;'>VIT-AP EXCLUSIVE INNOVATION</span>",
            unsafe_allow_html=True,
        )
        st.markdown(
            "<h1 style='font-size: 3.2rem; font-weight: 800; color: #1e293b; line-height: 1.2; margin-top: 15px;'>Digitizing Puri Vuri, One Chaat at a Time.</h1>",
            unsafe_allow_html=True,
        )
        st.markdown(
            "<p style='font-size: 1.15rem; color: #64748b; margin-bottom: 2rem;'>Eliminate chaotic paper queues, track daily stock seamlessly, and speed up orders during peak university hours.</p>",
            unsafe_allow_html=True,
        )
        if st.button(
            "🚀 Launch Live Prototype App Now",
            type="primary",
            use_container_width=True,
        ):
            st.session_state.navigation_mode = "Live Prototype App"
            st.rerun()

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

    st.markdown("<hr style='margin: 40px 0;'>", unsafe_allow_html=True)

    # Problem vs Solution Section
    st.markdown(
        "<h2 style='text-align: center; margin-bottom: 25px;'>Why Upgrade Puri Vuri?</h2>",
        unsafe_allow_html=True,
    )
    col_p, col_s = st.columns(2)

    with col_p:
        st.markdown(
            """
            <div style='background-color: #fef2f2; border-left: 4px solid #ef4444; padding: 20px; border-radius: 8px;'>
                <h3 style='color: #991b1b; margin-top: 0;'>❌ Current Struggles</h3>
                <ul style='color: #7f1d1d; line-height: 1.8; margin-bottom: 0;'>
                    <li><strong>Long Physical Queues:</strong> Heavy crowding during evening breaks.</li>
                    <li><strong>Token Chaos:</strong> Paper slips get lost or confused.</li>
                    <li><strong>Inventory Surprises:</strong> Selling out items without notifying students.</li>
                    <li><strong>Rush Stress:</strong> Mental pressure managing cash and multiple orders.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_s:
        st.markdown(
            """
            <div style='background-color: #f0fdf4; border-left: 4px solid #22c55e; padding: 20px; border-radius: 8px;'>
                <h3 style='color: #166534; margin-top: 0;'>✅ Our App Solution</h3>
                <ul style='color: #14532d; line-height: 1.8; margin-bottom: 0;'>
                    <li><strong>Digital Tokens:</strong> Unique auto-resetting daily token numbers.</li>
                    <li><strong>Live Menu Control:</strong> One-click toggles to mark items sold out.</li>
                    <li><strong>Capacity Caps:</strong> Set max daily orders so staff never get overwhelmed.</li>
                    <li><strong>Zero Paper Waste:</strong> Fast, clean, cloud-powered digital workflow.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ----------------------------------------------------
# MODE 2: LIVE PROTOTYPE APP (Student & Employee Portals)
# ----------------------------------------------------
elif st.session_state.navigation_mode == "Live Prototype App":
    # Header Branding
    col_logo, col_title = st.columns([1, 6])
    with col_logo:
        st.markdown(
            "<h1 style='text-align: center; margin: 0;'>🍛</h1>",
            unsafe_allow_html=True,
        )
    with col_title:
        st.markdown(
            "<h2 style='margin-bottom: 0; color: #b45309;'>Puri Vuri Canteen</h2>",
            unsafe_allow_html=True,
        )
        st.markdown(
            "<p style='color: #64748b; font-size: 13px; margin-top: 0;'>VIT-AP University Official Smart Ordering Portal</p>",
            unsafe_allow_html=True,
        )

    st.markdown(
        "<hr style='margin-top: 5px; margin-bottom: 25px;'>",
        unsafe_allow_html=True,
    )

    # 1. AUTHENTICATION PORTAL
    if st.session_state.logged_in_user is None:
        tab_student, tab_employee = st.tabs(
            ["🎓 Student Portal", "💼 Employee Portal"]
        )

        with tab_student:
            st.markdown(
                """
                <div class='card-box'>
                    <h3>Student Authentication</h3>
                    <p style='color: #64748b; font-size: 13px;'>Create a unique account or sign in to order your favorite chaat items instantly.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            with st.form("student_auth_form"):
                s_user = st.text_input(
                    "Campus Username", placeholder="e.g., student_21"
                )
                s_pass = st.text_input(
                    "Password", type="password", placeholder="••••••••"
                )

                col_btn1, col_btn2 = st.columns(2)
                with col_btn1:
                    register_submitted = st.form_submit_button(
                        "Register Account", type="secondary"
                    )
                with col_btn2:
                    login_submitted = st.form_submit_button(
                        "Secure Login", type="primary"
                    )

                if register_submitted:
                    if not s_user or not s_pass:
                        st.warning(
                            "Please fill out both username and password fields."
                        )
                    elif s_user in st.session_state.registered_users:
                        st.error(
                            "Username already taken. Please choose another."
                        )
                    else:
                        st.session_state.registered_users[s_user] = s_pass
                        st.success(
                            "Registration successful! You may now log in securely."
                        )

                if login_submitted:
                    if (
                        s_user in st.session_state.registered_users
                        and st.session_state.registered_users[s_user] == s_pass
                    ):
                        st.session_state.logged_in_user = s_user
                        st.session_state.user_role = "student"
                        st.rerun()
                    else:
                        st.error(
                            "Authentication failed. Check your credentials or register first."
                        )

        with tab_employee:
            st.markdown(
                """
                <div class='card-box'>
                    <h3>Employee Control Center</h3>
                    <p style='color: #64748b; font-size: 13px;'>Authorized vendor management access only.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            with st.form("employee_auth_form"):
                e_user = st.text_input(
                    "Employee Username", placeholder="Enter username"
                )
                e_pass = st.text_input(
                    "Password", type="password", placeholder="Enter password"
                )
                emp_submitted = st.form_submit_button(
                    "Vendor Portal Login", type="primary"
                )

                if emp_submitted:
                    if e_user == "employee" and e_pass == "vitap@321":
                        st.session_state.logged_in_user = "Puri Vuri Vendor"
                        st.session_state.user_role = "employee"
                        st.rerun()
                    else:
                        st.error(
                            "Invalid credentials. Use system default credentials."
                        )

    # 2. STUDENT DASHBOARD
    elif st.session_state.user_role == "student":
        if st.session_state.active_token:
            st.markdown(
                f"""
                <div class='token-display'>
                    <span style='background: #f59e0b; color: white; padding: 4px 12px; border-radius: 20px; font-size: 11px; font-weight: bold; text-transform: uppercase;'>Order Confirmed & Paid</span>
                    <h3 style='color: #78350f; margin-top: 15px;'>TODAY'S TOKEN NUMBER</h3>
                    <h1 style='color: #451a03; font-size: 64px; margin: 0; font-weight: 800;'>#{st.session_state.active_token}</h1>
                    <p style='color: #78350f; font-size: 13px; margin-top: 10px;'>Present this token screen at the counter when your number is called.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("Place Another Order", type="primary"):
                st.session_state.active_token = None
                st.rerun()
        else:
            st.markdown("### 📋 Today's Available Menu")
            st.write(
                "Select items from the list below to build your custom chaat order."
            )

            selected_items = []
            total_amount = 0

            with st.form("order_form"):
                for item, info in st.session_state.menu.items():
                    col_item, col_status = st.columns([3, 1])
                    with col_item:
                        if info["available"]:
                            is_checked = st.checkbox(
                                f"**{item}** — ₹{info['price']}",
                                key=f"chk_{item}",
                            )
                            if is_checked:
                                selected_items.append(item)
                                total_amount += info["price"]
                        else:
                            st.markdown(
                                f"<span style='color: #94a3b8; text-decoration: line-through;'>{item} (₹{info['price']}) — *Sold Out*</span>",
                                unsafe_allow_html=True,
                            )

                st.markdown("<hr>", unsafe_allow_html=True)
                col_sum1, col_sum2 = st.columns([2, 2])
                with col_sum1:
                    st.markdown(
                        f"#### Total Payable: <span style='color: #d97706;'>₹{total_amount}</span>",
                        unsafe_allow_html=True,
                    )
                with col_sum2:
                    checkout_btn = st.form_submit_button(
                        "Proceed to Payment & Generate Token", type="primary"
                    )

                if checkout_btn:
                    if not selected_items:
                        st.warning(
                            "Please select at least one available menu item."
                        )
                    elif (
                        st.session_state.orders_taken
                        >= st.session_state.max_orders
                    ):
                        st.error(
                            "Kitchen capacity reached for today! No more orders accepted."
                        )
                    else:
                        st.session_state.orders_taken += 1
                        st.session_state.token_sequence += 1
                        st.session_state.active_token = (
                            st.session_state.token_sequence
                        )
                        st.rerun()

    # 3. EMPLOYEE DASHBOARD
    elif st.session_state.user_role == "employee":
        st.markdown("### Live Operations Dashboard")

        col_m1, col_m2, col_m3 = st.columns(3)
        with col_m1:
            st.metric(
                label="Total Orders Processed",
                value=f"{st.session_state.orders_taken}",
            )
        with col_m2:
            st.metric(
                label="Max Limit Capacity",
                value=f"{st.session_state.max_orders}",
            )
        with col_m3:
            availability_ratio = f"{int((st.session_state.orders_taken / st.session_state.max_orders) * 100)}%"
            st.metric(label="Capacity Utilized", value=availability_ratio)

        st.markdown("<br>", unsafe_allow_html=True)

        col_c1, col_c2 = st.columns(2)
        with col_c1:
            st.markdown("<div class='card-box'>", unsafe_allow_html=True)
            st.markdown("#### ⚙️ Order Limit Configuration")
            new_max = st.number_input(
                "Max Daily Order Threshold",
                min_value=1,
                max_value=500,
                value=st.session_state.max_orders,
            )
            if new_max != st.session_state.max_orders:
                st.session_state.max_orders = new_max
                st.success("Limit updated successfully.")
            st.markdown("</div>", unsafe_allow_html=True)

        with col_c2:
            st.markdown("<div class='card-box'>", unsafe_allow_html=True)
            st.markdown("#### 🔄 Token Sequence State")
            st.write(
                f"Current active daily sequence counter: **#{st.session_state.token_sequence}**"
            )
            st.info("Tokens auto-reset daily via cloud backend cycle.")
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("#### 🛠️ Manage Daily Menu Availability")
        st.write(
            "Toggle switches to instantly show or hide items from the student app interface."
        )

        with st.form("menu_control_form"):
            for item in st.session_state.menu:
                current_status = st.session_state.menu[item]["available"]
                new_status = st.toggle(
                    f"Available: **{item}** (₹{st.session_state.menu[item]['price']})",
                    value=current_status,
                    key=f"toggle_{item}",
                )
                st.session_state.menu[item]["available"] = new_status

            st.form_submit_button(
                "Save Menu Configuration Changes", type="primary"
            )
