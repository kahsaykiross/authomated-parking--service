"""
Author: Kahsay Kiross Meresa
Project: Automated Parking Service (APS)
Description: Educational prototype implementing APS concepts with queuing theory,
optimization, control, and communication.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass

@dataclass
class MoveCommand:
    slot_code: str
    action: str  # "PARK" or "RETRIEVE"

class Controller(ABC):
    @abstractmethod
    def move(self, cmd: MoveCommand) -> bool:
        """Send a move command to lift/shuttle/turntable. Return True if accepted."""
        raise NotImplementedError
