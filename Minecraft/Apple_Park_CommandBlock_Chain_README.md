# Apple Park — compact native command-block chain

**Minecraft Java Edition 1.21.11 + Fabric.** No command minecarts, no datapack, no changes to the Apple Park building structure.

## Required hardware

- **1 Impulse command block** (BLOCK 0)
- **120 Chain command blocks** (BLOCK 1–120)
- **1 button** attached to the impulse block

Total: **121 command blocks + one button**. This is the existing 121 construction operations; the separate completion-message command is omitted.

## Compact placement: 11 × 11 serpentine

Place all 121 blocks in an **11 × 11 square**, same height, preferably inside one chunk. To keep the complete square in one chunk, place BLOCK 0 at local chunk coordinates X=3, Z=3 (the square then occupies local X/Z 3–13).

Follow one continuous snake path:
- Row 1 (Z=0 of the square): start with the impulse block at the west end; arrows point east. The last block at the east end points south.
- Row 2: arrows point west. The last block at the west end points south.
- Row 3: arrows point east. The last block points south.
- Continue alternating directions for all 11 rows.
- Every block must touch the next block in the sequence. Use the small arrow on each block to confirm the direction.
- Attach one button to the first impulse block, on its side or top.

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

Use [Apple_Park_CommandBlock_CompactChain_1.21.11.txt](Apple_Park_CommandBlock_CompactChain_1.21.11.txt). It has **121 lines**, already ordered along the snake:
- Line 1 → impulse block
- Line 2 → first chain block
- …
- Line 121 → final chain block

Do not use the older straight-line command file with this compact layout. The compact file recalculates the relative anchor offsets for each physical command-block position so all 121 commands build at the same origin.

## Build origin

The Ring Building center is **65 blocks east (+X)** of the impulse block and **one block below** its Y coordinate. Clear approximately 220 × 220 blocks around that center.

## Structure preservation and checks

The 121 construction operations are unchanged; only the execution offsets were recalculated for the compact chain layout. No command-block minecarts, falling-block passenger stack, or datapack are used. Static checks confirm 121 lines, consistent shared build origin, and the previous fill-volume ceiling. This has not been run in a live Minecraft client/server. Back up the world before execution.