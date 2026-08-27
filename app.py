import streamlit as st

# Page Configuration
st.set_page_config(page_title="Puri Vuri Canteen", page_icon="🍛", layout="centered")

# Initialize Session State for Database Mocking
if "menu" not in st.session_state:
    st.session_state.menu = {
        "Bhel Puri": {"price": 40, "available": True},
        "Sev Puri": {"price": 50, "available": True},
        "Masala Puri": {"price": 45, "available": True},
        "Dahi Puri": {"price": 60, "available": False},
    }

if "registered_users" not in st.session_state:
    st.session_state.registered_users = {}

if "orders_taken" not in st.session_state:
    st.session_state.orders_taken = 12

if "max_orders" not in st.session_state:
    st.session_state.max_orders = 50

if "token_sequence" not in st.session_state:
    st.session_state.token_sequence = 100

if "logged_in_user" not in st.session_state:
    st.session_state.logged_in_user = None

if "user_role" not in st.session_state:
    st.session_state.user_role = None

# App Header
st.title("🍛 Puri Vuri - VIT-AP")
st.markdown("---")

# Navigation / Login State Management
if st.session_state.logged_in_user is None:
    tab1, tab2 = st.tabs(["👨‍🎓 Student Portal", "👨‍🍳 Employee Portal"])

    # Student Tab
    with tab1:
        st.subheader("Student Login / Register")
        s_user = st.text_input("Username", key="s_user_input")
        s_pass = st.text_input("Password", type="password", key="s_pass_input")

        col1, col2 = st.columns(2)
        with col1:
            if st.button("Register"):
                if not s_user or not s_pass:
                    st.warning("Please fill in both fields.")
                elif s_user in st.session_state.registered_users:
                    st.error("Username already exists! Try logging in.")
                else:
                    st.session_state.registered_users[s_user] = s_pass
                    st.success("Registered successfully! Now click Login.")
        with col2:
            if st.button("Login", type="primary"):
                if (
                    s_user in st.session_state.registered_users
                    and st.session_state.registered_users[s_user] == s_pass
                ):
                    st.session_state.logged_in_user = s_user
                    st.session_state.user_role = "student"
                    st.rerun()
                else:
                    st.error("Invalid credentials.")

    # Employee Tab
    with tab2:
        st.subheader("Employee Login")
        e_user = st.text_input("Employee Username", key="e_user_input")
        e_pass = st.text_input("Password", type="password", key="e_pass_input")

        if st.button("Login as Employee", type="primary"):
            if e_user == "employee" and e_pass == "vitap@321":
                st.session_state.logged_in_user = "Employee"
                st.session_state.user_role = "employee"
                st.rerun()
            else:
                st.error(
                    "Invalid Employee Credentials (Use: employee / vitap@321)"
                )

# --- STUDENT DASHBOARD ---
elif st.session_state.user_role == "student":
    st.sidebar.markdown(f"**Logged in as:** {st.session_state.logged_in_user}")
    if st.sidebar.button("Logout"):
        st.session_state.logged_in_user = None
        st.session_state.user_role = None
        st.rerun()

    st.header("Today's Available Chaat Menu")
    st.write("Select your items and proceed to secure payment:")

    selected_items = []
    total_price = 0

    for item, details in st.session_state.menu.items():
        if details["available"]:
            col1, col2 = st.columns([3, 1])
            with col1:
                is_selected = st.checkbox(
                    f"{item} (₹{details['price']})", key=item
                )
            if is_selected:
                selected_items.append(item)
                total_price += details["price"]

    st.markdown("---")
    st.markdown(f"### Total Amount: **₹{total_price}**")

    if st.button("Pay & Generate Token", type="primary"):
        if not selected_items:
            st.warning("Please select at least one item.")
        elif st.session_state.orders_taken >= st.session_state.max_orders:
            st.error("Sorry! Order capacity for today has been reached.")
        else:
            st.session_state.orders_taken += 1
            st.session_state.token_sequence += 1
            current_token = st.session_state.token_sequence

            st.success("Payment Successful! Order Placed.")
            st.markdown(
                f"""
                <div style="background-color:#fff3cd;padding:20px;border-radius:10px;text-align:center;border:2px dashed #ffeeba;">
                    <h3 style="color:#856404;margin:0;">YOUR TOKEN NUMBER</h3>
                    <h1 style="color:#533f03;font-size:48px;margin:10px 0;">#{current_token}</h1>
                    <p style="color:#856404;font-size:12px;margin:0;">Show this at the Puri Vuri counter when your number is called.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

# --- EMPLOYEE DASHBOARD ---
elif st.session_state.user_role == "employee":
    st.sidebar.markdown("**Logged in as:** Employee (VIT-AP)")
    if st.sidebar.button("Logout"):
        st.session_state.logged_in_user = None
        st.session_state.user_role = None
        st.rerun()

    st.header("Employee Management Dashboard")

    # Order capacity config
    st.session_state.max_orders = st.number_input(
        "Max Orders Allowed Today",
        min_value=1,
        max_value=500,
        value=st.session_state.max_orders,
    )

    st.markdown("### Toggle Available Items for Today")
    for item in st.session_state.menu:
        current_status = st.session_state.menu[item]["available"]
        new_status = st.checkbox(item, value=current_status, key=f"emp_{item}")
        st.session_state.menu[item]["available"] = new_status

    st.markdown("---")
    st.metric(
        label="Orders Taken Today",
        value=f"{st.session_state.orders_taken} / {st.session_state.max_orders}",
    )
    st.info("Tokens automatically reset daily based on the system sequence.")
