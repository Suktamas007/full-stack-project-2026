"""WhatsApp API integration module."""

import requests
from ..config import settings


def send_hello_world_message():
    """Send the mandatory Meta 'hello_world' welcome template to verified phone."""
    url = f"https://graph.facebook.com/v20.0/{settings.whatsapp_phone_number_id}/messages"

    headers = {
        "Authorization": f"Bearer {settings.whatsapp_access_token}",
        "Content-Type": "application/json"
    }

    # The mandatory Meta "hello_world" welcome template for testing the first message that requires a response from the user before you can send any other messages in 24 hours window.
    payload = {
        "messaging_product": "whatsapp",
        "to": settings.my_personal_phone,
        "type": "template",
        "template": {
            "name": "hello_world",
            "language": {
                "code": "en_US"
            }
        }
    }
    
    # The following payload is for sending a text message after the user has responded to the "hello_world" template.
    # payload = {
    #     "messaging_product": "whatsapp",
    #     "to": settings.my_personal_phone,
    #     "type": "text",
    #     "text": {
    #         "body": "Hello Nui, This is a second test message from the WhatsApp API. Hope you are doing well!"
    #     }
    # }

    response = requests.post(url, headers=headers, json=payload)

    if response.status_code == 200:
        print("Success! Check your physical phone's WhatsApp app.")
        print(response.json())
    else:
        print(f"Error {response.status_code}: {response.text}")

    return response

def receive_message():
    """Receive messages from WhatsApp."""
    # This function is a placeholder for receiving messages.
    # In a real application, you would set up a webhook to receive incoming messages.
    pass

def main():
    """Main function to send the hello world message."""
    send_hello_world_message()

if __name__ == "__main__":
    main()