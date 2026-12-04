# The Question — русская локализация

Неофициальный перевод игры **The Question** (Sega Mega Drive / Genesis, движок
[choice4genesis](https://github.com/haroldo-ok/choice4genesis)) на русский язык.
Форк исходников [haroldo-ok/the-question-c4j](https://github.com/haroldo-ok/the-question-c4j).

![Скриншот](images/screenshot.png)

## Что переведено

- Весь текст игры: диалоги, варианты выбора, «Плохая концовка» и «Хорошая концовка».
- Заголовок ROM: `The Question [RUS]`.
- Встроенный кириллический шрифт 8×8 (Unscii) вместо шрифта движка.

## Что осталось без перевода

- Озвучка — в игре используются готовые английские WAV-клипы, они не переведены.
- Служебные строки движка (например, номер версии) — в игре не отображаются.

## Готовый ROM

`builds/The Question [RUS].gen` — запускается в эмуляторах (BlastEm, Picodrive,
Genesis Plus GX) и на консолях.

## Установка на консоль

1. Скопируйте `The Question [RUS].gen` (или соберите ZIP) в папку
   `Roms/Mega Drive (MD)` на карте.
2. Обложку `images/cover.png` положите в `Roms/Mega Drive (MD)/.media/`
   под именем `The Question [RUS].png`.
3. Запустите игру из меню **Mega Drive (MD)**.

## Сборка

Требуется Python 3 + Pillow (`pip install pillow`), Node.js, SGDK 1.70 и ImageMagick.

```bat
py tools\rusify.py
node <путь к choice4genesis>\index.js transpile the-question --project-dir build --sgdk-dir <путь к SGDK> --imagemagick-dir <путь к ImageMagick> -- compile
```

`rusify.py` собирает `build/the-question/project/`: переводит кириллицу в
кодировку движка и генерирует `rusfont.png`. Готовый ROM появится в
`build/the-question/out/rom.bin`.

Если заданы переменные окружения `C4J_ENGINE`, `SGDK_DIR` и `IM_DIR`,
достаточно запустить `compile.bat`.

## Как устроен перевод

- Движок рисует текст через VDP-шрифт из 96 глифов (ASCII 32–127), поэтому
  кириллица занимает латинские слоты: `А → A`, `Б → B`, …, `Ё → {`, `ё → &`.
  Полная таблица — в `tools/rusify.py`.
- Исходники сценариев в `project/*.choice` — обычный русский текст в UTF-8.
  Кодировка движка получается на этапе сборки, поэтому в репозитории текст
  остаётся читаемым.
- Шрифт: Unscii-8 (Viznut, public domain), 8×8, 96 глифов.
- Звук и графика — оригинальные, из репозитория игры.

## Известные особенности

- Кириллица занимает латинские слоты, поэтому в самом ROM текст хранится в
  «латинской» кодировке — в игре он отображается корректно.
- Длинные реплики движок переносит по словам и разбивает на страницы, поэтому
  перевод можно не подгонять под длину оригинала.
- Озвучка остаётся английской.
- Шрифт заменяет латиницу целиком, поэтому английские служебные надписи
  движка (если появятся) будут выглядеть как кириллица.

## Структура репозитория

```
project/   сценарии .choice (по-русски), графика, звук, оригинальный шрифт
tools/     rusify.py — конвертер и сборка шрифта; unscii-8.hex — исходные глифы
builds/    готовый ROM
images/    скриншот и обложка
```

## Благодарности

- Оригинальная игра **The Question** — её авторам.
- Порт на Mega Drive и движок [choice4genesis](https://github.com/haroldo-ok/choice4genesis) —
  Haroldo de Oliveira Pinheiro.
- Озвучка — [Cicifyre](https://cicifyre.itch.io/free-voice-clips-pack-bright-female).
- Шрифт — [Unscii](https://viznut.fi/unscii/) (Viznut), public domain.

## Лицензия

MIT — см. файл `LICENSE`. Оригинал © 2022 Haroldo de Oliveira Pinheiro,
перевод © 2026 Mr712.
