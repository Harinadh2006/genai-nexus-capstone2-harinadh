from types import SimpleNamespace

from agent.core import is_agent_allowed_tool


def make_tool(name, read_only, destructive):
    return SimpleNamespace(
        name=name,
        annotations=SimpleNamespace(
            read_only_hint=read_only,
            destructive_hint=destructive,
        ),
    )


def test_read_only_tools_are_allowed():
    tool = make_tool("get_incident", True, False)

    assert is_agent_allowed_tool(tool) is True


def test_safe_write_tools_are_allowed():
    allowed_tools = [
        "add_incident_note",
        "page",
        "request_approval",
    ]

    for name in allowed_tools:
        tool = make_tool(name, False, False)
        assert is_agent_allowed_tool(tool) is True


def test_guarded_incident_tools_are_allowed():
    allowed_tools = [
        "open_incident",
        "update_incident",
    ]

    for name in allowed_tools:
        tool = make_tool(name, False, True)
        assert is_agent_allowed_tool(tool) is True


def test_production_action_tools_require_destructive_annotations():
    production_tools = [
        "rollback_deployment",
        "restart_service",
        "scale_service",
    ]

    for name in production_tools:
        tool = make_tool(name, False, True)
        assert is_agent_allowed_tool(tool) is True

        # Production tools must not be allowed with incorrect annotations.
        unsafe_tool = make_tool(name, True, False)
        assert is_agent_allowed_tool(unsafe_tool) is False

        non_destructive_tool = make_tool(name, False, False)
        assert is_agent_allowed_tool(non_destructive_tool) is False




def test_tools_without_annotations_are_blocked():
    tool = SimpleNamespace(
        name="unknown_tool",
        annotations=None,
    )

    assert is_agent_allowed_tool(tool) is False