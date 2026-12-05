# rift-cli buildings

Manage the buildings constructed on your planets.

## Subcommands

| Command | Description |
| --- | --- |
| [`buildings list`](#buildings-list) | List all constructed buildings. |
| [`buildings build`](#buildings-build) | Construct a building on a planet. |
| [`buildings destroy`](#buildings-destroy) | Remove a building. |
| [`buildings status`](#buildings-status) | Show the status of your buildings. |

## buildings list

List every constructed building with its level, planet and id.

```bash
rift-cli buildings list
```

Options: none.

<!-- TODO: Add an example table and sorting details. -->

## buildings build

Construct a building on a planet.

```bash
rift-cli buildings build NAME PLANET_ID
```

| Argument | Description |
| --- | --- |
| `NAME` | Building type to construct: `metalmine`, `mineralmine`, `crystalmine`, `collector`, `harvester` or `siphon`. |
| `PLANET_ID` | Id of the planet to build on. |

Options: none.

<!-- TODO: Document costs, slot checks and build errors. -->

## buildings destroy

Remove a building by its id.

```bash
rift-cli buildings destroy ID
```

| Argument | Description |
| --- | --- |
| `ID` | Id of the building to remove. |

Options: none.

<!-- TODO: Document refunds and side effects. -->

## buildings status

Show the status of your buildings.

```bash
rift-cli buildings status [OPTIONS]
```

| Option | Description |
| --- | --- |
| `-l, --live` | Display live progress for each building. |

<!-- TODO: Document the columns and live progress bars. -->
