import typing

import strawberry

from .user_types import EntityEvent


@strawberry.type
class Query:
    @strawberry.field
    def hello(self) -> str:
        return "Hola mundo"


@strawberry.type
class Mutation:
    @strawberry.mutation
    async def update_entity(self, id: int, new_name: str) -> str:
        # ... lógica de actualización ...
        from .main import broadcast  # Importación local para evitar círculo

        await broadcast.publish(
            channel="ENTITY_EVENTS",
            message={"operation": "UPDATE", "entity_id": id, "data": new_name},
        )
        return f"Entidad {id} actualizada"


@strawberry.type
class Subscription:
    @strawberry.subscription
    async def watch_entities(self) -> typing.AsyncGenerator[EntityEvent, None]:
        from .main import broadcast

        async with broadcast.subscribe(channel="ENTITY_EVENTS") as subscriber:
            async for event in subscriber:
                # Convertimos el mensaje del broadcast al tipo EntityEvent
                yield EntityEvent(
                    operation=event.message["operation"],
                    entity_id=event.message["entity_id"],
                    data=event.message.get("data"),
                )


schema = strawberry.Schema(query=Query, mutation=Mutation, subscription=Subscription)
