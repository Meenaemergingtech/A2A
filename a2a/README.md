# Agent-to-Agent (A2A) Messaging Template

This small template demonstrates how to create asynchronous agents and establish agent-to-agent (A2A) communication using an in-memory transport. It's a minimal starting point you can extend with network transports (TCP, WebSocket) or brokers (Redis, NATS, Kafka).

Files created:
- `agent_a2a/agent.py` — Agent base class with async receive loop and message handlers.
- `agent_a2a/transport.py` — `InMemoryTransport` which stores per-agent asyncio queues.
- `examples/run_demo.py` — Small demo showing a greet/reply exchange between `alice` and `bob`.
- `tests/test_agent_a2a.py` — Unit test (unittest + asyncio) verifying message flow.

How to run the demo
-------------------

Run the demo with Python 3.8+:

```powershell
python .\examples\run_demo.py
```

Run tests:

```powershell
python -m unittest discover -v
```

Extending
---------
- Replace or add a transport implementing the same `register(agent)` and `send(sender, recipient, message)` interface. For networked A2A, implement a TCP/WebSocket transport with serialization.
- Add message persistence, authentication, and delivery guarantees as needed.
