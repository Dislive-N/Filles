#!/usr/bin/env python3
"""Install the original Minecraft 1.21.11 command-block chain by typing commands in chat.

The script does not rewrite the castle/build commands. It reads the original
place.mcfunction, installs the chain blocks first, then the impulse starter,
then the button. The player should remain still while it runs.
"""

from __future__ import annotations

import argparse
import io
import re
import time
import urllib.request
import zipfile
from pathlib import Path

# Same placement offset used for the already prepared chain structure.
ANCHOR_X = 55
ANCHOR_Y = 0
ANCHOR_Z = 10
DEFAULT_DELAY = 0.40
COUNTDOWN_SECONDS = 8

SOURCE_FILE = Path(__file__).with_name("place.mcfunction")
SOURCE_ARCHIVE_URL = (
    "https://raw.githubusercontent.com/Dislive-N/Filles/main/"
    "minecraft/commandblock_builder_1.21.11.zip"
)
SOURCE_ARCHIVE_ENTRY = "data/commandbuild/function/place.mcfunction"


def load_source_text() -> str:
    # Use a local copy if present. Otherwise fetch the original command list from GitHub.
    if SOURCE_FILE.is_file():
        return SOURCE_FILE.read_text(encoding="utf-8")
    request = urllib.request.Request(
        SOURCE_ARCHIVE_URL, headers={"User-Agent": "Minecraft-Command-Chain-Runner/1.0"}
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        archive_bytes = response.read()
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as archive:
        try:
            data = archive.read(SOURCE_ARCHIVE_ENTRY)
        except KeyError as error:
            raise ValueError("В исходном архиве не найден place.mcfunction.") from error
    return data.decode("utf-8")


def load_commands() -> list[str]:
    lines = [line.strip() for line in load_source_text().splitlines() if line.strip()]
    if len(lines) != 340:
        raise ValueError(f"Ожидалось ровно 340 исходных строк, найдено: {len(lines)}")

    first_pattern = re.compile(
        r'^setblock ~0 ~21 ~0 minecraft:repeating_command_block\[facing=east\]'
        r'\{auto:1b,Command:".+"\}$'
    )
    if not first_pattern.match(lines[0]):
        raise ValueError("Первая исходная команда не совпадает с ожидаемым стартовым блоком.")

    # The 337 middle lines are original chain command blocks and are kept byte-for-byte.
    chain_pattern = re.compile(
        r'^setblock ~-?\d+ ~21 ~-?\d+ minecraft:chain_command_block\[facing=(east|west|north|south)\]'
        r'\{auto:1b,Command:".+"\}$'
    )
    for number, line in enumerate(lines[1:338], start=2):
        if not chain_pattern.match(line):
            raise ValueError(f"Неожиданный формат исходной строительной команды №{number}.")

    # The source's two final rows were technical no-op + old cleanup.
    if "commandbuild_never_exists" not in lines[338] or "fill ~ ~ ~ ~16 ~ ~-19 air" not in lines[339]:
        raise ValueError("Последние две технические строки исходника не совпадают с ожидаемыми.")
    return lines


def make_setup_commands(source: list[str]) -> list[str]:
    prefix = f"execute positioned ~{ANCHOR_X} ~{ANCHOR_Y} ~{ANCHOR_Z} run "

    # Install all 337 original chain blocks first. The impulse starter is withheld
    # so the chain cannot begin while its blocks are still being placed.
    commands = [prefix + line for line in source[1:338]]

    # Replace the no-op at x=1,z=19 with a final chain block that removes the full
    # temporary row, including the button at x=-1,z=0 and the starter at x=0,z=0.
    cleanup = (
        'setblock ~1 ~21 ~19 minecraft:chain_command_block[facing=west]'
        '{auto:1b,Command:"fill ~-2 ~ ~ ~15 ~ ~-19 air"}'
    )
    commands.append(prefix + cleanup)

    # Convert only the first original repeating block into a button-powered impulse block.
    starter = source[0].replace(
        "minecraft:repeating_command_block", "minecraft:command_block", 1
    ).replace("{auto:1b,", "{auto:0b,", 1)
    commands.append(prefix + starter)

    button = (
        "setblock ~-1 ~21 ~0 "
        "minecraft:stone_button[face=wall,facing=west,powered=false]"
    )
    commands.append(prefix + button)
    return commands


def send_to_minecraft(commands: list[str], delay: float) -> None:
    try:
        import pyautogui
        import pyperclip
    except ImportError:
        print("Не установлены библиотеки. Выполни: py -m pip install pyautogui pyperclip")
        raise SystemExit(1)

    print(f"Будет отправлено {len(commands)} команд.")
    print("Переключись в окно Minecraft и не двигайся до окончания.")
    print(f"Старт через {COUNTDOWN_SECONDS} секунд. Для отмены перед стартом нажми Ctrl+C здесь.")
    for seconds_left in range(COUNTDOWN_SECONDS, 0, -1):
        print(f"{seconds_left}...", flush=True)
        time.sleep(1)

    pyautogui.FAILSAFE = True  # Move mouse to the top-left corner to abort.
    pyautogui.PAUSE = 0.03
    try:
        for index, command in enumerate(commands, start=1):
            # Chat must be closed before starting.
            pyautogui.press("t")
            time.sleep(0.08)
            pyperclip.copy("/" + command)
            pyautogui.hotkey("ctrl", "v")
            pyautogui.press("enter")
            if index % 10 == 0 or index == len(commands):
                print(f"Отправлено: {index}/{len(commands)}", flush=True)
            time.sleep(delay)
    except pyautogui.FailSafeException:
        print("Остановлено аварийно: мышь перемещена в левый верхний угол.")
        print("В мире могла остаться частично установленная цепочка.")
        return
    print("Готово. Цепочка установлена; нажми кнопку рядом с первым стартовым блоком.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Установщик командной цепочки Minecraft Java 1.21.11")
    parser.add_argument("--delay", type=float, default=DEFAULT_DELAY,
                        help=f"пауза между командами в секундах (по умолчанию {DEFAULT_DELAY})")
    parser.add_argument("--dry-run", action="store_true",
                        help="не отправлять команды; сохранить их в generated_setup_commands.txt")
    args = parser.parse_args()
    if args.delay < 0.15:
        print("Слишком маленькая задержка. Используй 0.15 секунды или больше.")
        return 2

    try:
        source = load_commands()
        commands = make_setup_commands(source)
    except (OSError, ValueError) as error:
        print(f"Ошибка: {error}")
        return 1

    if len(commands) != 340:
        print(f"Ошибка проверки: ожидалось 340 команд установки, получено {len(commands)}.")
        return 1

    if args.dry_run:
        output = Path(__file__).with_name("generated_setup_commands.txt")
        output.write_text("\n".join("/" + command for command in commands) + "\n", encoding="utf-8")
        print(f"Проверка пройдена. Сформировано {len(commands)} команд: {output}")
        return 0

    print("Место установки: примерно X+55, Z+10, Y+21 относительно текущей позиции игрока.")
    print("Убедись, что там пусто, читы включены, а чат Minecraft закрыт.")
    if input("Для продолжения напиши INSTALL: ").strip() != "INSTALL":
        print("Отменено.")
        return 0
    send_to_minecraft(commands, args.delay)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
