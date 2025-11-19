# Streamlit Order Form

This is a Streamlit app for submitting orders and automatically saving them to a Google Sheet.

## Setup Instructions

1. Install dependencies:
```
pip install -r requirements.txt
```

2. Add your Google Service Account JSON file as `service_account.json`.

3. Update `SPREADSHEET_ID` in `order_form.py` with your Google Sheet ID.

4. Run the app:
```
streamlit run order_form.py
```
