"""{{ cookiecutter.display_name }} - A FlukeBase plugin.

{{ cookiecutter.description }}
"""

from .plugin import {{ cookiecutter.module_name | replace('_', ' ') | title | replace(' ', '') }}Plugin

__version__ = "{{ cookiecutter.version }}"
__all__ = ["{{ cookiecutter.module_name | replace('_', ' ') | title | replace(' ', '') }}Plugin"]
