#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
rusify.py — подготовка русской версии The Question к сборке.

Движок choice4genesis рисует текст шрифтом из 96 глифов (ASCII 32..127),
поэтому кириллица выводится через подмену латинских слотов. Скрипт:

  1) читает русские сценарии project/*.choice;
  2) переводит кириллицу в кодировку движка;
  3) собирает кириллический шрифт rusfont.png из tools/unscii-8.hex;
  4) складывает готовое дерево в build/the-question/project/.

Запуск из корня репозитория:

    py tools/rusify.py

Требуется Python 3.8+ и Pillow (pip install pillow).
"""

import os
import re
import shutil

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(ROOT, 'project')
TARGET = os.path.join(ROOT, 'build', 'the-question', 'project')
GLYPHS_FILE = os.path.join(ROOT, 'tools', 'unscii-8.hex')
PALETTE_SOURCE = os.path.join(SOURCE, 'damieng.com - Hourglass font.png')

# Кириллица -> ASCII-слоты движка.
# Первые 26 букв алфавита занимают латинские буквы, остальные — знаки,
# которые в тексте игры не встречаются.
UPPERCASE = 'АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩ'
LOWERCASE = 'абвгдежзийклмнопрстуфхцчшщ'
EXTRA_UPPER = {'Ъ': '[', 'Ы': ']', 'Ь': '^', 'Э': '_', 'Ю': '`', 'Я': '{', 'Ё': '}'}
EXTRA_LOWER = {'ъ': '|', 'ы': '~', 'ь': '@', 'э': '#', 'ю': '$', 'я': '%', 'ё': '&'}

CYRILLIC_TO_ASCII = {}
for index, char in enumerate(UPPERCASE):
    CYRILLIC_TO_ASCII[char] = chr(ord('A') + index)
for index, char in enumerate(LOWERCASE):
    CYRILLIC_TO_ASCII[char] = chr(ord('a') + index)
CYRILLIC_TO_ASCII.update(EXTRA_UPPER)
CYRILLIC_TO_ASCII.update(EXTRA_LOWER)

ASCII_TO_CYRILLIC = {slot: char for char, slot in CYRILLIC_TO_ASCII.items()}

REPLACEMENTS = {'\u2014': '-', '\u2013': '-'}


def convert_line(line, filename, number):
    """Переводит строку сценария в кодировку движка."""
    result = []
    for char in line:
        if char in CYRILLIC_TO_ASCII:
            result.append(CYRILLIC_TO_ASCII[char])
        elif '\u0400' <= char <= '\u04FF':
            raise SystemExit(
                '%s:%d: для символа %r нет соответствия в таблице' % (filename, number, char)
            )
        elif char in REPLACEMENTS:
            result.append(REPLACEMENTS[char])
        elif char == '\u2026':
            result.append('...')
        else:
            result.append(char)
    return ''.join(result)


def convert_script(text, filename):
    lines = text.split('\n')
    converted = []
    for number, line in enumerate(lines, start=1):
        if any('\u0400' <= char <= '\u04FF' for char in line):
            converted.append(convert_line(line, filename, number))
        else:
            converted.append(line)
    return '\n'.join(converted)


def load_glyphs():
    """Читает 8x8-глифы из формата Unscii HEX."""
    glyphs = {}
    with open(GLYPHS_FILE, encoding='ascii') as source:
        for line in source:
            match = re.match(r'^([0-9A-Fa-f]{5}):([0-9A-Fa-f]+)$', line.strip())
            if not match:
                continue
            data = bytes.fromhex(match.group(2))
            if len(data) == 8:
                glyphs[int(match.group(1), 16)] = data
    if not glyphs:
        raise SystemExit('не удалось прочитать глифы: %s' % GLYPHS_FILE)
    return glyphs


def build_font(path):
    """Собирает 256x24 PNG: 96 глифов, кириллица в нужных ASCII-слотах."""
    glyphs = load_glyphs()

    if os.path.exists(PALETTE_SOURCE):
        palette = Image.open(PALETTE_SOURCE).getpalette()
    else:
        palette = [0, 0, 0, 48, 48, 63, 255, 255, 255]

    image = Image.new('P', (256, 24))
    image.putpalette(palette)
    pixels = image.load()

    for code in range(32, 128):
        char = ASCII_TO_CYRILLIC.get(chr(code), chr(code))
        glyph = glyphs.get(ord(char)) or glyphs[ord('?')]
        cell = code - 32
        left = (cell % 32) * 8
        top = (cell // 32) * 8
        for y in range(8):
            row = glyph[y]
            for x in range(8):
                pixels[left + x, top + y] = 2 if row & (0x80 >> x) else 1

    image.save(path)


def main():
    if not os.path.isdir(SOURCE):
        raise SystemExit('нет папки project/: %s' % SOURCE)

    if os.path.isdir(TARGET):
        shutil.rmtree(TARGET)
    os.makedirs(TARGET)

    scripts = 0
    for name in sorted(os.listdir(SOURCE)):
        source = os.path.join(SOURCE, name)
        target = os.path.join(TARGET, name)
        if os.path.isdir(source):
            shutil.copytree(source, target)
        elif name.endswith('.choice'):
            with open(source, encoding='utf-8') as handle:
                text = handle.read().replace('\r\n', '\n').replace('\r', '\n')
            with open(target, 'w', encoding='ascii', newline='\n') as handle:
                handle.write(convert_script(text, name))
            scripts += 1
        else:
            shutil.copy2(source, target)

    build_font(os.path.join(TARGET, 'rusfont.png'))

    print('готово: %d сценариев, шрифт rusfont.png' % scripts)
    print('каталог сборки: %s' % TARGET)


if __name__ == '__main__':
    main()
