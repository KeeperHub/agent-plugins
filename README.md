# KeeperHub agent plugins

Framework plugins that connect AI agent frameworks to
[KeeperHub](https://keeperhub.com) on-chain workflow automation. Each plugin
ships from its own subdirectory and publishes to that framework's registry.

| Plugin | Framework | Path | Registry |
| --- | --- | --- | --- |
| `hermes-plugin-keeperhub` | [Hermes](https://github.com/NousResearch/hermes) | [`hermes/keeperhub`](./hermes/keeperhub) | PyPI |

Looking for the framework-agnostic MCP client foundation these build on? See
[`KeeperHub/mcp`](https://github.com/KeeperHub/mcp). For Claude Code, see
[`KeeperHub/claude-plugins`](https://github.com/KeeperHub/claude-plugins).

## Releasing

Each plugin is versioned and tagged independently. Hermes / KeeperHub:

```bash
git tag py-hermes-v1.0.0 && git push origin py-hermes-v1.0.0
```

publishes `hermes/keeperhub` to PyPI via OIDC trusted publishing
(`.github/workflows/release-pypi.yml`).

## License

[Apache-2.0](./LICENSE)
