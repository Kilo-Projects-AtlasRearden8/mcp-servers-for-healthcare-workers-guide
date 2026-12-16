"""Tests for the supply-list MCP server."""

def test_initialize(supply_client):
    response = supply_client.send("initialize", {"protocolVersion": "2025-06-12", "capabilities": {}})
    assert response["result"]["serverInfo"]["name"] == "supply-list-server"


def test_tools_list(supply_client):
    response = supply_client.send("tools/list")
    names = [tool["name"] for tool in response["result"]["tools"]]
    assert "list_supplies" in names
    assert "check_stock" in names


def test_list_supplies(supply_client):
    response = supply_client.send("tools/call", {"name": "list_supplies", "arguments": {}})
    text = response["result"]["content"][0]["text"]
    assert "Nitrile gloves" in text
    assert "Supply closet" in text


def test_check_stock_ok(supply_client):
    response = supply_client.send(
        "tools/call", {"name": "check_stock", "arguments": {"item_name": "Alcohol prep pads"}}
    )
    text = response["result"]["content"][0]["text"]
    assert "200" in text
    assert "OK" in text


def test_check_stock_low(supply_client):
    response = supply_client.send(
        "tools/call", {"name": "check_stock", "arguments": {"item_name": "Sharps container"}}
    )
    text = response["result"]["content"][0]["text"]
    assert "LOW" in text


def test_check_stock_not_found(supply_client):
    response = supply_client.send(
        "tools/call", {"name": "check_stock", "arguments": {"item_name": "nonexistent widget"}}
    )
    text = response["result"]["content"][0]["text"]
    assert "No supply item" in text
