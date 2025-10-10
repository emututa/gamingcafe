

# core/test_whatsapp.py
import os
import sys
import django
import json

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Setup Django environment
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "gamingcafe.settings")
django.setup()

from core.whatsapp import send_whatsapp_message

# Replace with your actual phone number (including country code)
test_phone_number = "+263777187003"

# Message you want to send
message = "Hello! This is a test message from GamingCafe WhatsApp integration."

print(f"Sending test message to {test_phone_number}...")

# Send message
response = send_whatsapp_message(test_phone_number, message)

print("\n--- RAW API RESPONSE ---")
print(json.dumps(response, indent=2) if response else "No response received.")

# --- Detect common issues ---
if response:
    # Check if the number is in the sandbox
    contacts = response.get("contacts", [])
    if contacts:
        wa_id = contacts[0].get("wa_id")
        input_number = contacts[0].get("input")
        if wa_id == input_number:
            print("✅ Number recognized by WhatsApp Cloud API.")
        else:
            print("⚠️ Warning: Number might not be registered in the sandbox.")
    else:
        print("⚠️ Warning: No contacts returned; possible sandbox limitation or invalid number.")

    # Check for message errors
    messages = response.get("messages", [])
    if messages:
        print(f"✅ Message sent successfully! Message ID: {messages[0].get('id')}")
    else:
        errors = response.get("error")
        if errors:
            print("❌ API returned an error:")
            print(json.dumps(errors, indent=2))
        else:
            print("⚠️ Message not delivered; check sandbox or template settings.")
else:
    print("❌ Failed to send message. Check your token, phone number, and internet connection.")
