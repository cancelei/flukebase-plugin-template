"""Tests for {{ cookiecutter.display_name }} plugin."""

import pytest
from {{ cookiecutter.module_name }} import {{ cookiecutter.module_name | replace('_', ' ') | title | replace(' ', '') }}Plugin
from flukebase_sdk import PluginMaturity, PluginType


@pytest.fixture
def plugin():
    """Create a plugin instance for testing."""
    return {{ cookiecutter.module_name | replace('_', ' ') | title | replace(' ', '') }}Plugin()


def test_metadata(plugin):
    """Test that plugin metadata is correct."""
    metadata = plugin.get_metadata()
    assert metadata.name == "{{ cookiecutter.plugin_name }}"
    assert metadata.display_name == "{{ cookiecutter.display_name }}"
    assert metadata.version == "{{ cookiecutter.version }}"
    assert metadata.plugin_type == PluginType.TOOL
    assert metadata.maturity == PluginMaturity.MVP


def test_tools(plugin):
    """Test that plugin provides expected tools."""
    tools = plugin.get_tools()
    assert len(tools) >= 1
    tool_names = [t.name for t in tools]
    assert "{{ cookiecutter.module_name }}_hello" in tool_names


@pytest.mark.asyncio
async def test_initialization(plugin):
    """Test plugin initialization."""
    assert not plugin.is_initialized
    await plugin.initialize({}, {})
    assert plugin.is_initialized


@pytest.mark.asyncio
async def test_hello_handler(plugin):
    """Test the hello handler."""
    result = await plugin.handle_hello({"name": "Test"})
    assert "Hello, Test!" in result


@pytest.mark.asyncio
async def test_hello_handler_default(plugin):
    """Test the hello handler with default name."""
    result = await plugin.handle_hello({})
    assert "Hello, World!" in result


@pytest.mark.asyncio
async def test_service_access(plugin):
    """Test service access after initialization."""
    services = {"memory": "mock_memory_service"}
    await plugin.initialize({}, services)
    assert plugin.get_service("memory") == "mock_memory_service"
    assert plugin.get_service("nonexistent") is None


@pytest.mark.asyncio
async def test_config_access(plugin):
    """Test config value access after initialization."""
    config = {"api_key": "test123"}
    await plugin.initialize(config, {})
    assert plugin.get_config_value("api_key") == "test123"
    assert plugin.get_config_value("missing", "default") == "default"


@pytest.mark.asyncio
async def test_shutdown(plugin):
    """Test plugin shutdown."""
    await plugin.initialize({}, {})
    assert plugin.is_initialized
    await plugin.shutdown()
    assert not plugin.is_initialized
