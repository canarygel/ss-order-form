import streamlit as st
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime

# Google Sheets setup
SCOPE = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

CREDS = Credentials.from_service_account_file("service_account.json", scopes=SCOPE)
CLIENT = gspread.authorize(CREDS)

# Replace with your Google Sheet ID
SPREADSHEET_ID = "YOUR_SPREADSHEET_ID_HERE"

sh = CLIENT.open_by_key(SPREADSHEET_ID)
worksheet = sh.sheet1  # first sheet

def save_to_sheet(order):
    worksheet.append_row(list(order.values()))

st.title("Order Form")

with st.form("order_form"):
    delivery_date = st.date_input("Delivery Date")
    contact_person = st.text_input("Contact Person")
    contact_number = st.text_input("Contact Number")
    email = st.text_input("Email")

    address_line_1 = st.text_input("Address Line 1")
    address_line_2 = st.text_input("Address Line 2")
    suburb = st.text_input("Suburb")
    state = st.selectbox("State", ["NSW", "VIC", "QLD", "SA", "WA", "TAS", "ACT", "NT"])
    postcode = st.text_input("Postcode")

    order_product = st.text_area("Order / Product Details")
    special_requests = st.text_area("Special Requests")
    payment = st.selectbox(
        "Payment Method",
        ["Cash on Delivery", "Bank Transfer", "Credit Card", "PayPal"]
    )

    submitted = st.form_submit_button("Submit Order")

if submitted:
    order_data = {
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Delivery Date": str(delivery_date),
        "Contact Person": contact_person,
        "Contact Number": contact_number,
        "Email": email,
        "Address Line 1": address_line_1,
        "Address Line 2": address_line_2,
        "Suburb": suburb,
        "State": state,
        "Postcode": postcode,
        "Order/Product": order_product,
        "Special Requests": special_requests,
        "Payment Method": payment
    }

    save_to_sheet(order_data)
    st.success("Order saved to Google Sheets successfully!")
    st.write("### Saved Information")
    st.write(order_data)
