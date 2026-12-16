"""Tests for the shift-notes MCP server."""

def test_initialize(shift_notes_client):
    response = shift_notes_client.send("initialize", {"protocolVersion": "2025-06-12", "capabilities": {}})
    assert response["jsonrpc"] == "2.0"
    assert response["result"]["serverInfo"]["name"] == "shift-notes-server"
    assert "tools" in response["result"]["capabilities"]


def test_tools_list(shift_notes_client):
    response = shift_notes_client.send("tools/list")
    names = [tool["name"] for tool in response["result"]["tools"]]
    assert "read_shift_notes" in names
    assert "search_shift_notes" in names


def test_read_shift_notes(shift_notes_client):
    response = shift_notes_client.send("tools/call", {"name": "read_shift_notes", "arguments": {}})
    text = response["result"]["content"][0]["text"]
    assert "Med-Surg" in text
    assert "Room 312" in text


def test_search_shift_notes(shift_notes_client):
    response = shift_notes_client.send(
        "tools/call", {"name": "search_shift_notes", "arguments": {"keyword": "discharge"}}
    )
    text = response["result"]["content"][0]["text"]
    assert "discharge" in text.lower()
    assert "Discharge medications" in text or "discharge meds review" in text.lower()


def test_search_shift_notes_no_match(shift_notes_client):
    response = shift_notes_client.send(
        "tools/call", {"name": "search_shift_notes", "arguments": {"keyword": "zzzqwerty"}}
    )
    text = response["result"]["content"][0]["text"]
    assert "No notes matched" in text
