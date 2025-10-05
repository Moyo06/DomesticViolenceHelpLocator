import pandas as pd
import streamlit as st

# Load data
data = pd.read_csv("help_centers.csv")

st.title("🚨 Domestic Violence Help Locator")
st.caption("Quickly find shelters, counselling, legal help and hotlines in Nigeria. (Demo)")

st.warning(
    "⚠️ This is a demo prototype. If you are in immediate danger, call local emergency services first. "
    "This tool aims to help locate support resources and is not a substitute for emergency response."
)

# 🚨 PANIC BUTTON (Call)
st.markdown(
    """
    <div style="text-align: center; margin: 20px;">
        <a href="tel:112" style="
            background-color: red;
            color: white;
            padding: 15px 30px;
            text-decoration: none;
            font-size: 20px;
            border-radius: 10px;
            font-weight: bold;
        ">
        🚨 PANIC BUTTON (Call 112 Now)
        </a>
    </div>
    """,
    unsafe_allow_html=True
)

# 🚨 PANIC SMS BUTTON
emergency_number = "+234XXXXXXXXXX"  # Replace with real hotline or 112
sms_message = "HELP! I am in danger. Please send assistance immediately."

st.markdown(
    f"""
    <div style="text-align: center; margin: 20px;">
        <a href="sms:{emergency_number}?body={sms_message}" style="
            background-color: darkorange;
            color: white;
            padding: 15px 30px;
            text-decoration: none;
            font-size: 18px;
            border-radius: 10px;
            font-weight: bold;
        ">
        📩 SEND SOS SMS
        </a>
    </div>
    """,
    unsafe_allow_html=True
)

# 🌍 Language selection
lang = st.selectbox("Choose Language", ["English", "Pidgin", "Yoruba", "Hausa", "Igbo"])

translations = {
    "English": {"search": "Enter your city or state", "found": "Found help center(s):"},
    "Pidgin": {"search": "Type your city or state", "found": "We don see help centers:"},
    "Yoruba": {"search": "Tẹ ilu tabi ipinlẹ rẹ", "found": "A ri ile iranlọwọ:"},
    "Hausa": {"search": "Shigar da garinku ko jiharku", "found": "Mun samo cibiyoyin taimako:"},
    "Igbo": {"search": "Tinye obodo gị ma ọ bụ steeti gị", "found": "Anyị hụrụ ebe enyemaka:"}
}

# 🔍 Search bar
query = st.text_input(translations[lang]["search"])

# Filter results
if query:
    results = data[data.apply(lambda row: query.lower() in str(row).lower(), axis=1)]
else:
    results = data.copy()

st.success(f"{translations[lang]['found']} {len(results)}")

# 🗺️ Map view
if "latitude" in results.columns and "longitude" in results.columns:
    map_df = results[["latitude", "longitude"]].dropna()
    st.map(map_df)

# 📋 Show results with emergency call and resource info
for _, row in results.iterrows():
    st.subheader(row["Name"])
    st.write(f"📍 {row['Address']}, {row['State']}")
    st.write(f"📞 {row['Phone']}")

    # Click-to-call number
    st.markdown(f"[📞 Call Now](tel:{row['Phone']})", unsafe_allow_html=True)

    # Expandable resource info
    with st.expander("More info"):
        st.write(f"ℹ️ {row['SourceNote']}")
        st.write("Services: Shelter, Counselling, Legal Aid, Hotline")

    st.markdown("---")

# 💬 Anonymous Chat (Demo)
st.subheader("💬 Anonymous Chat (Demo)")
user_msg = st.text_input("Type your message here:")
if user_msg:
    st.write("🧑 You (anonymous):", user_msg)
    st.write("🤝 Helper: Thank you for reaching out. You are not alone. "
             "If you are in danger, please use the emergency numbers above.")
