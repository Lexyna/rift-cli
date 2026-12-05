# rift-cli research

Track unlocked research and the nodes that are available next.

## Subcommands

| Command | Description |
| --- | --- |
| [`research list`](#research-list) | List unlocked and available research. |
| [`research tree`](#research-tree) | Show needed research and the status of its requirements. |

## research list

List unlocked research and research that can be started now, plus the total
number of nodes.

```bash
rift-cli research list
```

Options: none.

| Colour | Meaning |
| --- | --- |
| Green | Research is already unlocked. |
| Blue | Research is available: every prerequisite is unlocked at the needed level. |

<!-- TODO: Document research ids and progression. -->

## research tree

Show every research node that is not unlocked yet, together with the research
it needs.

```bash
rift-cli research tree
```

Options: none.

Requirements are colour-coded:

| Colour | Meaning |
| --- | --- |
| Green | Requirement is unlocked at the needed level. |
| Yellow | Requirement is unlocked but still below the needed level. |
| Red | Requirement is not unlocked. |

Unlocked research is hidden because it is no longer needed.

<!-- TODO: Document unlock rules and the future "research in progress" state. -->
