import requests
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# 1. Paste your exact credentials from the Meta Dashboard here
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")
MY_PERSONAL_PHONE = os.getenv("MY_PERSONAL_PHONE") # Format: CountryCode + Number (e.g., 14155552671)

url = f"https://graph.facebook.com/v25.0/{PHONE_NUMBER_ID}/messages"

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Content-Type": "application/json"
}

# The mandatory Meta "hello_world" welcome template for testing the first message that requires a response from the user before you can send any other messages in 24 hours window.
# payload = {
#     "messaging_product": "whatsapp",
#     "to": MY_PERSONAL_PHONE,
#     "type": "template",
#     "template": {
#         "name": "hello_world",
#         "language": {
#             "code": "en_US"
#         }
#     }
# }
payload = {
    "messaging_product": "whatsapp",
    "to": MY_PERSONAL_PHONE,
    "type": "text",
    "text": {
        "body": "Hello User, This is a second test message from the WhatsApp API. Hope you are doing well!"
    }
}

response = requests.post(url, headers=headers, json=payload)

if response.status_code == 200:
    print("Success! Check your physical phone's WhatsApp app.")
    print(response.json())
else:
    print(f"Error {response.status_code}: {response.text}")