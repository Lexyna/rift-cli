# Game mechanics

<!-- TODO: Document ticks, offline progress, resources, buildings and research. -->

## Ticks

The game advances in ticks. A tick lasts a configurable number of seconds
(10 by default). When a command runs, the elapsed time is converted into ticks
and applied automatically, so progress continues while the game is not open.

## Resources

Resources have a grade and a type. Grades range from Impure to Pristine; types
are Metal, Mineral, Crystal, Liquid, Organic and Gas.

## Buildings

Buildings occupy slots on a planet and are identified by a short id. Mines
extract a resource over time.

## Research

Research nodes are unlocked by meeting their requirements.
