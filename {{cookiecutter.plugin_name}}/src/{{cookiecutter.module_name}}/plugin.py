"""{{ cookiecutter.display_name }} plugin implementation."""

from flukebase_sdk import (
    BasePlugin,
    PluginMetadata,
    PluginType,
    PluginMaturity,
    ToolDefinition,
)


class {{ cookiecutter.module_name | replace('_', ' ') | title | replace(' ', '') }}Plugin(BasePlugin):
    """{{ cookiecutter.display_name }} plugin.

    {{ cookiecutter.description }}
    """

    def __init__(self):
        super().__init__()
        # Add any instance variables here

    def get_metadata(self) -> PluginMetadata:
        """Return plugin metadata."""
        return PluginMetadata(
            name="{{ cookiecutter.plugin_name }}",
            display_name="{{ cookiecutter.display_name }}",
            version="{{ cookiecutter.version }}",
            description="{{ cookiecutter.description }}",
            plugin_type=PluginType.TOOL,
            maturity=PluginMaturity.MVP,
            author="{{ cookiecutter.author }}",
            homepage="https://github.com/{{ cookiecutter.github_username }}/{{ cookiecutter.plugin_name }}",
            features={
                # List your plugin's features here
                "example_feature": True,
            },
        )

    def get_tools(self) -> list[ToolDefinition]:
        """Return list of tools provided by this plugin."""
        return [
            ToolDefinition(
                name="{{ cookiecutter.module_name }}_hello",
                description="Example tool that returns a greeting",
                input_schema={
                    "type": "object",
                    "properties": {
                        "name": {
                            "type": "string",
                            "description": "Name to greet",
                            "default": "World",
                        },
                    },
                },
                handler_method="handle_hello",
            ),
            # Add more tools here
        ]

    async def initialize(self, config: dict, services: dict) -> None:
        """Initialize the plugin with config and services.

        Args:
            config: Plugin-specific configuration
            services: Shared services (flukebase_client, env_manager, memory, etc.)
        """
        await super().initialize(config, services)
        # Add initialization logic here
        # Example: self.client = self.get_service("flukebase_client")

    async def handle_hello(self, args: dict) -> str:
        """Handle the hello tool.

        Args:
            args: Tool arguments (name)

        Returns:
            Greeting message
        """
        name = args.get("name", "World")
        return f"Hello, {name}! This is {{ cookiecutter.display_name }}."

    async def shutdown(self) -> None:
        """Clean up resources when plugin is unloaded."""
        await super().shutdown()
        # Add cleanup logic here
