from dataclasses import dataclass
from uuid import uuid4


@dataclass(frozen=True)
class PlayerData:
    first_name: str
    last_name: str
    age: int


VALIDATION_PLAYER = PlayerData("Test", "Validation", 25)


def unique_player() -> PlayerData:
    suffix = uuid4().hex[:8]
    return PlayerData("Test", f"Player{suffix}", 25)