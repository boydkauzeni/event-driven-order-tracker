import requests
def send_webhook(url,payload):
    try: requests.post(url,json=payload,timeout=2)
    except: pass