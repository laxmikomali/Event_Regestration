import streamlit as st
import requests


# ============================================================
# FASTAPI BACKEND URL
# ============================================================

API_URL = "https://event-regestration-nrh0.onrender.com"


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="📅 Event Registration",
    page_icon="📅",
    layout="centered"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .main {
        background-color: #f5f7fb;
    }

    .title {
        text-align: center;
        color: #4f46e5;
        font-size: 40px;
        font-weight: bold;
    }

    .subtitle {
        text-align: center;
        color: #666666;
        font-size: 18px;
        margin-bottom: 30px;
    }

    .event-box {
        background-color: #eef2ff;
        padding: 20px;
        border-radius: 15px;
        margin-bottom: 25px;
    }

    .success-box {
        background-color: #dcfce7;
        padding: 15px;
        border-radius: 10px;
        color: #166534;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# TITLE
# ============================================================

st.markdown(
    '<div class="title">📅 Event Registration</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Register now and reserve your spot!</div>',
    unsafe_allow_html=True
)


# ============================================================
# EVENT INFORMATION
# ============================================================

st.markdown(
    """
    <div class="event-box">

    <h3>🎉 Tech Innovation 2026</h3>

    <p>📆 <b>Date:</b> September 20, 2026</p>

    <p>⏰ <b>Time:</b> 10:00 AM - 4:00 PM</p>

    <p>📍 <b>Location:</b> Hyderabad</p>

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# REGISTRATION FORM
# ============================================================

st.subheader("📝 Register for an Event")

with st.form("registration_form"):

    name = st.text_input(
        "Full Name",
        placeholder="Enter your full name"
    )

    email = st.text_input(
        "Email Address",
        placeholder="Enter your email"
    )

    phone = st.text_input(
        "Phone Number",
        placeholder="Enter your phone number"
    )

    event = st.selectbox(
        "Select Event",
        [
            "Tech Innovation 2026",
            "AI Workshop",
            "Web Development Seminar"
        ]
    )

    submit = st.form_submit_button(
        "🚀 Register Now"
    )


# ============================================================
# POST - CREATE REGISTRATION
# ============================================================

if submit:

    if not name or not email or not phone:

        st.error("⚠️ Please fill in all fields.")

    else:

        data = {
            "name": name,
            "email": email,
            "phone": phone,
            "event": event
        }

        try:

            response = requests.post(
                f"{API_URL}/registrations",
                json=data,
                timeout=10
            )

            if response.status_code == 200:

                result = response.json()

                st.success(
                    "🎉 Registration successful!"
                )

                st.json(result)

            else:

                st.error(
                    f"Registration failed: "
                    f"{response.text}"
                )

        except requests.exceptions.RequestException as e:

            st.error(
                f"❌ Could not connect to FastAPI server.\n\n{e}"
            )


# ============================================================
# VIEW REGISTRATIONS
# ============================================================

st.divider()

st.subheader("👥 Registered Participants")

if st.button("🔄 Load Registrations"):

    try:

        response = requests.get(
            f"{API_URL}/registrations",
            timeout=10
        )

        if response.status_code == 200:

            result = response.json()

            st.write(
                f"Total Registrations: "
                f"**{result['total']}**"
            )

            if result["registrations"]:

                st.dataframe(
                    result["registrations"],
                    use_container_width=True
                )

            else:

                st.info("No registrations yet.")

        else:

            st.error(
                f"Could not retrieve registrations: "
                f"{response.text}"
            )

    except requests.exceptions.RequestException as e:

        st.error(
            f"❌ Could not connect to backend.\n\n{e}"
        )
