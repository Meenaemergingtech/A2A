import unittest
import asyncio
import sys
import os

# Ensure project root is on sys.path so the local package can be imported
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agent_a2a.transport import InMemoryTransport
from agent_a2a.agent import Agent


class AgentA2ATest(unittest.TestCase):
    def test_basic_a2a(self):
        async def main():
            transport = InMemoryTransport()
            alice = Agent('alice', transport)
            bob = Agent('bob', transport)

            bob_received = asyncio.Event()
            alice_received = asyncio.Event()

            async def bob_handler(frm, msg):
                if isinstance(msg, dict) and msg.get('type') == 'greet':
                    bob_received.set()
                    await bob.send(frm, {'type': 'reply', 'text': 'hello back'})

            async def alice_handler(frm, msg):
                if isinstance(msg, dict) and msg.get('type') == 'reply':
                    alice_received.set()

            bob.on('greet', bob_handler)
            alice.on('reply', alice_handler)

            # start loops
            t1 = asyncio.create_task(alice.receive_loop())
            t2 = asyncio.create_task(bob.receive_loop())

            await alice.send('bob', {'type': 'greet', 'text': 'hello bob'})

            # wait for events
            await asyncio.wait_for(bob_received.wait(), timeout=1.0)
            await asyncio.wait_for(alice_received.wait(), timeout=1.0)

            # stop loops
            alice.stop()
            bob.stop()
            t1.cancel()
            t2.cancel()

        asyncio.run(main())


if __name__ == '__main__':
    unittest.main()
