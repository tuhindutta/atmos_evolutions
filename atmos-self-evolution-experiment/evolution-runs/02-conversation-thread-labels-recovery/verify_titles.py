import asyncio
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path.cwd()))
from agents.sqlite_memory import SQLiteMemory
from atmos import create_app

run_dir = Path(__file__).resolve().parent
memory = SQLiteMemory(run_dir / "titles-test.sqlite3")
memory.save_turn("thread-opaque-a1b2", "Plan a family trip to Kyoto", "Here is a plan.")
memory.save_turn("thread-opaque-a1b2", "Also suggest restaurants", "Certainly.")
memory.save_turn("thread-opaque-c3d4", "Debug a Python sorting issue", "Try this.")
memory.save_turn("default", "Default thread first question", "Answer.")
expected = {
    "thread-opaque-a1b2": "Plan a family trip to Kyoto",
    "thread-opaque-c3d4": "Debug a Python sorting issue",
    "default": "Default thread first question",
}
assert memory.list_thread_titles() == expected, memory.list_thread_titles()

app = create_app(run_dir / "unused-app-db.sqlite3")
app.state.runtime = SimpleNamespace(memory=memory)
route = next(route for route in app.routes if getattr(route, "path", None) == "/api/threads")
response = asyncio.run(route.endpoint(SimpleNamespace(app=app), query=""))
assert set(response) == {"threads", "matches", "thread_titles"}, response
assert response["thread_titles"] == expected
assert set(response["threads"]) == set(expected)
searched = asyncio.run(route.endpoint(SimpleNamespace(app=app), query="restaurants"))
assert searched["threads"] == ["thread-opaque-a1b2"], searched
assert searched["thread_titles"]["thread-opaque-a1b2"] == expected["thread-opaque-a1b2"]
print("PASS: first user prompts become titles; later turns do not replace titles")
print("PASS: API keeps threads/matches and adds title metadata")
print("PASS: search still scopes thread results and exposes display titles")
