# meo-config-schemas

Declarative `meo-config/v1` configuration schemas for **MeoArch** and **Meo Settings**.

Instead of hard-coding UI forms inside `MeoSettings` for every system tool or application, packages and maintainers publish lightweight JSON schema files here. Updating `meo-config-schemas` automatically adds or updates graphical configuration pages in Meo Settings without modifying or recompiling Meo Settings itself.

## Installed Location

- System schemas (packaged by `meo-config-schemas`): `/usr/share/meo-settings/configs/*.json`
- User override / custom schemas: `~/.local/share/meo-settings/configs/*.json`

## Supported Formats

| Format | Description | Supported |
| --- | --- | --- |
| `ini` | Sectioned `key = value` or flag keys (Pacman, Paru, GameMode) | Yes |
| `json` | Nested JSON paths via dot notation (Yay, OmniStore) | Yes |
| `env` | `KEY=VALUE` / `KEY="VALUE"` files (GRUB, makepkg) | Yes |
| `modprobe` | `options <module> key=1` kernel module lines (NVIDIA) | Yes |
| `toml` / `yaml` / shell scripts | Arbitrary nested or executable configs | **Not supported yet** (explicitly reported as unsupported; raw read-only or external editor required) |

See [SCHEMA.md](SCHEMA.md) for the complete `meo-config/v1` specification.

## Validation

```sh
python3 scripts/validate.py
```

## License

MIT License — see [LICENSE](LICENSE).
