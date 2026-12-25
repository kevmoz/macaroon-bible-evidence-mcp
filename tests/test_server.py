from macaroon_bible_evidence_mcp import server


EXPECTED_TOOLS = (
    "faith_scripture_lookup",
    "faith_passage_context_preview",
    "faith_passage_compare_preview",
    "faith_cross_references_preview",
    "faith_scripture_search_preview",
    "faith_topic_guide_preview",
    "faith_services_list",
    "faith_services_search",
    "faith_service_detail",
    "faith_service_evidence",
    "faith_service_page",
)


def test_tool_contract_is_complete_and_read_only():
    tools = server.get_tool_definitions()
    assert tuple(tool["name"] for tool in tools) == EXPECTED_TOOLS
    assert set(server._PATHS) == set(EXPECTED_TOOLS)

    for tool in tools:
        assert tool["inputSchema"]["type"] == "object"
        assert tool["inputSchema"]["additionalProperties"] is False
        assert tool["outputSchema"]["type"] == "object"
        assert tool["annotations"] == {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": False,
        }


def test_tool_definitions_do_not_expose_execution_or_payment_tools():
    names = {tool["name"] for tool in server.get_tool_definitions()}
    assert not any(word in name for name in names for word in ("wallet", "pay", "execute", "write"))


def test_argument_validation_rejects_extra_fields_and_invalid_service_ids():
    assert not server._valid_arguments("faith_services_list", {"execute": True})
    assert not server._valid_arguments(
        "faith_service_detail", {"service_id": "unrelated-service-v1"}
    )
    assert server._valid_arguments(
        "faith_service_detail", {"service_id": "christian-scripture-passage-context-v1"}
    )


def test_scripture_lookup_is_limited_to_five_verses():
    args = {
        "source_id": "bsb",
        "book_id": "GEN",
        "chapter": 1,
        "verse_start": 1,
        "verse_end": 5,
    }
    assert server._valid_arguments("faith_scripture_lookup", args)
    args["verse_end"] = 6
    assert not server._valid_arguments("faith_scripture_lookup", args)


async def test_invalid_tool_call_does_not_contact_upstream(monkeypatch):
    async def unexpected_post(*args, **kwargs):
        raise AssertionError("invalid input must not reach an upstream API")

    monkeypatch.setattr(server._client, "post", unexpected_post)
    result = await server.call_tool("faith_services_search", {"query": "", "limit": 2})
    assert result["isError"] is True
    assert result["content"][0]["text"] == "invalid faith request"
