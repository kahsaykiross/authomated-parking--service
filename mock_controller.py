"""
Author: Kahsay Kiross Meresa
Project: Automated Parking Service (APS)
Description: Educational prototype implementing APS concepts with queuing theory,
optimization, control, and communication.
"""

from .controller import Controller, MoveCommand

class MockController(Controller):
    def move(self, cmd: MoveCommand) -> bool:
        print(f"[MOCK-HW] {cmd.action} at {cmd.slot_code}")
        return True
