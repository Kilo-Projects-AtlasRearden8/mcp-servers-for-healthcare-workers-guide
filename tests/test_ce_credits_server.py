"""Tests for the CE credits MCP server."""

def test_initialize(ce_client):
    response = ce_client.send("initialize", {"protocolVersion": "2025-06-12", "capabilities": {}})
    assert response["result"]["serverInfo"]["name"] == "ce-credits-server"


def test_tools_list(ce_client):
    response = ce_client.send("tools/list")
    names = [tool["name"] for tool in response["result"]["tools"]]
    assert "list_ce_credits" in names
    assert "credits_due" in names


def test_list_ce_credits(ce_client):
    response = ce_client.send("tools/call", {"name": "list_ce_credits", "arguments": {}})
    text = response["result"]["content"][0]["text"]
    assert "Infection Control Refresh" in text
    assert "HealthCE" in text


def test_credits_due(ce_client):
    response = ce_client.send("tools/call", {"name": "credits_due", "arguments": {}})
    text = response["result"]["content"][0]["text"]
    assert "Domestic Violence Recognition" in text
    assert "Fall Prevention" in text
