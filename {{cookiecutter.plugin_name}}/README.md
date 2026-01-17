# {{ cookiecutter.display_name }}

{{ cookiecutter.description }}

## Installation

```bash
pip install {{ cookiecutter.plugin_name }}
```

## Configuration

After installation, enable the plugin in your FlukeBase Connect config:

```toml
# ~/.flukebase-connect/config.toml
[plugins]
enabled = ["{{ cookiecutter.plugin_name }}"]
```

Then restart FlukeBase Connect or use `fb_reload`.

## Usage

This plugin provides the following tools:

### `{{ cookiecutter.module_name }}_hello`

Example tool that returns a greeting.

**Parameters:**
- `name` (string, optional): Name to greet. Default: "World"

**Example:**
```
{{ cookiecutter.module_name }}_hello with name="Developer"
```

## Development

### Setup

```bash
# Clone the repository
git clone https://github.com/{{ cookiecutter.github_username }}/{{ cookiecutter.plugin_name }}.git
cd {{ cookiecutter.plugin_name }}

# Install in development mode
pip install -e ".[dev]"
```

### Testing

```bash
pytest
```

### Local Testing with FlukeBase Connect

1. Install in development mode: `pip install -e .`
2. Add to enabled plugins in config
3. Restart FlukeBase Connect

## Publishing to PyPI

1. Update version in `pyproject.toml`
2. Build: `python -m build`
3. Upload: `twine upload dist/*`

## Submitting to FlukeBase Marketplace

Once your plugin is published to PyPI:

1. Fork [flukebase_connect](https://github.com/flukebase/flukebase_connect)
2. Add your plugin to `flukebase_connect/marketplace/registry.json`
3. Open a Pull Request

See [SUBMISSION.md](https://github.com/flukebase/flukebase_connect/blob/main/flukebase_connect/marketplace/SUBMISSION.md) for details.

## License

MIT
