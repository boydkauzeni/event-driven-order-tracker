from fastapi import FastAPI, Request
app=FastAPI()
@app.post('/webhook')
async def r(request:Request): data=await request.json(); print('Webhook:',data); return{'ok':True}