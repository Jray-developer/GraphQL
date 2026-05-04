from broadcaster import Broadcast
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

from app.graphql.schema import schema

broadcast = Broadcast("memory://")
app = FastAPI()

# 1. Agregamos el router de GraphQL a FastAPI
graphql_app = GraphQLRouter(
    schema, subscription_protocols=["graphql-ws", "graphql-transport-ws"]
)
app.include_router(graphql_app, prefix="/graphql")


@app.on_event("startup")
async def startup():
    await broadcast.connect()


@app.on_event("shutdown")
async def shutdown():
    await broadcast.disconnect()


# Endpoint de Swagger (image_6c93b1.png)
@app.post("/items/{item_id}")
async def create_item_http(item_id: int, name: str):
    await broadcast.publish(
        channel="ENTITY_EVENTS",
        message={"operation": "CREATE", "entity_id": item_id, "data": name},
    )
    return {"status": "created"}


# Agrega los otros para tu tarea:
@app.put("/items/{item_id}")
async def update_item_http(item_id: int, name: str):
    await broadcast.publish(
        channel="ENTITY_EVENTS",
        message={"operation": "UPDATE", "entity_id": item_id, "data": name},
    )
    return {"status": "updated"}


@app.delete("/items/{item_id}")
async def delete_item_http(item_id: int):
    await broadcast.publish(
        channel="ENTITY_EVENTS",
        message={"operation": "DELETE", "entity_id": item_id, "data": "Deleted"},
    )
    return {"status": "deleted"}
