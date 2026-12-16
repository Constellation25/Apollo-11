from fastapi import FastAPI
app=FastAPI(title='Apollo-11')
@app.get('/api/health')
def h(): return {'status':'ok','node':'Apollo-11'}
