

from django.conf import settings
import requests
import json

def send_whatsapp_message(phone_number, text_message=None):
    """
    Send a WhatsApp message via Meta API.
    First tries a text message if provided, then falls back to a template message.
    Logs all API responses in the terminal.
    """

    token = settings.WHATSAPP_API_TOKEN
    phone_number_id = settings.WHATSAPP_PHONE_NUMBER_ID
    url = f"https://graph.facebook.com/v22.0/{phone_number_id}/messages"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # --- Step 1: Attempt text message ---
    if text_message:
        payload = {
            "messaging_product": "whatsapp",
            "to": phone_number,
            "type": "text",
            "text": {"body": text_message}
        }

        try:
            response = requests.post(url, json=payload, headers=headers, timeout=10)
            print("\n--- TEXT MESSAGE ATTEMPT ---")
            print("Payload sent:", json.dumps(payload, indent=2))
            print("Status Code:", response.status_code)
            try:
                print("Response JSON:", json.dumps(response.json(), indent=2))
            except Exception:
                print("Raw Response:", response.text)

            if response.status_code == 200:
                print("✅ Text message sent successfully!")
                return response.json()
            else:
                print("⚠️ Text message failed, falling back to template…")

        except requests.RequestException as e:
            print("❌ Text message request failed:", e)
            print("Falling back to template…")

    # --- Step 2: Attempt template message ---
    payload = {
        "messaging_product": "whatsapp",
        "to": phone_number,
        "type": "template",
        "template": {
            "name": "hello_world",
            "language": {"code": "en_US"}
        }
    }

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        print("\n--- TEMPLATE MESSAGE ATTEMPT ---")
        print("Payload sent:", json.dumps(payload, indent=2))
        print("Status Code:", response.status_code)
        try:
            print("Response JSON:", json.dumps(response.json(), indent=2))
        except Exception:
            print("Raw Response:", response.text)

        response.raise_for_status()
        print("✅ Template message sent successfully!")
        return response.json()

    except requests.RequestException as e:
        print("❌ Template message request failed:", e)
        return None

