from dataclasses import dataclass
from uuid import uuid4
from datetime import datetime


@dataclass(frozen=True)
class PlayerData:
    first_name: str
    last_name: str
    age: int


VALIDATION_PLAYER = PlayerData("Test", "Validation", 25)


def unique_player() -> PlayerData:
    """Generate a unique player with timestamp-based last name to avoid conflicts."""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    suffix = uuid4().hex[:8]
    return PlayerData("Test", f"Player_{timestamp}_{suffix}", 25)