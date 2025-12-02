from faststream import FastStream

from src.fast_stream.broker import broker
from src.fast_stream.task import router

app = FastStream(
    broker,
)

broker.include_router(router)
