# FlukeBase Plugin Template

A [Cookiecutter](https://cookiecutter.readthedocs.io/) template for creating FlukeBase plugins using the open-source `flukebase-sdk`.

## Quick Start

```bash
# Install cookiecutter if you haven't
pip install cookiecutter

# Create a new plugin from this template
cookiecutter gh:flukebase/flukebase-plugin-template
```

You'll be prompted for:

| Variable | Description | Example |
|----------|-------------|---------|
| `plugin_name` | Package name (PyPI) | `flukebase-my-plugin` |
| `module_name` | Python module name | `my_plugin` |
| `display_name` | Human-readable name | `My Plugin` |
| `description` | Brief description | `A plugin that does X` |
| `author` | Your name | `Jane Developer` |
| `author_email` | Your email | `jane@example.com` |
| `github_username` | GitHub username | `janedev` |
| `version` | Initial version | `0.1.0` |
| `category` | Plugin category | `integration` |

## What You Get

```
flukebase-my-plugin/
├── pyproject.toml              # Package config with entry point
├── src/my_plugin/
│   ├── __init__.py             # Package exports
│   └── plugin.py               # BasePlugin implementation
├── tests/
│   └── test_plugin.py          # Example tests
├── README.md                   # Documentation template
├── LICENSE                     # MIT license
└── .gitignore
```

## Development Workflow

### 1. Create Your Plugin

```bash
cookiecutter gh:flukebase/flukebase-plugin-template
cd flukebase-my-plugin
```

### 2. Install in Development Mode

```bash
pip install -e ".[dev]"
```

### 3. Implement Your Tools

Edit `src/my_plugin/plugin.py`:

```python
from flukebase_sdk import (
    BasePlugin,
    PluginMetadata,
    PluginType,
    PluginMaturity,
    ToolDefinition,
    ToolAnnotations,
)

class MyPlugin(BasePlugin):
    def get_metadata(self) -> PluginMetadata:
        return PluginMetadata(
            name="flukebase-my-plugin",
            display_name="My Plugin",
            version="1.0.0",
            description="Does something useful",
            plugin_type=PluginType.TOOL,
            maturity=PluginMaturity.MVP,
        )

    def get_tools(self) -> list[ToolDefinition]:
        return [
            ToolDefinition(
                name="my_plugin_do_thing",
                description="Does something useful",
                input_schema={
                    "type": "object",
                    "properties": {
                        "param": {"type": "string", "description": "A parameter"}
                    },
                    "required": ["param"],
                },
                handler_method="handle_do_thing",
            ),
        ]

    async def handle_do_thing(self, args: dict) -> str:
        param = args.get("param")
        # Your implementation here
        return f"Did the thing with {param}"
```

### 4. Test Your Plugin

```bash
# Run tests
pytest

# Test with FlukeBase Connect
# Add to ~/.flukebase-connect/config.toml:
# [plugins]
# enabled = ["flukebase-my-plugin"]

# Then reload
fb_reload
```

### 5. Publish to PyPI

```bash
# Build
python -m build

# Upload (requires PyPI account)
twine upload dist/*
```

### 6. Submit to Marketplace

1. Fork [flukebase_connect](https://github.com/flukebase/flukebase_connect)
2. Add your plugin to `flukebase_connect/marketplace/registry.json`:

```json
{
  "name": "flukebase-my-plugin",
  "display_name": "My Plugin",
  "description": "A plugin that does X",
  "version": "0.1.0",
  "author": "Jane Developer",
  "pypi_package": "flukebase-my-plugin",
  "repository": "https://github.com/janedev/flukebase-my-plugin",
  "category": "integration",
  "status": "pending"
}
```

3. Open a Pull Request

## Tool Naming Convention

Follow FlukeBase naming conventions (NAMING-008):

- Use a consistent prefix: `myplugin_*`
- Lowercase with underscores
- Be descriptive but concise

**Good examples:**
- `slack_send_message`
- `github_list_issues`
- `analytics_generate_report`

## Plugin Categories

| Category | PluginType Enum | Description |
|----------|-----------------|-------------|
| `ai_provider` | `PluginType.AI_PROVIDER` | AI service integrations |
| `integration` | `PluginType.INTEGRATION` | External service integrations (Slack, GitHub, etc.) |
| `tool` | `PluginType.TOOL` | General utility tools |

## Plugin Maturity Levels

| Maturity | PluginMaturity Enum | Description |
|----------|---------------------|-------------|
| `conceptual` | `PluginMaturity.CONCEPTUAL` | Idea phase, not fully functional |
| `mvp` | `PluginMaturity.MVP` | Basic functionality, limited testing |
| `beta` | `PluginMaturity.BETA` | Feature complete, testing in progress |
| `production` | `PluginMaturity.PRODUCTION` | Full featured, tested, stable |

## Available Services

Plugins can access these shared services via `self.get_service()`:

| Service | Description | Protocol |
|---------|-------------|----------|
| `flukebase_client` | FlukeBase API client | `FlukeBaseClientProtocol` |
| `env_manager` | Environment variable management | `EnvManagerProtocol` |
| `memory` | Persistent memory store | `MemoryStoreProtocol` |
| `wedo` | WeDo task manager | `WedoManagerProtocol` |
| `config` | Configuration access | `ConfigProtocol` |

Example with type hints:
```python
from flukebase_sdk import (
    BasePlugin,
    FlukeBaseClientProtocol,
    MemoryStoreProtocol,
)

class MyPlugin(BasePlugin):
    async def initialize(self, config: dict, services: dict) -> None:
        await super().initialize(config, services)
        # Type-safe service access
        self.client: FlukeBaseClientProtocol = self.get_service("flukebase_client")
        self.memory: MemoryStoreProtocol = self.get_service("memory")

    async def my_tool_handler(self, args: dict) -> str:
        # IDE provides autocomplete for protocol methods
        memories = await self.memory.recall("test query")
        return f"Found {len(memories)} memories"
```

## SDK Documentation

For full SDK documentation, see:
- [FlukeBase SDK on PyPI](https://pypi.org/project/flukebase-sdk/)
- [SDK GitHub Repository](https://github.com/flukebase/flukebase-sdk)

## License

MIT

## Links

- [FlukeBase SDK](https://github.com/flukebase/flukebase-sdk)
- [FlukeBase Connect](https://github.com/flukebase/flukebase_connect)
- [Marketplace Submission Guide](https://github.com/flukebase/flukebase_connect/blob/main/flukebase_connect/marketplace/SUBMISSION.md)
