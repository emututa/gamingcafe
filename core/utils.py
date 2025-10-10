


# # core/utils.py
# import requests
# import json
# from django.conf import settings
# from django.contrib.auth import get_user_model
# from django.core.mail import send_mail

# User = get_user_model()


# # -------------------- Smart Plug Utilities -------------------- #
# def smart_plug_switch(plug_id: str, on: bool) -> bool:
#     """
#     Sends an HTTP request to the smart plug controller to turn ON/OFF.
#     Notifies all approved admins via Telegram if the plug is turned OFF.
#     """
#     base = getattr(settings, "SMART_PLUG_API_BASE", "").rstrip("/")
#     timeout = getattr(settings, "SMART_PLUG_API_TIMEOUT", 5)

#     if not base:
#         print("⚠️ SMART_PLUG_API_BASE not configured in settings.")
#         return False

#     action = "on" if on else "off"
#     url = f"{base}/plugs/{plug_id}/{action}"

#     try:
#         resp = requests.post(url, timeout=timeout)
#         resp.raise_for_status()
#     except requests.exceptions.RequestException as e:
#         print(f"❌ Failed to switch plug {plug_id} {action}: {e}")
#         return False

#     # If plug turned OFF, notify all approved admins
#     if not on:
#         notify_admins_smartplug_off(plug_id)

#     return True


# def notify_admins_smartplug_off(plug_id: str):
#     """
#     Sends Telegram notification to all approved admins when a smart plug is turned OFF.
#     """
#     admins = User.objects.filter(is_approved=True)

#     if not admins:
#         print("⚠️ No approved admins found to notify.")
#         return

#     for admin in admins:
#         # Each admin can optionally have their own telegram_chat_id field
#         chat_id = getattr(admin, "telegram_chat_id", None) or getattr(settings, "TELEGRAM_CHAT_ID", None)
#         if not chat_id:
#             print(f"⚠️ No Telegram chat ID for admin {admin.username}, skipping.")
#             continue

#         message = f"⚡ Smart Plug {plug_id} Turned OFF. Please check immediately."
#         send_telegram_notification(message, chat_id=chat_id)


# # -------------------- Telegram Notification Utilities -------------------- #
# def send_telegram_notification(message, chat_id=None):
#     """
#     Sends a Telegram message to a specified chat.
#     If chat_id is not provided, uses the default TELEGRAM_CHAT_ID from settings.
#     """
#     chat_id = chat_id or getattr(settings, "TELEGRAM_CHAT_ID", None)
#     token = getattr(settings, "TELEGRAM_BOT_TOKEN", None)

#     if not chat_id or not token:
#         print("⚠️ Telegram bot token or chat ID not configured.")
#         return

#     url = f"https://api.telegram.org/bot{token}/sendMessage"
#     payload = {"chat_id": chat_id, "text": message}

#     try:
#         response = requests.post(url, json=payload)
#         response.raise_for_status()
#         print(f"✅ Telegram message sent to chat ID {chat_id}")
#     except requests.RequestException as e:
#         print(f"⚠️ Failed to send Telegram message: {e}")


# # -------------------- User Email Utilities -------------------- #
# def send_welcome_email(user):
#     """
#     Sends a welcome email to a newly approved user.
#     """
#     subject = "Welcome to SmartPlug Alerts 🚀"
#     message = f"""
# Hello {user.username},

# You have been approved to receive SmartPlug notifications.
# From now on, you will get alerts whenever important events happen.

# - SmartPlug System
# """
#     from_email = getattr(settings, "MAILERSEND_DEFAULT_FROM_EMAIL", "")
#     recipient_list = [user.email]

#     if not from_email or not user.email:
#         print(f"⚠️ Cannot send welcome email: sender or recipient missing.")
#         return

#     try:
#         send_mail(subject, message, from_email, recipient_list)
#         print(f"✅ Welcome email sent to {user.email}")
#     except Exception as e:
#         print(f"❌ Failed to send welcome email to {user.email}: {e}")





# core/utils.py
import requests
import json
import threading
import time
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from core.models import GameSession, PlugSettings

User = get_user_model()


# -------------------- Smart Plug Utilities -------------------- #
def smart_plug_switch(plug_id: str, on: bool) -> bool:
    """
    Sends an HTTP request to the smart plug controller to turn ON/OFF.
    Notifies all approved admins via Telegram if the plug is turned OFF.
    """
    base = getattr(settings, "SMART_PLUG_API_BASE", "").rstrip("/")
    timeout = getattr(settings, "SMART_PLUG_API_TIMEOUT", 5)

    if not base:
        print("⚠️ SMART_PLUG_API_BASE not configured in settings.")
        return False

    action = "on" if on else "off"
    url = f"{base}/plugs/{plug_id}/{action}"

    try:
        resp = requests.post(url, timeout=timeout)
        resp.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to switch plug {plug_id} {action}: {e}")
        return False

    # If plug turned OFF, notify all approved admins
    if not on:
        notify_admins_smartplug_off(plug_id)

    return True


def notify_admins_smartplug_off(plug_id: str):
    """
    Sends Telegram notification to all approved admins when a smart plug is turned OFF.
    """
    admins = User.objects.filter(is_approved=True)

    if not admins:
        print("⚠️ No approved admins found to notify.")
        return

    for admin in admins:
        chat_id = getattr(admin, "telegram_chat_id", None) or getattr(settings, "TELEGRAM_CHAT_ID", None)
        if not chat_id:
            print(f"⚠️ No Telegram chat ID for admin {admin.username}, skipping.")
            continue

        message = f"⚡ Smart Plug {plug_id} Turned OFF. Please check immediately."
        send_telegram_notification(message, chat_id=chat_id)


# -------------------- Telegram Notification Utilities -------------------- #
def send_telegram_notification(message, chat_id=None):
    """
    Sends a Telegram message to a specified chat.
    If chat_id is not provided, uses the default TELEGRAM_CHAT_ID from settings.
    """
    chat_id = chat_id or getattr(settings, "TELEGRAM_CHAT_ID", None)
    token = getattr(settings, "TELEGRAM_BOT_TOKEN", None)

    if not chat_id or not token:
        print("⚠️ Telegram bot token or chat ID not configured.")
        return

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {"chat_id": chat_id, "text": message}

    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        print(f"✅ Telegram message sent to chat ID {chat_id}")
    except requests.RequestException as e:
        print(f"⚠️ Failed to send Telegram message: {e}")


# -------------------- User Email Utilities -------------------- #
def send_welcome_email(user):
    """
    Sends a welcome email to a newly approved user.
    """
    subject = "Welcome to Showtime Alerts "
    message = f"""
Hello {user.username},

You have been approved to receive Showtime notifications.
From now on, you will get alerts whenever important events happen.

- @Gamingcafe System
"""
    from_email = getattr(settings, "MAILERSEND_DEFAULT_FROM_EMAIL", "")
    recipient_list = [user.email]

    if not from_email or not user.email:
        print(f"⚠️ Cannot send welcome email: sender or recipient missing.")
        return

    try:
        send_mail(subject, message, from_email, recipient_list)
        print(f"✅ Welcome email sent to {user.email}")
    except Exception as e:
        print(f"❌ Failed to send welcome email to {user.email}: {e}")


# -------------------- Game Session Timer Utilities -------------------- #
def start_game_session_thread(session_id, console_name, duration_minutes):
    """
    Handles alerts and automatic plug shutdown for a game session.
    Thread exits if session is ended manually.
    """
    def session_thread():
        try:
            session = GameSession.objects.get(id=session_id)
            plug = PlugSettings.objects.first()
            if not plug:
                send_telegram_notification(f"❌ Console {console_name} plug not configured.")
                return

            # 1️⃣ Alert at configured duration
            time.sleep(duration_minutes * 60)
            session.refresh_from_db()
            if not session.active:
                return
            send_telegram_notification(f"⚠️ {console_name}: Game reached {duration_minutes} mins. Staff take action!")

            # 2️⃣ Final warning (1 minute later)
            time.sleep(60)
            session.refresh_from_db()
            if not session.active:
                return
            send_telegram_notification(f"⚠️ {console_name}: Final warning! Game almost over.")

            # 3️⃣ Automatic shutdown (1 minute later)
            time.sleep(60)
            session.refresh_from_db()
            if not session.active:
                return
            try:
                smart_plug_switch(plug.device_id, on=False)
            except Exception as e:
                send_telegram_notification(f"⚠️ Failed to turn off plug for {console_name}: {str(e)}")
            send_telegram_notification(f"⏹️ {console_name}: Game ended. Plug turned off automatically.")

        except GameSession.DoesNotExist:
            print(f"⚠️ GameSession {session_id} no longer exists.")

    threading.Thread(target=session_thread, daemon=True).start()
