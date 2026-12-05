# Rift CLI

A command-line idle game that keeps ticking while you are away. Progress is
stored locally in `.rift-cli/`, so time spent offline is applied the next time
you run a command.

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Install

```bash
uv sync
```

## Quick start

```bash
# Create a new game state
rift-cli init

# Check your progress
rift-cli status
```

## Commands

| Command | Description |
| --- | --- |
| `rift-cli init` | Create a new game state, or reset an existing one. |
| `rift-cli status` | Show how many ticks have passed. |
| `rift-cli resources` | Show your resource stockpile by grade and type. |
| `rift-cli planets list` | List planets with their slots and deposits. |
| `rift-cli planets tree` | Show planets, buildings and deposits as a tree. |
| `rift-cli buildings list` | List all constructed buildings. |
| `rift-cli buildings build <name> <planet_id>` | Construct a building on a planet. |
| `rift-cli buildings destroy <id>` | Remove a building. |
| `rift-cli buildings status` | Show the status of your buildings. |
| `rift-cli research list` | List unlocked and available research. |
| `rift-cli research tree` | Show needed research and requirement status. |
| `rift-cli test` | Development command. |

Every command also supports `--help` for its full usage.

Detailed documentation lives in [docs/](docs/).
