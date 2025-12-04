from fastapi import FastAPI, HTTPException, Depends
from kafka_producer import KafkaProducer
from router import router

app = FastAPI()
producer = KafkaProducer()



@app.on_event("startup")
async def startup_event():
    await producer.start()

@app.on_event("shutdown")
async def shutdown_event():
    await producer.stop()

app.include_router(router)