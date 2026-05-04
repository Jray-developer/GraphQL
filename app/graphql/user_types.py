from typing import Optional

import strawberry


@strawberry.type
class EntityEvent:
    operation: str
    entity_id: int
    data: Optional[str] = None
