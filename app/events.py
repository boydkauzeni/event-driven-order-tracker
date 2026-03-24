import time
from app.database import orders, subscribers
from app.webhook_sender import send_webhook
STATUSES=['pending','processing','shipped','delivered']
def simulate_order_progress(oid):
    for s in STATUSES:
        time.sleep(1); orders[oid]['status']=s; payload={'event':'order_status_updated','order_id':oid,'new_status':s}
        for u in subscribers: send_webhook(u,payload)