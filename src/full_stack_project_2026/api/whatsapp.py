"""WhatsApp API integration module."""

import requests
from ..config import settings


def send_hello_world_message():
    """Send the mandatory Meta 'hello_world' welcome template to verified phone."""
    url = f"https://graph.facebook.com/v20.0/{settings.phone_number_id}/messages"

    headers = {
        "Authorization": f"Bearer {settings.access_token}",
        "Content-Type": "application/json"
    }

    # The mandatory Meta "hello_world" welcome template
    # payload = {
    #     "messaging_product": "whatsapp",
    #     "to": settings.my_personal_phone,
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
        "to": settings.my_personal_phone,
        "type": "text",
        "text": {
            "body": "Hello Nui, This is a second test message from the WhatsApp API. Hope you are doing well!"
        }
    }

    response = requests.post(url, headers=headers, json=payload)

    if response.status_code == 200:
        print("Success! Check your physical phone's WhatsApp app.")
        print(response.json())
    else:
        print(f"Error {response.status_code}: {response.text}")

    return response


if __name__ == "__main__":
    send_hello_world_message()