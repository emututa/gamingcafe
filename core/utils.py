

import requests
from django.conf import settings

def smart_plug_switch(plug_id: str, on: bool):
    """
    Sends an HTTP request to the smart plug controller to turn ON/OFF.
    You must adapt SMART_PLUG_API_BASE to your controller's API.
    Expects endpoints like: <BASE>/plugs/<plug_id>/on or /off (example).
    """
    base = getattr(settings, "SMART_PLUG_API_BASE", "").rstrip("/")
    if not base:
        return False

    action = "on" if on else "off"
    url = f"{base}/plugs/{plug_id}/{action}"
    resp = requests.post(url, timeout=getattr(settings, "SMART_PLUG_API_TIMEOUT", 5))
    resp.raise_for_status()
    return True
