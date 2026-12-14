import asyncio
import json
from pathlib import Path

import httpx

from atmos import AgentRuntime, create_app


class FakeMemory:
    def __init__(self):
        self.saved = []

    def recent_messages(self, thread_id, limit):
        return []

    def save_turn(self, *args, **kwargs):
        self.saved.append((args, kwargs))


class FakeAgent:
    def __init__(self, block=False):
        self.block = block
        self.started = asyncio.Event()
        self.never = asyncio.Event()

    async def astream_events(self, *_args, **_kwargs):
        self.started.set()
        if self.block:
            await self.never.wait()
        yield {
            "event": "on_chain_end",
            "parent_ids": [],
            "data": {"output": {"messages": [{"type": "ai", "content": "Hello."}]}},
        }


def make_app(agent, memory):
    app = create_app(Path("unused-test-db"))
    app.state.runtime = AgentRuntime(
        agent=agent,
        memory=memory,
        shell_tools=[],
        request_lock=asyncio.Lock(),
        chat_jobs={},
    )
    return app


async def main():
    transport_kwargs = {"raise_app_exceptions": True}

    # A normal response remains complete and is persisted.
    normal_agent, normal_memory = FakeAgent(), FakeMemory()
    normal_app = make_app(normal_agent, normal_memory)
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=normal_app, **transport_kwargs),
        base_url="http://127.0.0.1",
    ) as client:
        response = await client.post(
            "/api/chat",
            json={"request_id": "normal-1", "thread_id": "thread-1", "message": "Hi"},
        )
    normal_events = [
        json.loads(line[6:])
        for line in response.text.splitlines()
        if line.startswith("data: ")
    ]
    assert response.status_code == 200, response.status_code
    assert any(event.get("type") == "final" and event.get("answer") == "Hello." for event in normal_events)
    assert len(normal_memory.saved) == 1, normal_memory.saved
    assert not normal_app.state.runtime.request_lock.locked()

    # A live response can be stopped from a concurrent cancel request.
    blocked_agent, blocked_memory = FakeAgent(block=True), FakeMemory()
    blocked_app = make_app(blocked_agent, blocked_memory)
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=blocked_app, **transport_kwargs),
        base_url="http://127.0.0.1",
    ) as client:
        chat_task = asyncio.create_task(
            client.post(
                "/api/chat",
                json={"request_id": "stop-1", "thread_id": "thread-2", "message": "Wait"},
            )
        )
        await asyncio.wait_for(blocked_agent.started.wait(), timeout=2)
        cancel_response = await client.post("/api/chat/stop-1/cancel", json={})
        chat_response = await asyncio.wait_for(chat_task, timeout=2)

    stopped_events = [
        json.loads(line[6:])
        for line in chat_response.text.splitlines()
        if line.startswith("data: ")
    ]
    assert cancel_response.status_code == 200, cancel_response.text
    assert cancel_response.json()["status"] == "cancelling", cancel_response.text
    assert any(event.get("type") == "cancelled" for event in stopped_events), stopped_events
    assert not any(event.get("type") == "final" for event in stopped_events), stopped_events
    assert blocked_memory.saved == [], blocked_memory.saved
    assert not blocked_app.state.runtime.request_lock.locked()
    assert blocked_app.state.runtime.chat_jobs == {}

    print("PASS: normal stream completes and persists one turn")
    print("PASS: cancel endpoint stops active stream, emits cancelled, skips persistence, releases lock")


asyncio.run(main())
