"""Directory-plugin entry point (no-pip install path).

When installed via `hermes plugins install KeeperHub/hermes-plugin-keeperhub`,
Hermes clones this repo into ~/.hermes/plugins/keeperhub/ and loads THIS file as
the plugin module, reading `register` off it. The relative import resolves the
bundled `keeperhub_plugin` subpackage from the cloned directory — no pip, no
sys.path entry required. (The pip/PyPI path uses the `keeperhub_plugin.entry`
console entry point instead and never imports this file.)
"""

try:
    # Hermes directory-load: this file is executed with a synthetic parent
    # package (hermes_plugins.keeperhub) + __path__, so the relative import
    # resolves the bundled subpackage from the cloned directory — no pip.
    from .keeperhub_plugin.entry import register
except ImportError:
    # Imported standalone (e.g. a test collector, or keeperhub_plugin already on
    # sys.path) where there is no parent package for the relative form.
    from keeperhub_plugin.entry import register

__all__ = ["register"]
