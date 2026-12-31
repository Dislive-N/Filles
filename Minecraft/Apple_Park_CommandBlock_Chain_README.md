# Apple Park — native command-block chain

**Target:** Minecraft Java Edition 1.21.11 with Fabric. No command minecarts and no datapack.

## Setup

This build uses **122 real command blocks**:
- BLOCK 0: one Impulse command block.
- BLOCK 1–121: 121 Chain command blocks.

Place the impulse block at the chosen site edge. Its arrow must face **west (-X)**. Place all 121 chain blocks in one straight line immediately west of it, at the same Y and Z, all with arrows facing west.

Configure BLOCK 0:
- Impulse
- Unconditional
- Needs Redstone

Configure every chain block:
- Chain
- Unconditional
- Always Active

The first command goes into the impulse block. Each next line goes into the next chain block to the west. The commands-only TXT is already ordered from BLOCK 0 through BLOCK 121; one line per command block.

## Build origin and site

The center of the Ring Building is **65 blocks east (+X)** of the impulse block and **one block below** its Y coordinate. Keep approximately 220 × 220 blocks clear around the ring center.

The command-block line extends west, away from the build. Its length is 121 blocks. Keep the line and build chunks loaded. For a low simulation-distance server, stand roughly halfway along the command-block line before pressing the button or raise simulation distance temporarily.

## What this version builds

- Large rounded/octagonal approximation of the Ring Building.
- Six floor plates: two basement levels and four above-ground levels.
- Outer and inner glazed curtain walls, corner bevels and white mullions.
- Blue solar-panel roof.
- Four vertical light wells and four elevator cores with ladders.
- Office/meeting-room modules and cafeteria counters.
- Central lawn, paths, reflecting pool, trees and lights.
- Steve Jobs Theater pavilion.
- Visitor Center.
- Fitness & Wellness Center and outdoor court.
- Arrival road, parking and landscaped trees.

## Verification and limitations

- 122 total command blocks.
- Largest `/fill` region: 12,769 blocks (below 32,768).
- Each command line is short and runs in a normal command block.
- No command-block minecarts, no datapack, no falling-block passenger stack.
- Static command/volume checks completed. This was **not** executed in a live Minecraft client/server. Back up the world before running.