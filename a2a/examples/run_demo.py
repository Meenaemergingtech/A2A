"""Simple demo that starts two agents (alice, bob) and performs an exchange."""
import asyncio

from agent_a2a.transport import InMemoryTransport
from agent_a2a.agent import Agent


async def main():
    transport = InMemoryTransport()
    alice = Agent('alice', transport)
    bob = Agent('bob', transport)

    async def bob_on_greet(frm, msg):
        print(f"[bob] got greet from {frm}: {msg}")
        # reply
        await bob.send(frm, {'type': 'reply', 'text': 'hi back'})

    async def alice_on_reply(frm, msg):
        print(f"[alice] got reply from {frm}: {msg}")
        # stop both loops after reply
        alice.stop()
        bob.stop()

    bob.on('greet', bob_on_greet)
    alice.on('reply', alice_on_reply)

    # start receive loops
    t1 = asyncio.create_task(alice.receive_loop())
    t2 = asyncio.create_task(bob.receive_loop())

    # alice greets bob
    await alice.send('bob', {'type': 'greet', 'text': 'hello bob'})

    # wait until both stop or timeout
    try:
        await asyncio.wait_for(asyncio.gather(t1, t2), timeout=5.0)
    except asyncio.TimeoutError:
        # tasks didn't finish - cancel
        t1.cancel()
        t2.cancel()

if __name__ == '__main__':
    asyncio.run(main())
