import asyncio
from typing import Dict


class InMemoryTransport:
    """In-memory transport for agent-to-agent messaging.

    - Agents register with the transport which stores their inbox Queue.
    - send(sender, recipient, message) places (sender, message) into recipient's queue.
    """

    def __init__(self):
        # agent_name -> asyncio.Queue[(sender, message)]
        self.queues: Dict[str, asyncio.Queue] = {}

    def register(self, agent) -> None:
        """Register an agent. The transport uses the agent's `name` and `inbox` queue."""
        if agent.name in self.queues:
            raise ValueError(f"Agent '{agent.name}' already registered")
        self.queues[agent.name] = agent.inbox

    def unregister(self, agent_name: str) -> None:
        self.queues.pop(agent_name, None)

    async def send(self, sender: str, recipient: str, message) -> None:
        """Send a message from `sender` to `recipient`.

        Raises ValueError if recipient not registered.
        """
        if recipient not in self.queues:
            raise ValueError(f"Recipient '{recipient}' not registered")
        await self.queues[recipient].put((sender, message))
