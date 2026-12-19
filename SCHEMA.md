# `meo-config/v1` Schema Specification

## Top-level Object

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `schema` | string | Yes | Must be `"meo-config/v1"` |
| `id` | string | Yes | Unique config identifier (e.g. `"pacman.conf"`) |
| `appId` | string | No | Optional application/package identifier for linking from Applications settings |
| `title` | string | Yes | Display title |
| `subtitle` | string | Yes | Short description |
| `icon` | string | No | Material Symbols Rounded icon name |
| `path` | string | Yes | Target file path (`~` expands to `$HOME`, `$XDG_CONFIG_HOME` supported) |
| `format` | string | Yes | One of `"ini"`, `"json"`, `"env"`, `"modprobe"` |
| `scope` | string | Yes | `"user"` (atomic direct write) or `"system"` (`pkexec` privileged write) |
| `managedBy` | string | Yes | Owner label (e.g. `"Arch / Meo"`, `"OmniStore"`, `"User"`) |
| `documentation` | string | No | Upstream documentation URL |
| `postApplyHook` | string | No | Allowlisted hook after privileged apply (currently only `"grub-mkconfig"`) |
| `translations` | object | No | Per-locale overrides (`"zh_CN": { "title", "subtitle" }`) |
| `sections` | array | Yes | Ordered groups of graphical fields |

## Field Types

| `type` | UI Control | Key Properties |
| --- | --- | --- |
| `"toggle"` | `MeoSwitch` | `key`, `label`, `description`, `default` (bool), optional `mode` (`"flag"`, `"section"`, `"bool"`, `"modprobe-opt"`) |
| `"slider"` | `MeoSlider` (Expressive split) | `key`, `label`, `description`, `min`, `max`, `step`, `default`, optional `suffix` |
| `"choice"` | `MeoExposedDropdown` (`outlined`) | `key`, `label`, `description`, `default`, `options: [{ value, label }]` |
| `"text"` | `MeoTextField` | `key`, `label`, `description`, `default`, optional `quoted` (bool for `env` format) |

## Explicit Non-Support Policy

If a schema declares an unknown `format` or `schema` version, `ConfigBackend` marks it `supported: false` with a clear explanation rather than silently corrupting the file. Arbitrary executable shell hooks are always rejected.
