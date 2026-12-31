# -*- coding: utf-8 -*-
"""
Apple Park — detailed Minecraft Java 1.21.11 chat builder
No datapack, no command blocks, no command minecarts.
The program sends short commands into Minecraft chat with clipboard paste.
"""

from __future__ import annotations

import math
import os
import re
import sys
import time
from pathlib import Path

BASE_SOURCE = "execute positioned ~65 ~-1 ~ run fill ~-56 ~-6 ~-56 ~56 ~-6 ~56 smooth_stone\nexecute positioned ~66 ~-1 ~ run fill ~-40 ~-6 ~-40 ~40 ~-6 ~40 air\nexecute positioned ~67 ~-1 ~ run fill ~-56 ~-3 ~-56 ~56 ~-3 ~56 smooth_quartz\nexecute positioned ~68 ~-1 ~ run fill ~-40 ~-3 ~-40 ~40 ~-3 ~40 air\nexecute positioned ~69 ~-1 ~ run fill ~-56 ~0 ~-56 ~56 ~0 ~56 smooth_quartz\nexecute positioned ~70 ~-1 ~ run fill ~-40 ~0 ~-40 ~40 ~0 ~40 air\nexecute positioned ~71 ~-1 ~ run fill ~-56 ~3 ~-56 ~56 ~3 ~56 smooth_quartz\nexecute positioned ~72 ~-1 ~ run fill ~-40 ~3 ~-40 ~40 ~3 ~40 air\nexecute positioned ~73 ~-1 ~ run fill ~-56 ~6 ~-56 ~56 ~6 ~56 smooth_quartz\nexecute positioned ~74 ~-1 ~ run fill ~-40 ~6 ~-40 ~40 ~6 ~40 air\nexecute positioned ~75 ~-1 ~ run fill ~-56 ~9 ~-56 ~56 ~9 ~56 smooth_quartz\nexecute positioned ~76 ~-1 ~ run fill ~-40 ~9 ~-40 ~40 ~9 ~40 air\nexecute positioned ~77 ~-1 ~ run fill ~-56 ~-6 ~-44 ~-52 ~12 ~-40 air\nexecute positioned ~78 ~-1 ~ run fill ~-56 ~-6 ~-49 ~-47 ~12 ~-45 air\nexecute positioned ~79 ~-1 ~ run fill ~-56 ~-6 ~-56 ~-41 ~12 ~-50 air\nexecute positioned ~80 ~-1 ~ run fill ~-56 ~-6 ~40 ~-52 ~12 ~44 air\nexecute positioned ~81 ~-1 ~ run fill ~-56 ~-6 ~45 ~-47 ~12 ~49 air\nexecute positioned ~82 ~-1 ~ run fill ~-56 ~-6 ~50 ~-41 ~12 ~56 air\nexecute positioned ~83 ~-1 ~ run fill ~52 ~-6 ~-44 ~56 ~12 ~-40 air\nexecute positioned ~84 ~-1 ~ run fill ~47 ~-6 ~-49 ~56 ~12 ~-45 air\nexecute positioned ~85 ~-1 ~ run fill ~41 ~-6 ~-56 ~56 ~12 ~-50 air\nexecute positioned ~86 ~-1 ~ run fill ~52 ~-6 ~40 ~56 ~12 ~44 air\nexecute positioned ~87 ~-1 ~ run fill ~47 ~-6 ~45 ~56 ~12 ~49 air\nexecute positioned ~88 ~-1 ~ run fill ~41 ~-6 ~50 ~56 ~12 ~56 air\nexecute positioned ~89 ~-1 ~ run fill ~-56 ~-5 ~-40 ~-55 ~11 ~40 light_gray_stained_glass\nexecute positioned ~90 ~-1 ~ run fill ~55 ~-5 ~-40 ~56 ~11 ~40 light_gray_stained_glass\nexecute positioned ~91 ~-1 ~ run fill ~-40 ~-5 ~-56 ~40 ~11 ~-55 light_gray_stained_glass\nexecute positioned ~92 ~-1 ~ run fill ~-40 ~-5 ~55 ~40 ~11 ~56 light_gray_stained_glass\nexecute positioned ~93 ~-1 ~ run fill ~-40 ~-5 ~-39 ~-39 ~11 ~39 light_blue_stained_glass\nexecute positioned ~94 ~-1 ~ run fill ~39 ~-5 ~-39 ~40 ~11 ~39 light_blue_stained_glass\nexecute positioned ~95 ~-1 ~ run fill ~-39 ~-5 ~-40 ~39 ~11 ~-39 light_blue_stained_glass\nexecute positioned ~96 ~-1 ~ run fill ~-39 ~-5 ~39 ~39 ~11 ~40 light_blue_stained_glass\nexecute positioned ~97 ~-1 ~ run fill ~-46 ~-5 ~-46 ~-46 ~11 ~-46 light_gray_stained_glass\nexecute positioned ~98 ~-1 ~ run fill ~-46 ~-5 ~46 ~-46 ~11 ~46 light_gray_stained_glass\nexecute positioned ~99 ~-1 ~ run fill ~46 ~-5 ~-46 ~46 ~11 ~-46 light_gray_stained_glass\nexecute positioned ~100 ~-1 ~ run fill ~46 ~-5 ~46 ~46 ~11 ~46 light_gray_stained_glass\nexecute positioned ~101 ~-1 ~ run fill ~0 ~-6 ~-55 ~0 ~11 ~-55 white_concrete\nexecute positioned ~102 ~-1 ~ run fill ~55 ~-6 ~0 ~55 ~11 ~0 white_concrete\nexecute positioned ~103 ~-1 ~ run fill ~0 ~-6 ~55 ~0 ~11 ~55 white_concrete\nexecute positioned ~104 ~-1 ~ run fill ~-55 ~-6 ~0 ~-55 ~11 ~0 white_concrete\nexecute positioned ~105 ~-1 ~ run fill ~-3 ~0 ~-57 ~3 ~2 ~-54 air\nexecute positioned ~106 ~-1 ~ run fill ~-3 ~0 ~54 ~3 ~2 ~57 air\nexecute positioned ~107 ~-1 ~ run fill ~-57 ~0 ~-3 ~-54 ~2 ~3 air\nexecute positioned ~108 ~-1 ~ run fill ~54 ~0 ~-3 ~57 ~2 ~3 air\nexecute positioned ~109 ~-1 ~ run fill ~-56 ~12 ~-56 ~56 ~12 ~56 blue_stained_glass\nexecute positioned ~110 ~-1 ~ run fill ~-40 ~12 ~-40 ~40 ~12 ~40 air\nexecute positioned ~111 ~-1 ~ run fill ~-48 ~12 ~-44 ~48 ~12 ~-44 black_concrete\nexecute positioned ~112 ~-1 ~ run fill ~-48 ~12 ~-30 ~48 ~12 ~-30 black_concrete\nexecute positioned ~113 ~-1 ~ run fill ~-48 ~12 ~-16 ~48 ~12 ~-16 black_concrete\nexecute positioned ~114 ~-1 ~ run fill ~-48 ~12 ~16 ~48 ~12 ~16 black_concrete\nexecute positioned ~115 ~-1 ~ run fill ~-48 ~12 ~30 ~48 ~12 ~30 black_concrete\nexecute positioned ~116 ~-1 ~ run fill ~-48 ~12 ~44 ~48 ~12 ~44 black_concrete\nexecute positioned ~117 ~-1 ~ run fill ~-56 ~13 ~-56 ~56 ~13 ~-55 smooth_quartz_slab\nexecute positioned ~118 ~-1 ~ run fill ~-56 ~13 ~55 ~56 ~13 ~56 smooth_quartz_slab\nexecute positioned ~119 ~-1 ~ run fill ~46 ~-5 ~18 ~50 ~11 ~22 air\nexecute positioned ~120 ~-1 ~ run fill ~18 ~-5 ~46 ~22 ~11 ~50 air\nexecute positioned ~121 ~-1 ~ run fill ~-50 ~-5 ~-22 ~-46 ~11 ~-18 air\nexecute positioned ~122 ~-1 ~ run fill ~-22 ~-5 ~-50 ~-18 ~11 ~-46 air\nexecute positioned ~123 ~-1 ~ run fill ~-2 ~-6 ~-47 ~2 ~9 ~-43 white_concrete hollow\nexecute positioned ~124 ~-1 ~ run fill ~0 ~-5 ~-45 ~0 ~8 ~-45 ladder[facing=east]\nexecute positioned ~125 ~-1 ~ run fill ~43 ~-6 ~-2 ~47 ~9 ~2 white_concrete hollow\nexecute positioned ~126 ~-1 ~ run fill ~45 ~-5 ~0 ~45 ~8 ~0 ladder[facing=east]\nexecute positioned ~127 ~-1 ~ run fill ~-2 ~-6 ~43 ~2 ~9 ~47 white_concrete hollow\nexecute positioned ~128 ~-1 ~ run fill ~0 ~-5 ~45 ~0 ~8 ~45 ladder[facing=east]\nexecute positioned ~129 ~-1 ~ run fill ~-47 ~-6 ~-2 ~-43 ~9 ~2 white_concrete hollow\nexecute positioned ~130 ~-1 ~ run fill ~-45 ~-5 ~0 ~-45 ~8 ~0 ladder[facing=east]\nexecute positioned ~131 ~-1 ~ run fill ~-52 ~-2 ~-28 ~-44 ~1 ~-18 smooth_quartz hollow\nexecute positioned ~132 ~-1 ~ run fill ~44 ~4 ~-28 ~52 ~7 ~-18 smooth_quartz hollow\nexecute positioned ~133 ~-1 ~ run fill ~-20 ~3 ~-54 ~20 ~3 ~-48 dark_oak_planks\nexecute positioned ~134 ~-1 ~ run fill ~-18 ~3 ~-46 ~-14 ~3 ~-42 smooth_quartz_slab\nexecute positioned ~135 ~-1 ~ run fill ~-39 ~0 ~-39 ~39 ~0 ~39 grass_block\nexecute positioned ~136 ~-1 ~ run fill ~-2 ~0 ~-39 ~2 ~0 ~39 smooth_sandstone\nexecute positioned ~137 ~-1 ~ run fill ~-39 ~0 ~-2 ~39 ~0 ~2 smooth_sandstone\nexecute positioned ~138 ~-1 ~ run fill ~-8 ~0 ~-8 ~8 ~0 ~8 smooth_stone\nexecute positioned ~139 ~-1 ~ run fill ~-6 ~0 ~-6 ~6 ~0 ~6 water\nexecute positioned ~140 ~-1 ~ run fill ~-8 ~1 ~-8 ~8 ~1 ~-8 smooth_quartz_slab\nexecute positioned ~141 ~-1 ~ run fill ~-8 ~1 ~8 ~8 ~1 ~8 smooth_quartz_slab\nexecute positioned ~142 ~-1 ~ run fill ~-8 ~1 ~-7 ~-8 ~1 ~7 smooth_quartz_slab\nexecute positioned ~143 ~-1 ~ run fill ~-25 ~1 ~-20 ~-25 ~5 ~-20 oak_log[axis=y]\nexecute positioned ~144 ~-1 ~ run fill ~-27 ~4 ~-22 ~-23 ~6 ~-18 oak_leaves[persistent=true]\nexecute positioned ~145 ~-1 ~ run fill ~25 ~1 ~-20 ~25 ~5 ~-20 oak_log[axis=y]\nexecute positioned ~146 ~-1 ~ run fill ~23 ~4 ~-22 ~27 ~6 ~-18 oak_leaves[persistent=true]\nexecute positioned ~147 ~-1 ~ run fill ~-20 ~1 ~25 ~-20 ~5 ~25 oak_log[axis=y]\nexecute positioned ~148 ~-1 ~ run fill ~-22 ~4 ~23 ~-18 ~6 ~27 oak_leaves[persistent=true]\nexecute positioned ~149 ~-1 ~ run fill ~20 ~1 ~25 ~20 ~5 ~25 oak_log[axis=y]\nexecute positioned ~150 ~-1 ~ run fill ~18 ~4 ~23 ~22 ~6 ~27 oak_leaves[persistent=true]\nexecute positioned ~151 ~-1 ~ run setblock ~0 ~1 ~-38 sea_lantern\nexecute positioned ~152 ~-1 ~ run setblock ~38 ~1 ~0 sea_lantern\nexecute positioned ~153 ~-1 ~ run setblock ~0 ~1 ~38 sea_lantern\nexecute positioned ~154 ~-1 ~ run setblock ~-38 ~1 ~0 sea_lantern\nexecute positioned ~155 ~-1 ~ run fill ~66 ~0 ~48 ~90 ~0 ~72 smooth_stone\nexecute positioned ~156 ~-1 ~ run fill ~68 ~1 ~50 ~88 ~3 ~70 light_gray_stained_glass hollow\nexecute positioned ~157 ~-1 ~ run fill ~64 ~4 ~46 ~92 ~4 ~74 white_concrete\nexecute positioned ~158 ~-1 ~ run fill ~66 ~5 ~48 ~90 ~5 ~72 smooth_quartz_slab\nexecute positioned ~159 ~-1 ~ run fill ~76 ~0 ~45 ~80 ~0 ~49 smooth_sandstone\nexecute positioned ~160 ~-1 ~ run fill ~76 ~-3 ~55 ~80 ~-1 ~58 smooth_stone\nexecute positioned ~161 ~-1 ~ run fill ~66 ~0 ~-42 ~90 ~0 ~-22 smooth_stone\nexecute positioned ~162 ~-1 ~ run fill ~68 ~1 ~-40 ~88 ~4 ~-24 light_gray_stained_glass hollow\nexecute positioned ~163 ~-1 ~ run fill ~64 ~5 ~-44 ~92 ~5 ~-20 white_concrete\nexecute positioned ~164 ~-1 ~ run fill ~70 ~1 ~-32 ~86 ~1 ~-30 dark_oak_planks\nexecute positioned ~165 ~-1 ~ run fill ~73 ~1 ~-27 ~83 ~1 ~-25 smooth_quartz_slab\nexecute positioned ~166 ~-1 ~ run fill ~-96 ~0 ~8 ~-60 ~0 ~28 smooth_stone\nexecute positioned ~167 ~-1 ~ run fill ~-94 ~1 ~10 ~-62 ~4 ~26 light_gray_stained_glass hollow\nexecute positioned ~168 ~-1 ~ run fill ~-98 ~5 ~6 ~-58 ~5 ~30 white_concrete\nexecute positioned ~169 ~-1 ~ run fill ~-94 ~0 ~32 ~-62 ~0 ~54 gray_concrete\nexecute positioned ~170 ~-1 ~ run fill ~-93 ~1 ~33 ~-63 ~1 ~53 white_concrete\nexecute positioned ~171 ~-1 ~ run fill ~-42 ~-1 ~94 ~42 ~-1 ~108 gray_concrete\nexecute positioned ~172 ~-1 ~ run fill ~-24 ~0 ~96 ~-24 ~0 ~106 white_concrete\nexecute positioned ~173 ~-1 ~ run fill ~0 ~0 ~96 ~0 ~0 ~106 white_concrete\nexecute positioned ~174 ~-1 ~ run fill ~24 ~0 ~96 ~24 ~0 ~106 white_concrete\nexecute positioned ~175 ~-1 ~ run fill ~-52 ~0 ~89 ~52 ~0 ~91 smooth_sandstone\nexecute positioned ~176 ~-1 ~ run fill ~-110 ~0 ~-100 ~110 ~0 ~-98 moss_block\nexecute positioned ~177 ~-1 ~ run fill ~-110 ~0 ~98 ~110 ~0 ~100 moss_block\nexecute positioned ~178 ~-1 ~ run fill ~-78 ~0 ~-78 ~-78 ~5 ~-78 oak_log[axis=y]\nexecute positioned ~179 ~-1 ~ run fill ~-81 ~4 ~-81 ~-75 ~7 ~-75 oak_leaves[persistent=true]\nexecute positioned ~180 ~-1 ~ run fill ~-82 ~0 ~18 ~-82 ~5 ~18 oak_log[axis=y]\nexecute positioned ~181 ~-1 ~ run fill ~-85 ~4 ~15 ~-79 ~7 ~21 oak_leaves[persistent=true]\nexecute positioned ~182 ~-1 ~ run fill ~78 ~0 ~-80 ~78 ~5 ~-80 oak_log[axis=y]\nexecute positioned ~183 ~-1 ~ run fill ~75 ~4 ~-83 ~81 ~7 ~-77 oak_leaves[persistent=true]\nexecute positioned ~184 ~-1 ~ run fill ~82 ~0 ~22 ~82 ~5 ~22 oak_log[axis=y]\nexecute positioned ~185 ~-1 ~ run fill ~79 ~4 ~19 ~85 ~7 ~25 oak_leaves[persistent=true]"

try:
    import pyautogui
    import pyperclip
except ImportError:
    print("Не установлены библиотеки.")
    print("Выполни: py -m pip install pyautogui pyperclip")
    input("Нажми Enter для выхода...")
    raise SystemExit(1)


CHAT_LIMIT = 256
MAX_FILL_BLOCKS = 32768
CHAT_PREFIX = "/execute positioned {x} {y} {z} run "
DETAILS: list[tuple[str, str]] = []


def rel(value: int) -> str:
    return f"~{int(value)}"


def add(section: str, command: str) -> None:
    command = command.strip()
    if command.startswith("/"):
        command = command[1:]
    if command:
        DETAILS.append((section, command))


def fill(section: str, x1: int, y1: int, z1: int,
         x2: int, y2: int, z2: int, block: str) -> None:
    volume = ((abs(x2 - x1) + 1) *
              (abs(y2 - y1) + 1) *
              (abs(z2 - z1) + 1))
    if volume > MAX_FILL_BLOCKS:
        raise ValueError(f"/fill слишком большой: {volume} блоков: {block}")
    command = (
        f"fill {rel(x1)} {rel(y1)} {rel(z1)} "
        f"{rel(x2)} {rel(y2)} {rel(z2)} {block}"
    )
    add(section, command)


def setblock(section: str, x: int, y: int, z: int, block: str) -> None:
    add(section, f"setblock {rel(x)} {rel(y)} {rel(z)} {block}")


def build_details() -> None:
    # ---------------------------------------------------------------
    # 1. Curved-glass facade: vertical mullions and continuous bands.
    # This dresses the existing ring; it does not change its footprint.
    # ---------------------------------------------------------------
    section = "01 — Glass facade and white structural mullions"
    for p in range(-36, 37, 4):
        if abs(p) <= 4:
            continue
        fill(section, p, -5, -55, p, 11, -55, "white_concrete")
        fill(section, p, -5, 55, p, 11, 55, "white_concrete")
        fill(section, -55, -5, p, -55, 11, p, "white_concrete")
        fill(section, 55, -5, p, 55, 11, p, "white_concrete")

    for p in range(-36, 37, 6):
        if abs(p) <= 6:
            continue
        fill(section, -40, -5, p, -40, 11, p, "white_concrete")
        fill(section, 40, -5, p, 40, 11, p, "white_concrete")
        fill(section, p, -5, -40, p, 11, -40, "white_concrete")
        fill(section, p, -5, 40, p, 11, 40, "white_concrete")

    # Slim canopy/spandrel strips on every storey, preserving all four entries.
    for y in (-3, 0, 3, 6, 9):
        for z in (-57, 57):
            fill(section, -38, y, z, -6, y, z, "smooth_quartz_slab")
            fill(section, 6, y, z, 38, y, z, "smooth_quartz_slab")
        for x in (-57, 57):
            fill(section, x, y, -38, x, y, -6, "smooth_quartz_slab")
            fill(section, x, y, 6, x, y, 38, "smooth_quartz_slab")

    # Interior-facing gallery rails and fine window divisions.
    for p in range(-34, 35, 8):
        if abs(p) <= 6:
            continue
        fill(section, p, -4, -41, p, 10, -41, "white_stained_glass_pane")
        fill(section, p, -4, 41, p, 10, 41, "white_stained_glass_pane")
        fill(section, -41, -4, p, -41, 10, p, "white_stained_glass_pane")
        fill(section, 41, -4, p, 41, 10, p, "white_stained_glass_pane")

    # Four tall glazed entrance portals with clean white frames.
    for z in (-58, 58):
        for x in (-5, 5):
            fill(section, x, -5, z, x, 11, z, "white_concrete")
        fill(section, -5, 12, z, 5, 12, z, "smooth_quartz")
    for x in (-58, 58):
        for z in (-5, 5):
            fill(section, x, -5, z, x, 11, z, "white_concrete")
        fill(section, x, 12, -5, x, 12, 5, "smooth_quartz")

    # Subtle lobby lighting at the four entrances.
    for x, z in ((0, -53), (0, 53), (-53, 0), (53, 0)):
        setblock(section, x, 2, z, "sea_lantern")
        setblock(section, x, 3, z, "light_gray_stained_glass")

    # ---------------------------------------------------------------
    # 2. Roof: photovoltaic field, service strips and ventilation units.
    # ---------------------------------------------------------------
    section = "02 — Solar roof and technical details"
    for z in (-53, -49, -45, 45, 49, 53):
        fill(section, -53, 13, z, 53, 13, z, "blue_stained_glass")
    for x in (-53, -49, -45, 45, 49, 53):
        fill(section, x, 13, -39, x, 13, 39, "blue_stained_glass")

    for z in (-51, -47, -43, 43, 47, 51):
        fill(section, -53, 13, z, 53, 13, z, "black_concrete")
    for x in (-51, -47, -43, 43, 47, 51):
        fill(section, x, 13, -39, x, 13, 39, "black_concrete")

    # Roof access paths and discrete skylights.
    for z in (-42, 42):
        fill(section, -35, 13, z, 35, 13, z, "smooth_quartz_slab")
    for x in (-42, 42):
        fill(section, x, 13, -35, x, 13, 35, "smooth_quartz_slab")

    for cx, cz in ((-47, -47), (47, -47), (-47, 47), (47, 47)):
        fill(section, cx - 2, 13, cz - 2, cx + 2, 14, cz + 2,
             "white_concrete hollow")
        fill(section, cx - 1, 15, cz - 1, cx + 1, 15, cz + 1,
             "light_blue_stained_glass")
        setblock(section, cx, 16, cz, "iron_trapdoor")

    for cx, cz in ((-28, -48), (0, -48), (28, -48),
                   (-28, 48), (0, 48), (28, 48)):
        fill(section, cx - 1, 13, cz - 1, cx + 1, 14, cz + 1,
             "gray_concrete")
        setblock(section, cx, 15, cz, "iron_bars")
        setblock(section, cx, 16, cz, "lightning_rod")

    # ---------------------------------------------------------------
    # 3. Office interiors: workstations on all four occupied floors.
    # 64 furnished desks, with monitors, chairs and task lights.
    # ---------------------------------------------------------------
    section = "03 — Office floors and workstations"
    positions = (-28, -14, 14, 28)
    for floor_y in (0, 3, 6, 9):
        # North and south wings.
        for x in positions:
            fill(section, x - 1, floor_y + 1, -49,
                 x + 1, floor_y + 1, -49, "dark_oak_slab")
            setblock(section, x, floor_y + 2, -50, "black_concrete")
            setblock(section, x, floor_y + 1, -47,
                     "spruce_stairs[facing=north]")
            setblock(section, x + 2, floor_y + 1, -49, "flower_pot")

            fill(section, x - 1, floor_y + 1, 49,
                 x + 1, floor_y + 1, 49, "dark_oak_slab")
            setblock(section, x, floor_y + 2, 50, "black_concrete")
            setblock(section, x, floor_y + 1, 47,
                     "spruce_stairs[facing=south]")
            setblock(section, x - 2, floor_y + 1, 49, "flower_pot")

        # East and west wings.
        for z in positions:
            fill(section, 49, floor_y + 1, z - 1,
                 49, floor_y + 1, z + 1, "dark_oak_slab")
            setblock(section, 50, floor_y + 2, z, "black_concrete")
            setblock(section, 47, floor_y + 1, z,
                     "spruce_stairs[facing=east]")
            setblock(section, 49, floor_y + 1, z + 2, "flower_pot")

            fill(section, -49, floor_y + 1, z - 1,
                 -49, floor_y + 1, z + 1, "dark_oak_slab")
            setblock(section, -50, floor_y + 2, z, "black_concrete")
            setblock(section, -47, floor_y + 1, z,
                     "spruce_stairs[facing=west]")
            setblock(section, -49, floor_y + 1, z - 2, "flower_pot")

        # Glass partitions divide the open plan into quieter work pods.
        for p in (-21, 0, 21):
            fill(section, p, floor_y + 1, -53, p, floor_y + 2, -43,
                 "light_gray_stained_glass")
            fill(section, p, floor_y + 1, 43, p, floor_y + 2, 53,
                 "light_gray_stained_glass")
            fill(section, -53, floor_y + 1, p, -43, floor_y + 2, p,
                 "light_gray_stained_glass")
            fill(section, 43, floor_y + 1, p, 53, floor_y + 2, p,
                 "light_gray_stained_glass")

        # Meeting tables in each wing, plus recessed ceiling lighting.
        for cx, cz in ((0, -46), (0, 46), (-46, 0), (46, 0)):
            if cz != 0:
                fill(section, cx - 2, floor_y + 1, cz - 1,
                     cx + 2, floor_y + 1, cz + 1, "dark_oak_planks")
                setblock(section, cx, floor_y + 2, cz, "flower_pot")
                setblock(section, cx - 3, floor_y + 1, cz,
                         "spruce_stairs[facing=east]")
                setblock(section, cx + 3, floor_y + 1, cz,
                         "spruce_stairs[facing=west]")
            else:
                fill(section, cx - 1, floor_y + 1, cz - 2,
                     cx + 1, floor_y + 1, cz + 2, "dark_oak_planks")
                setblock(section, cx, floor_y + 2, cz, "flower_pot")
                setblock(section, cx, floor_y + 1, cz - 3,
                         "spruce_stairs[facing=south]")
                setblock(section, cx, floor_y + 1, cz + 3,
                         "spruce_stairs[facing=north]")

        for lx, lz in ((-32, -48), (32, -48), (-32, 48), (32, 48),
                       (-48, -32), (-48, 32), (48, -32), (48, 32)):
            setblock(section, lx, floor_y + 2, lz, "sea_lantern")

    # Shared lounge corners: sofas and low coffee tables on each floor.
    section = "04 — Collaboration lounges"
    for floor_y in (0, 3, 6, 9):
        for cx, cz in ((-45, -25), (45, -25), (-45, 25), (45, 25)):
            fill(section, cx - 2, floor_y + 1, cz,
                 cx + 2, floor_y + 1, cz, "gray_wool")
            fill(section, cx - 2, floor_y + 2, cz,
                 cx + 2, floor_y + 2, cz, "gray_carpet")
            fill(section, cx - 1, floor_y + 1, cz + 3,
                 cx + 1, floor_y + 1, cz + 3, "dark_oak_slab")
            setblock(section, cx, floor_y + 2, cz + 3, "flower_pot")
            setblock(section, cx - 3, floor_y + 1, cz + 1,
                     "spruce_stairs[facing=east]")
            setblock(section, cx + 3, floor_y + 1, cz + 1,
                     "spruce_stairs[facing=west]")

    # ---------------------------------------------------------------
    # 5. Basement: marked parking, columns, service racks and lighting.
    # ---------------------------------------------------------------
    section = "05 — Underground parking and utilities"
    for x in range(-32, 33, 8):
        fill(section, x, -5, -51, x, -5, -43, "white_concrete")
        fill(section, x, -5, 43, x, -5, 51, "white_concrete")
    for z in range(-32, 33, 8):
        fill(section, -51, -5, z, -43, -5, z, "white_concrete")
        fill(section, 43, -5, z, 51, -5, z, "white_concrete")

    # Concrete support piers and overhead service conduits.
    for x, z in ((-52, -32), (-52, 32), (52, -32), (52, 32),
                 (-32, -52), (32, -52), (-32, 52), (32, 52)):
        fill(section, x, -5, z, x, -3, z, "smooth_stone")
        setblock(section, x, -4, z + (1 if z < 0 else -1), "sea_lantern")

    for z in (-50, -46, 46, 50):
        fill(section, -35, -4, z, 35, -4, z, "iron_bars")
    for x in (-50, -46, 46, 50):
        fill(section, x, -4, -35, x, -4, 35, "iron_bars")

    # Server/electrical racks in the basement service bay.
    for z in (-30, -24, -18, 18, 24, 30):
        fill(section, -53, -5, z, -52, -3, z + 2, "black_concrete")
        fill(section, -53, -4, z, -53, -4, z + 2, "cyan_stained_glass")
        setblock(section, -51, -4, z + 1, "sea_lantern")
    fill(section, -54, -5, -34, -54, -5, 34, "yellow_concrete")

    # ---------------------------------------------------------------
    # 6. Courtyard: paths, orchard trees, benches, flower beds and lights.
    # ---------------------------------------------------------------
    section = "06 — Central courtyard and orchard"
    # Curved walking paths approximated with short overlapping stone segments.
    for i in range(15):
        t = i / 14
        x = round(-30 + 60 * t)
        z = round(-17 + 7 * math.sin(t * math.pi * 2))
        fill(section, x - 1, 0, z - 1, x + 1, 0, z + 1, "smooth_sandstone")
    for i in range(15):
        t = i / 14
        x = round(-18 + 7 * math.sin(t * math.pi * 2))
        z = round(-30 + 60 * t)
        fill(section, x - 1, 0, z - 1, x + 1, 0, z + 1, "smooth_sandstone")

    # Orchard trees with varied spacing and canopy sizes.
    tree_points = []
    for i in range(36):
        angle = 2 * math.pi * i / 36
        radius = 27 + (i % 4) * 2
        x = round(radius * math.cos(angle))
        z = round(radius * math.sin(angle))
        # Keep the central pond, four existing pavilions and cross paths clear.
        if abs(x) < 8 or abs(z) < 8:
            continue
        if abs(abs(x) - 22) < 7 and abs(abs(z) - 20) < 7:
            continue
        if any((x - tx) ** 2 + (z - tz) ** 2 < 36 for tx, tz in tree_points):
            continue
        tree_points.append((x, z))

    for i, (x, z) in enumerate(tree_points):
        height = 4 + (i % 3)
        log = "birch_log[axis=y]" if i % 4 == 0 else "oak_log[axis=y]"
        leaves = "birch_leaves[persistent=true]" if i % 4 == 0 else "oak_leaves[persistent=true]"
        fill(section, x, 1, z, x, height, z, log)
        fill(section, x - 2, height - 1, z - 2,
             x + 2, height + 1, z + 2, leaves)
        setblock(section, x, 1, z + 3, "grass_block")

    # Garden beds around the courtyard.
    for x, z in ((-32, -10), (-26, 10), (26, -10), (32, 10),
                 (-10, -32), (10, -32), (-10, 32), (10, 32)):
        fill(section, x - 2, 0, z - 2, x + 2, 0, z + 2, "coarse_dirt")
        fill(section, x - 1, 1, z - 1, x + 1, 1, z + 1, "moss_block")
        setblock(section, x, 1, z, "flowering_azalea")

    # Benches and low bollard lights around the reflecting pool.
    for x, z, facing in ((0, -10, "south"), (0, 10, "north"),
                         (-10, 0, "east"), (10, 0, "west"),
                         (-8, -8, "south"), (8, -8, "south"),
                         (-8, 8, "north"), (8, 8, "north")):
        fill(section, x - 2, 1, z, x + 2, 1, z, "dark_oak_slab")
        setblock(section, x - 3, 1, z, f"spruce_stairs[facing={facing}]")
        setblock(section, x + 3, 1, z, f"spruce_stairs[facing={facing}]")

    for x, z in ((-16, -16), (0, -18), (16, -16), (-18, 0),
                 (18, 0), (-16, 16), (0, 18), (16, 16),
                 (-30, 0), (30, 0), (0, -30), (0, 30)):
        fill(section, x, 0, z, x, 1, z, "smooth_quartz")
        setblock(section, x, 2, z, "sea_lantern")

    # Rainbow sculpture and its low presentation plinth.
    section = "07 — Rainbow sculpture and courtyard pavilions"
    fill(section, -8, 0, -26, 8, 0, -18, "smooth_stone")
    fill(section, -7, 1, -25, 7, 1, -19, "white_concrete")
    rainbow = [
        (-6, 2, "red_concrete"), (-5, 3, "red_concrete"),
        (-4, 4, "orange_concrete"), (-3, 5, "yellow_concrete"),
        (-2, 6, "lime_concrete"), (-1, 7, "green_concrete"),
        (0, 7, "cyan_concrete"), (1, 7, "light_blue_concrete"),
        (2, 6, "blue_concrete"), (3, 5, "purple_concrete"),
        (4, 4, "magenta_concrete"), (5, 3, "red_concrete"),
        (6, 2, "red_concrete")
    ]
    for x, y, block in rainbow:
        setblock(section, x, y, -22, block)
    for cx, cz in ((-22, -20), (22, -20), (-22, 20), (22, 20)):
        fill(section, cx - 3, 1, cz - 2, cx + 3, 1, cz + 2, "smooth_quartz_slab")
        fill(section, cx - 2, 1, cz - 3, cx + 2, 1, cz + 3, "smooth_quartz_slab")
        setblock(section, cx, 2, cz, "sea_lantern")
        for dx in (-2, 2):
            setblock(section, cx + dx, 1, cz + 4, "dark_oak_slab")

    # ---------------------------------------------------------------
    # 8. Steve Jobs Theater: curved glass, carbon-fibre roof and auditorium.
    # ---------------------------------------------------------------
    section = "08 — Steve Jobs Theater"
    tx, tz = 78, 55
    # Segmented glass cylinder around the existing pavilion.
    circumference = []
    for i in range(32):
        angle = 2 * math.pi * i / 32
        x = tx + round(12 * math.cos(angle))
        z = tz + round(12 * math.sin(angle))
        if (x, z) not in circumference:
            circumference.append((x, z))
    for i, (x, z) in enumerate(circumference):
        fill(section, x, 1, z, x, 4, z, "light_gray_stained_glass")
        if i % 4 == 0:
            fill(section, x, 1, z, x, 5, z, "white_concrete")

    # Carbon-fibre roof: a thin circular disk with a fine outer rim.
    for dz in range(-15, 16):
        half = int(math.sqrt(max(0, 15 * 15 - dz * dz)))
        fill(section, tx - half, 6, tz + dz, tx + half, 6, tz + dz, "black_concrete")
    for i in range(32):
        angle = 2 * math.pi * i / 32
        x = tx + round(16 * math.cos(angle))
        z = tz + round(16 * math.sin(angle))
        setblock(section, x, 6, z, "smooth_quartz_slab")

    # Sunken auditorium, screen, centre aisle and red seating rows.
    fill(section, tx - 9, -4, tz + 2, tx + 9, -4, tz + 15, "black_concrete")
    fill(section, tx - 7, -3, tz + 14, tx + 7, -2, tz + 14, "black_concrete")
    fill(section, tx - 1, -3, tz + 3, tx + 1, -2, tz + 13, "smooth_quartz")
    for row in range(7):
        z = tz + 4 + row
        y = -3 + (row // 3)
        for col in range(-6, 7, 2):
            setblock(section, tx + col, y, z, "red_concrete")
        fill(section, tx - 8, y, z, tx - 7, y, z, "dark_oak_stairs[facing=south]")
        fill(section, tx + 7, y, z, tx + 8, y, z, "dark_oak_stairs[facing=south]")
    fill(section, tx - 10, -2, tz + 1, tx + 10, -2, tz + 1, "gray_concrete")
    fill(section, tx - 2, -1, tz - 1, tx + 2, -1, tz - 1, "smooth_quartz")

    # ---------------------------------------------------------------
    # 9. Visitor Center: Apple Store display tables and cafe.
    # ---------------------------------------------------------------
    section = "09 — Visitor Center and Apple Store"
    vx, vz = 78, -32
    for x in (vx - 7, vx - 3, vx + 3, vx + 7):
        fill(section, x - 1, 1, vz - 1, x + 1, 1, vz + 1, "white_concrete")
        fill(section, x - 1, 2, vz - 1, x + 1, 2, vz + 1, "white_carpet")
        setblock(section, x, 2, vz, "black_concrete")
        setblock(section, x, 3, vz, "sea_lantern")
    fill(section, vx - 8, 1, vz + 4, vx + 8, 1, vz + 4, "dark_oak_slab")
    setblock(section, vx - 6, 1, vz + 6, "spruce_stairs[facing=north]")
    setblock(section, vx - 2, 1, vz + 6, "spruce_stairs[facing=north]")
    setblock(section, vx + 2, 1, vz + 6, "spruce_stairs[facing=north]")
    setblock(section, vx + 6, 1, vz + 6, "spruce_stairs[facing=north]")
    fill(section, vx - 5, 1, vz - 5, vx + 5, 1, vz - 5, "smooth_quartz")
    setblock(section, vx - 4, 2, vz - 5, "smoker")
    setblock(section, vx, 2, vz - 5, "brewing_stand")
    setblock(section, vx + 4, 2, vz - 5, "barrel")
    for x in (vx - 10, vx + 10):
        fill(section, x, 1, vz - 6, x, 4, vz + 6, "white_concrete")
    fill(section, vx - 12, 5, vz - 10, vx + 12, 5, vz + 10, "white_concrete")
    fill(section, vx - 10, 6, vz - 8, vx + 10, 6, vz + 8, "smooth_quartz_slab")
    for x in (vx - 8, vx + 8):
        setblock(section, x, 7, vz, "sea_lantern")

    # ---------------------------------------------------------------
    # 10. Fitness & Wellness Center: gym stations, lockers and court.
    # ---------------------------------------------------------------
    section = "10 — Fitness and sports facilities"
    fx, fz = -78, 18
    # Treadmill rows.
    for z in (-6, -1, 4):
        for x in (-88, -82, -76, -70):
            fill(section, x - 1, 1, fz + z, x + 1, 1, fz + z, "gray_concrete")
            fill(section, x - 1, 2, fz + z, x + 1, 2, fz + z, "black_concrete")
            setblock(section, x, 2, fz + z - 1, "iron_trapdoor")
            setblock(section, x, 2, fz + z + 1, "iron_trapdoor")

    # Weight benches and dumbbell racks.
    for x in (-89, -83, -73, -67):
        fill(section, x - 1, 1, fz + 8, x + 1, 1, fz + 8, "smooth_stone_slab")
        setblock(section, x - 2, 1, fz + 8, "iron_block")
        setblock(section, x + 2, 1, fz + 8, "iron_block")
        fill(section, x - 2, 2, fz + 11, x + 2, 2, fz + 11, "iron_bars")

    # Lockers and yoga/stretching mats.
    fill(section, fx - 15, 1, fz - 8, fx - 15, 3, fz + 8, "gray_concrete")
    for z in range(fz - 6, fz + 7, 3):
        setblock(section, fx - 14, 2, z, "iron_trapdoor")
    for x in (-88, -82, -76, -70):
        fill(section, x - 1, 1, fz + 12, x + 1, 1, fz + 14, "blue_carpet")
    # Outdoor court markings and hoops.
    fill(section, -94, 1, 38, -62, 1, 60, "gray_concrete")
    fill(section, -92, 1, 40, -64, 1, 58, "green_concrete")
    fill(section, -78, 1, 40, -78, 1, 58, "white_concrete")
    fill(section, -92, 1, 49, -64, 1, 49, "white_concrete")
    for x in (-92, -64):
        fill(section, x, 2, 45, x, 5, 45, "iron_bars")
        fill(section, x - 2, 5, 43, x + 2, 5, 47, "white_concrete")
        fill(section, x - 1, 4, 44, x + 1, 4, 46, "iron_bars")

    # ---------------------------------------------------------------
    # 11. Wider campus: orchard rows, paths, benches and low lights.
    # ---------------------------------------------------------------
    section = "11 — Wider campus parkland"
    outer_trees = []
    for i in range(48):
        angle = 2 * math.pi * i / 48
        radius = 76 + (i % 4) * 5
        x = round(radius * math.cos(angle))
        z = round(radius * math.sin(angle))
        # Keep the theatre, Visitor Center, fitness building and arrival road clear.
        if 55 < x < 103 and 34 < z < 82:
            continue
        if 55 < x < 103 and -55 < z < -10:
            continue
        if -105 < x < -55 and -5 < z < 50:
            continue
        if 85 < z < 115:
            continue
        if any((x - tx) ** 2 + (z - tz) ** 2 < 64 for tx, tz in outer_trees):
            continue
        outer_trees.append((x, z))

    for i, (x, z) in enumerate(outer_trees):
        h = 5 + (i % 3)
        log = "birch_log[axis=y]" if i % 5 == 0 else "oak_log[axis=y]"
        leaves = "birch_leaves[persistent=true]" if i % 5 == 0 else "oak_leaves[persistent=true]"
        fill(section, x, 0, z, x, h, z, log)
        fill(section, x - 3, h - 1, z - 3,
             x + 3, h + 1, z + 3, leaves)

    # Park benches and pathway lamps on the approach.
    for x in (-60, -40, -20, 20, 40, 60):
        fill(section, x - 2, 1, 84, x + 2, 1, 84, "dark_oak_slab")
        setblock(section, x, 2, 84, "sea_lantern")
    for x in (-90, -70, 70, 90):
        for z in (-70, 70):
            fill(section, x, 0, z, x, 3, z, "smooth_quartz")
            setblock(section, x, 4, z, "sea_lantern")


def make_commands(origin_x: int, origin_y: int, origin_z: int):
    commands: list[tuple[str, str]] = []

    # Force-load the complete 225x225 site while commands execute.
    x1, z1 = origin_x - 112, origin_z - 112
    x2, z2 = origin_x + 112, origin_z + 112
    commands.append(("Подготовка чанков", f"forceload add {x1} {z1} {x2} {z2}"))

    # Keep every construction operation from the previous Apple Park plan.
    # The geometry is unchanged; only the execution mechanism changes.
    base_count = 0
    for line in BASE_SOURCE.splitlines():
        if not line.strip():
            continue
        if " run " not in line:
            raise ValueError(f"Не удалось разобрать базовую команду: {line}")
        raw = line.split(" run ", 1)[1].strip()
        if not (raw.startswith("fill ") or raw.startswith("setblock ")):
            raise ValueError(f"Неожиданная базовая операция: {raw}")
        commands.append(("Исходная геометрия Apple Park", raw))
        base_count += 1

    build_details()
    commands.extend(DETAILS)

    commands.append(("Завершение", f"forceload remove {x1} {z1} {x2} {z2}"))

    wrapped = []
    for section, raw in commands:
        if raw.startswith("forceload "):
            full = "/" + raw
        else:
            full = (
                f"/execute positioned {origin_x} {origin_y} {origin_z} "
                f"run {raw}"
            )
        if len(full) > CHAT_LIMIT:
            raise ValueError(
                f"Команда длиннее лимита чата ({len(full)} символов): {full}"
            )
        if full.startswith("/fill "):
            pass
        m = re.search(
            r"\bfill\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+"
            r"(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+",
            full
        )
        # Relative fills are checked separately below by parsing their offsets.
        if " fill ~" in full:
            fm = re.search(
                r"\bfill\s+~(-?\d+)\s+~(-?\d+)\s+~(-?\d+)\s+"
                r"~(-?\d+)\s+~(-?\d+)\s+~(-?\d+)\s+",
                full
            )
            if fm:
                v = [int(x) for x in fm.groups()]
                volume = (
                    (abs(v[3] - v[0]) + 1) *
                    (abs(v[4] - v[1]) + 1) *
                    (abs(v[5] - v[2]) + 1)
                )
                if volume > MAX_FILL_BLOCKS:
                    raise ValueError(f"/fill превышает лимит: {volume}")
        wrapped.append((section, full))

    return wrapped, base_count


def main() -> None:
    print("=" * 68)
    print("APPLE PARK — DETAILED MINECRAFT BUILDER")
    print("Minecraft Java 1.21.11 / Fabric | запуск команд через чат")
    print("=" * 68)
    print()
    print("Программа НЕ использует вагонетки, командные блоки или datapack.")
    print("Она отправит короткие команды /fill и /setblock в чат Minecraft.")
    print()
    print("В Minecraft встань в точке, которая будет ЦЕНТРОМ кольца,")
    print("на один блок выше будущего уровня земли. Открой F3 и возьми")
    print("координаты блока земли ПОД ногами.")
    print()
    try:
        origin_x = int(input("X центра (целое число): ").strip())
        origin_y = int(input("Y слоя земли (целое число): ").strip())
        origin_z = int(input("Z центра (целое число): ").strip())
    except ValueError:
        print("Координаты должны быть целыми числами.")
        input("Enter для выхода...")
        return

    try:
        commands, base_count = make_commands(origin_x, origin_y, origin_z)
    except Exception as exc:
        print(f"ОШИБКА ПРОВЕРКИ: {exc}")
        input("Enter для выхода...")
        return

    details_count = len(commands) - base_count - 2
    output = Path(__file__).with_name("ApplePark_commands_generated.txt")
    output.write_text(
        "\n".join(command for _, command in commands) + "\n",
        encoding="utf-8"
    )

    print()
    print(f"Базовых операций исходной постройки: {base_count}")
    print(f"Дополнительных операций детализации: {details_count}")
    print(f"Всего команд чата: {len(commands)}")
    print(f"Максимальная длина команды: {max(len(c) for _, c in commands)}")
    print(f"Файл со всеми командами сохранён: {output}")
    print()
    print("ВАЖНО:")
    print("- Нужны читы в одиночном мире или права OP на сервере.")
    print("- Освободи территорию примерно 225 × 225 блоков.")
    print("- Сделай копию мира. Команды заменяют блоки в зоне строительства.")
    print("- Оставайся в мире и не двигайся во время выполнения.")
    print("- Все команды отправляются от имени игрока через чат.")
    print()
    print("Первые 5 команд:")
    for _, command in commands[:5]:
        print("  " + command)
    print()
    print("Для остановки во время выполнения нажми Ctrl+C в этом окне")
    print("или перемести мышь в левый верхний угол экрана (PyAutoGUI failsafe).")
    print()
    delay_text = input("Пауза между командами в секундах [0.70]: ").strip()
    delay = 0.70 if not delay_text else float(delay_text)
    if delay < 0.45:
        print("Слишком быстро. Минимальная пауза — 0.45 сек.")
        return

    print()
    print("Убедись, что Minecraft открыт в мире, персонаж стоит на месте,")
    print("а окно игры будет активным после обратного отсчёта.")
    if input('Введи START для запуска: ').strip() != "START":
        print("Отменено. Ничего не отправлено.")
        return

    try:
        pyperclip.copy("clipboard test")
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.03
    except Exception as exc:
        print(f"Не удалось подготовить буфер обмена: {exc}")
        return

    print("Переключись в окно Minecraft. Запуск через 10 секунд...")
    for remaining in range(10, 0, -1):
        print(f"{remaining}...")
        time.sleep(1)

    sent = 0
    try:
        for index, (section, command) in enumerate(commands, start=1):
            pyautogui.press("t")
            time.sleep(0.07)
            pyperclip.copy(command)
            pyautogui.hotkey("ctrl", "v")
            time.sleep(0.05)
            pyautogui.press("enter")
            sent += 1
            if index == 1 or index % 20 == 0 or index == len(commands):
                print(f"[{index}/{len(commands)}] {section}")
            time.sleep(delay)
    except KeyboardInterrupt:
        print()
        print("Остановлено пользователем.")
    except pyautogui.FailSafeException:
        print()
        print("Остановлено PyAutoGUI failsafe.")
    except Exception as exc:
        print()
        print(f"Ошибка автоматизации: {exc}")

    print()
    print(f"Отправлено команд: {sent} из {len(commands)}")
    print("Если остановил программу до конца, forceload может остаться включён.")
    print("После завершения проверь мир и сообщения об ошибках в чате.")
    input("Enter для закрытия...")


if __name__ == "__main__":
    main()
