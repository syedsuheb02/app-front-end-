
import streamlit as st
import pytesseract
from PIL import Image
import io
import os

from bill_parser import parse_bill_text


# -----------------------------
# TESSERACT CONFIGURATION
# -----------------------------

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="BillLens",
    page_icon="💡",
    layout="wide"
)


# -----------------------------
# SESSION STATE
# -----------------------------

if "bill_data" not in st.session_state:
    st.session_state.bill_data = None

if "raw_text" not in st.session_state:
    st.session_state.raw_text = None


# -----------------------------
# APPLICATION HEADER
# -----------------------------

st.title("💡 BillLens")

st.subheader(
    "Turning Everyday Household Bills into Smart Savings"
)

st.write(
    "Upload your household bills and discover "
    "how you can save money every month."
)


# -----------------------------
# SIDEBAR NAVIGATION
# -----------------------------

st.sidebar.title("Navigation")

page = st.sidebar.selectbox(
    "Choose a page",
    ["Home", "Upload Bill", "Dashboard", "Insights"]
)


# -----------------------------
# HOME PAGE
# -----------------------------

if page == "Home":

    st.header("Welcome to BillLens!")

    st.write(
        "Your smart household expense assistant."
    )

    st.info(
        "Upload your electricity bill and let "
        "BillLens automatically extract its information."
    )


# -----------------------------
# UPLOAD BILL PAGE
# -----------------------------

elif page == "Upload Bill":

    st.header("📄 Upload Your Bill")

    uploaded_file = st.file_uploader(
        "Choose an electricity bill image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:

        st.success("Bill uploaded successfully!")

        # Display uploaded image
        image = Image.open(
            io.BytesIO(uploaded_file.getvalue())
        ).convert("RGB")

        st.image(
            image,
            caption="Uploaded Bill",
            width=350
        )

        if st.button("🔍 Analyze My Bill"):

            with st.spinner("Reading your bill..."):

                try:
                    # OCR TEXT EXTRACTION
                    extracted_text = pytesseract.image_to_string(
                        image,
                        config="--psm 6"
                    )

                    # SAVE RAW TEXT
                    st.session_state.raw_text = extracted_text

                    # PARSE BILL INFORMATION
                    bill_data = parse_bill_text(
                        extracted_text
                    )

                    st.session_state.bill_data = bill_data

                    st.success(
                        "Bill analysis completed!"
                    )

                except Exception as e:

                    st.error(
                        f"Something went wrong: {e}"
                    )

    # DISPLAY EXTRACTED INFORMATION

    if st.session_state.bill_data:

        st.divider()

        st.header("📊 Extracted Bill Information")

        st.caption(
            "Verify these values before using them. "
            "OCR can sometimes misread numbers."
        )

        bill_data = st.session_state.bill_data

        col1, col2 = st.columns(2)

        with col1:

            bill_type = st.text_input(
                "Bill Type",
                value=bill_data.get("Bill Type", "")
            )

            consumer_number = st.text_input(
                "Consumer Number",
                value=bill_data.get("Consumer Number", "")
            )

            bill_date = st.text_input(
                "Bill Date",
                value=bill_data.get("Bill Date", "")
            )

        with col2:

            due_date = st.text_input(
                "Due Date",
                value=bill_data.get("Due Date", "")
            )

            units = st.text_input(
                "Units Consumed",
                value=bill_data.get("Units Consumed", "")
            )

            amount = st.text_input(
                "Total Amount (₹)",
                value=bill_data.get("Total Amount", "")
            )

        st.divider()

        st.subheader("Your Bill Summary")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Total Bill Amount", f"₹{amount}")

        with col2:
            st.metric("Units Consumed", units)

        st.write("**Bill Type:**", bill_type)
        st.write("**Consumer Number:**", consumer_number)
        st.write("**Bill Date:**", bill_date)
        st.write("**Due Date:**", due_date)

        with st.expander("View Original OCR Text"):

            st.text(st.session_state.raw_text)


# -----------------------------
# DASHBOARD PAGE
# -----------------------------

elif page == "Dashboard":

    st.header("📈 Your Household Dashboard")

    if st.session_state.bill_data:

        data = st.session_state.bill_data

        st.metric(
            "Latest Bill Amount",
            f"₹{data.get('Total Amount', 'Not found')}"
        )

        st.metric(
            "Units Consumed",
            data.get("Units Consumed", "Not found")
        )

    else:

        st.info(
            "Upload and analyze a bill first "
            "to see your dashboard."
        )


# -----------------------------
# INSIGHTS PAGE
# -----------------------------

elif page == "Insights":

    st.header("💡 Smart Saving Suggestions")

    if st.session_state.bill_data:

        st.write(
            "Your latest bill has been analyzed."
        )

        st.info(
            "More detailed expense insights, "
            "anomaly detection and saving suggestions "
            "will be added in the next development stage."
        )

    else:

        st.info(
            "Upload a bill first to generate insights."
        )
