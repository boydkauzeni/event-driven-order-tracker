from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
from app.database import orders, subscribers
from app.events import simulate_order_progress
from uuid import uuid4

app=FastAPI()
class OrderRequest(BaseModel): customer_name:str; product:str
class WebhookRequest(BaseModel): url:str
@app.post('/orders')
def create(request:OrderRequest,background_tasks:BackgroundTasks):
    oid=str(uuid4()); orders[oid]={ 'order_id':oid,'customer_name':request.customer_name,'product':request.product,'status':'pending'}
    background_tasks.add_task(simulate_order_progress,oid); return{'order_id':oid}
@app.post('/subscribe')
def sub(r:WebhookRequest): subscribers.add(r.url); return{'url':r.url}
@app.get('/orders/{oid}')
def get(oid:str): return orders.get(oid,{'error':'not found'})