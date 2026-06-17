# The repo-root ./__init__.py is the Hermes directory-plugin entry point — a
# relative-import module that Hermes loads with a synthetic parent package
# (hermes_plugins.keeperhub). It is NOT a test module; if pytest collects/imports
# it directly the relative import raises "attempted relative import with no known
# parent package". Exclude it from collection.
collect_ignore = ["__init__.py"]
