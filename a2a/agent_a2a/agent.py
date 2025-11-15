import asyncio
from typing import Callable, Dict, Any, Coroutine


class Agent:
    """Minimal asynchronous Agent base class.

    Usage:
      transport = InMemoryTransport()
      a = Agent('alice', transport)
      b = Agent('bob', transport)

      async def on_greet(frm, msg):
          print('got', frm, msg)

      a.on('greet', on_greet)
      asyncio.create_task(a.receive_loop())
"""

    def __init__(self, name: str, transport) -> None:
        self.name = name
        self.transport = transport
        self.inbox: asyncio.Queue = asyncio.Queue()
        # mapping from message type -> coroutine handler(frm, message)
        self.handlers: Dict[str, Callable[[str, Any], Coroutine]] = {}
        self._running = False
        # register with transport
        self.transport.register(self)

    async def send(self, to: str, message: Any) -> None:
        """Send a message to another agent via the transport."""
        await self.transport.send(self.name, to, message)

    def on(self, msg_type: str, coro: Callable[[str, Any], Coroutine]) -> None:
        """Register a coroutine handler for a message `type` field."""
        self.handlers[msg_type] = coro

    async def receive_loop(self) -> None:
        """Run forever receiving messages and dispatching to handlers.

        Each incoming message is expected to be a mapping with a `type` key.
        If no handler is found, the default behavior is to print the message.
        """
        self._running = True
        try:
            while self._running:
                frm, message = await self.inbox.get()
                msg_type = None
                if isinstance(message, dict):
                    msg_type = message.get('type')

                handler = self.handlers.get(msg_type)
                if handler is not None:
                    await handler(frm, message)
                else:
                    # default fallback
                    print(f"[{self.name}] Received from {frm}: {message}")
        except asyncio.CancelledError:
            # allow graceful cancellation
            self._running = False

    def stop(self) -> None:
        self._running = False
