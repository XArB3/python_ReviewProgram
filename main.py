from fastapi import FastAPI , Path

app=FastAPI()

@app.get('/')
def root():
    return {"hello world"}

@app.get("/test/{id}")
async def this_is(id:int):
    if id > 100:return {"dayu100"}
    else: return {"xiaoyu100"}

@app.get("/review/{id}")#我设想id作为每条记录的唯一认证，假设存在存储限制，上限是2000
async def print_review(id:int = Path(gt=0,le=2000)):
    return {id}

#我已经修改了分支从main到origin
