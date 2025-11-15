"""Simple agent-to-agent (A2A) messaging package.

This package provides a minimal asynchronous Agent and an InMemoryTransport
for local agent-to-agent communication. It's intended as a template you can
extend with network transports (TCP/WebSocket) or message brokers.
"""

__all__ = ["agent", "transport"]
