# Apple Park — native command-block chain

**Minecraft Java Edition 1.21.11 + Fabric.** No command minecarts, no datapack, no changes to the Apple Park building plan.

## Required blocks

Use the shortest sequence for the unchanged build:
- **1 Impulse command block** (BLOCK 0)
- **120 Chain command blocks** (BLOCK 1–120)
- **1 button** attached to the impulse block

Total: **121 command blocks + one button**. The final non-building status message was removed to save one block; the 121 building operations remain unchanged.

## Place the chain

1. Place the impulse block at the build origin edge. Its arrow must face **west (-X)**.
2. Place the 120 chain blocks directly adjacent in one straight line to the **west**, all at the same Y and Z. Every chain-block arrow must also face west, pointing into the next block.
3. Attach one button to the impulse block.

## Settings

BLOCK 0:
- Impulse
- Unconditional
- Needs Redstone

BLOCK 1–120:
- Chain
- Unconditional
- Always Active

## Insert commands

Open [Apple_Park_CommandBlock_Chain_1.21.11.txt](Apple_Park_CommandBlock_Chain_1.21.11.txt). It contains **121 lines** in execution order:
- Line 1 → impulse block
- Line 2 → first chain block
- …
- Line 121 → last chain block

Do not skip, rearrange, or duplicate lines.

## Build position

The center of the Ring Building is **65 blocks east (+X)** of the impulse block and **one block below** its Y coordinate. Clear approximately 220 × 220 blocks around the center. Keep the entire chain loaded while running it.

## Structure preserved

This command-block setup does not redesign the Apple Park build. It only changes how the existing 121 construction commands are executed. The ring, interior opening, levels, glass curtain walls, roof, courtyard, theatre, Visitor Center, fitness building, roads and landscaping remain as in the original command list.

## Limitations

The command list was checked for line count and fill-volume limits, but has not been run in a live Minecraft client/server. Back up the world before execution.
