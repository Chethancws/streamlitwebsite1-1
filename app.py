from datetime import datetime
import io
import time
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image
import streamlit as st

# ---------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------
st.set_page_config(
    page_title="My Streamlit Website",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Simple theme helpers
PRIMARY = "#2563eb"
MUTED = "#6b7280"

def hero(title: str, subtitle: str = ""):
    st.markdown(
        f"""
        <div style="padding:1.1rem;border:1px solid #eee;border-radius:12px;
             background:linear-gradient(135deg,#fafafa,#ffffff);">
          <h1 style="margin:0 0 .25rem 0;">{title}</h1>
          <p style="margin:0;color:{MUTED};">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")

# ---------------------------------------------------------------------
# Sidebar (navigation)
# ---------------------------------------------------------------------
with st.sidebar:
    st.title("🌐 My Website")
    page = st.radio("Go to", ["Home", "Gallery", "Data & Charts", "Contact"])
    st.markdown("---")
    st.caption("Built with Streamlit — pure Python.")
    st.markdown(
        f"""
        <small style="color:{MUTED}">
        Tip: Use the radio above to switch pages. 
        Try uploading an image or sending the contact form.
        </small>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------------------
# HOME
# ---------------------------------------------------------------------
if page == "Home":
    hero("Welcome 👋", "A minimal website built using only Python with Streamlit.")

    c1, c2 = st.columns([1.7, 1], vertical_alignment="center")

    with c1:
        st.subheader("About this template")
        st.write(
            """
            This is a single-file Streamlit app you can deploy locally or to the cloud.
            It includes:
            - Sidebar navigation
            - Image uploads + downloads
            - Data table with CSV export
            - A Matplotlib line chart
            - A simple Contact form (saved in memory)
            """
        )
        with st.expander("How to deploy online (summary)"):
            st.write(
                """
                1) Push `app.py` to a public GitHub repo. 
                2) Go to **streamlit.io/cloud** → **New app** → pick your repo and `app.py`. 
                3) Click **Deploy** → you’ll get a public URL like `https://yourname.streamlit.app`.
                """
            )

    with c2:
        st.image(
            "https://static.streamlit.io/examples/dice.jpg",
            caption="Replace with your own images on the Gallery page.",
            use_container_width=True,
        )

    st.markdown("### Quick demo metrics")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Visitors", "1,284", "+56")
    m2.metric("Signups", "93", "+6")
    m3.metric("Bounce", "34%", "-2%")
    m4.metric("Uptime", "100%", "OK")

# ---------------------------------------------------------------------
# GALLERY
# ---------------------------------------------------------------------
elif page == "Gallery":
    hero("Gallery 🖼️", "Upload one or more images and view/download them.")

    files = st.file_uploader(
        "Upload images (PNG/JPG)", type=["png", "jpg", "jpeg"], accept_multiple_files=True
    )

    if files:
        cols = st.columns(3)
        for i, f in enumerate(files):
            try:
                img = Image.open(f).convert("RGB")
                with cols[i % 3]:
                    st.image(img, caption=f.name, use_container_width=True)
                    st.caption(f"Size: {img.size[0]}×{img.size[1]} • Mode: {img.mode}")

                    # Offer a download (re-encoded as JPEG)
                    buf = io.BytesIO()
                    img.save(buf, format="JPEG", quality=90)
                    st.download_button(
                        "Download JPG",
                        data=buf.getvalue(),
                        file_name=f"{f.name.rsplit('.',1)[0]}.jpg",
                        mime="image/jpeg",
                        use_container_width=True,
                    )
            except Exception as e:
                st.error(f"Could not load {f.name}: {e}")
    else:
        st.info("Upload images to see them here.")

# ---------------------------------------------------------------------
# DATA & CHARTS
# ---------------------------------------------------------------------
elif page == "Data & Charts":
    hero("Data & Charts 📊", "Generate a small dataset and visualize it.")

    st.subheader("Sample data")
    rows = st.slider("How many rows?", 10, 365, 60, help="Adjust to see a longer/shorter period.")
    df = pd.DataFrame(
        {
            "date": pd.date_range(datetime.now().date(), periods=rows, freq="D"),
            "visits": (pd.Series(range(rows)) * 2.8 + 20).round().astype(int),
            "signups": (pd.Series(range(rows)) * 1.1 + 5).round().astype(int),
        }
    )
    st.dataframe(df, use_container_width=True)

    # CSV download
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download CSV", data=csv, file_name="sample_data.csv", mime="text/csv")

    st.subheader("Visits over time (Matplotlib)")
    fig, ax = plt.subplots()
    ax.plot(df["date"], df["visits"], marker="o")
    ax.set_xlabel("Date")
    ax.set_ylabel("Visits")
    ax.set_title("Visits Over Time")
    ax.grid(True, linewidth=0.3)
    st.pyplot(fig, use_container_width=True)

# ---------------------------------------------------------------------
# CONTACT
# ---------------------------------------------------------------------
elif page == "Contact":
    hero("Contact ✉️", "Submit a message. (Stored in memory for this demo.)")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    with st.form("contact_form", clear_on_submit=True, border=True):
        name = st.text_input("Your name")
        email = st.text_input("Email")
        topic = st.selectbox("Topic", ["General", "Support", "Feedback", "Partnership"])
        message = st.text_area("Message", height=150)
        submit = st.form_submit_button("Send")

    if submit:
        if not name or not email or not message:
            st.warning("Please fill name, email and message.")
        else:
            st.session_state.messages.append(
                {
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "name": name,
                    "email": email,
                    "topic": topic,
                    "message": message,
                }
            )
            with st.spinner("Sending…"):
                time.sleep(0.5)
            st.success("Thanks! Your message was recorded (session memory).")

    if st.session_state.messages:
        st.markdown("### Recent messages")
        st.table(pd.DataFrame(st.session_state.messages))
    else:
        st.info("No messages yet.")

# ---------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------
st.markdown("---")
st.caption(
    "© " + str(datetime.now().year)
    + " • Built in Python with Streamlit. Customize `app.py` to make it your own."
)