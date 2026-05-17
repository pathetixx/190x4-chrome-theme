# 190x4 // Command Center — Chrome Theme

> A [Chrome/Chromium](https://www.google.com/chrome/) theme — cyberpunk command-center, gunmetal + red neon. The visual language of [190x4.pw](https://190x4.pw), as a browser theme.

[**English**](#english) · [**Русский**](#русский)

[![version](https://img.shields.io/badge/version-1.2.0-ff1a3a?style=flat-square)](#changelog)
[![Chrome](https://img.shields.io/badge/Chrome%2FChromium-theme-ff1a3a?style=flat-square)](https://developer.chrome.com/docs/extensions/develop/ui/themes)
[![License](https://img.shields.io/badge/license-MIT-ff1a3a?style=flat-square)](../LICENSE)

---

## English

### What it is

A red-neon cyberpunk theme for Chrome. Palette comes straight from the 190x4 logo — gunmetal body, red-neon accents — the same look as my [190x4.pw](https://190x4.pw) hub, applied to the browser chrome.

> Standalone project. It **reuses only the 190x4 design language** (the `--x4-` palette, Orbitron, red neon, hex/scanlines); it is **not** related to the BetterDiscord theme (no shared code or functionality), and **not** affiliated with Google.

### What it customizes

| Surface | Asset | Effect |
| --- | --- | --- |
| Window frame (active) | `frame.png` | dark gradient, hex grid, scanlines, **neon-red glowing top edge** |
| Window frame (inactive) | `frame_inactive.png` | dimmed, muted edge — clearly unfocused |
| Incognito frame | `frame_incognito*.png` | distinct stealth identity: pure black + orange edge |
| Toolbar + active tab | `toolbar.png` | dark panel, faint scanlines, thin red hairline |
| Inactive tabs | `tab_bg.png` | darker than the toolbar so the active tab pops |
| Window controls | `window_control_bg.png` | dark HUD bay + red top accent behind min/max/close |
| Tab strip | `frame_overlay.png` | **glitch `190x4` wordmark** (chromatic aberration + data ticks), centered |
| New Tab Page | `ntp.png` | cyber-samurai watermark, red vignette, hex grid, scanlines, widescreen/ultrawide-safe |
| NTP credit | `ntp_attribution.png` | `190x4 // COMMAND CENTER` badge, bottom-right |
| Colors / tints | `manifest.json` | red active-tab text, red links, red-tinted toolbar icons, dark omnibox |

### Requirements

- Google Chrome / Chromium with **Developer mode**.

### Install (Load unpacked only)

1. `chrome://extensions` → enable **Developer mode** (top-right).
2. **Load unpacked** → select the `chrome-theme/` folder.
3. Applies instantly. Remove via `chrome://settings/appearance` → *Reset to default*.

No `.crx` is shipped: stock Chrome blocks installing off-store `.crx` files, so the only personal-use path is **Load unpacked** (or the Web Store). To move it to another machine, zip the folder, copy the single archive, extract, then Load unpacked the extracted folder.

### Window-width tuning

`frame_overlay` is left-anchored at a fixed pixel offset, so the centered wordmark is positioned for a **2560-wide window, maximized, at 100% Windows scaling** (`WIN_W` in `gen_assets.py`). A different resolution / scaling, or a non-maximized window, shifts it off-center — set `WIN_W` to the maximized window width (monitor px ÷ scaling factor) and regenerate.

### Honest limits

Chrome themes are **static** — no animation or live glow/scanline motion in the chrome; the motion language is baked into the NTP image. Modern Chrome draws its own search box and shortcut tiles on top of the NTP wallpaper, so NTP customization is the wallpaper plus a few colors. Themes cannot style web-page content, the omnibox dropdown, or the min/max/close glyphs. Some color keys (`omnibox_*`, `toolbar_button_icon`) apply only on recent Chromium and are silently ignored elsewhere.

### Rebuild

Inputs are not vendored — the 190x4 logo and the Orbitron font are fetched at build:

```bash
curl -sL -o /tmp/x4logo.png 'https://i.ibb.co/fd9VqZc9/190x4-logo.png'
curl -sL -o /tmp/Orbitron.ttf \
  'https://github.com/google/fonts/raw/main/ofl/orbitron/Orbitron%5Bwght%5D.ttf'
python3 gen_assets.py        # regenerates images/ from the --x4- tokens
```

Palette and every effect live in `gen_assets.py`; edit the token constants at the top to retune.

### Changelog

#### 1.2.0

- First public release.
- Full frame set: active / inactive / incognito / incognito-inactive, neon-red glowing top edge.
- Toolbar and inactive-tab assets tuned so the active tab and omnibox stay readable.
- `window_control_bg`: dark HUD bay with a red top accent.
- `frame_overlay`: glitch `190x4` wordmark centered in the tab strip (tuned for 2560 maximized @ 100%).
- NTP: cyber-samurai watermark, controlled red ambience, edges driven to exactly `#06060a` so the wallpaper stays seamless on 1080p / 1440p / 4K / 21:9 / 32:9.
- Palette and tints wired from the canonical `--x4-` tokens.

---

## Русский

### Что это

Красно-неоновая киберпанк-тема для Chrome. Палитра прямо из логотипа 190x4 — gunmetal-корпус, красные неоновые акценты — тот же вид, что у хаба [190x4.pw](https://190x4.pw), наложенный на интерфейс браузера.

> Самостоятельный проект. **Переиспользует только дизайн-язык 190x4** (палитра `--x4-`, Orbitron, красный неон, hex/scanlines); с BetterDiscord-темой **не связан** (общего кода/функционала нет) и с Google **не аффилирован**.

### Что меняет

| Поверхность | Ассет | Эффект |
| --- | --- | --- |
| Рамка окна (активная) | `frame.png` | тёмный градиент, hex-grid, scanlines, **неоновая красная светящаяся кромка** |
| Рамка окна (неактивная) | `frame_inactive.png` | приглушённая, без неона — явно не в фокусе |
| Incognito-рамка | `frame_incognito*.png` | отдельная stealth-личность: чёрный + оранжевая кромка |
| Тулбар + активная вкладка | `toolbar.png` | тёмная панель, лёгкие scanlines, тонкий красный hairline |
| Неактивные вкладки | `tab_bg.png` | темнее тулбара — активная вкладка выделяется |
| Кнопки окна | `window_control_bg.png` | тёмная HUD-плашка + красная верхняя кромка под ─ ▢ ✕ |
| Стрип вкладок | `frame_overlay.png` | **глитч-«190x4»** (хром. аберрация + дата-тики), по центру |
| Новая вкладка | `ntp.png` | кибер-самурай-вотермарк, красный vignette, hex-grid, scanlines, безопасно на широкоформате/ultrawide |
| Кредит NTP | `ntp_attribution.png` | бейдж `190x4 // COMMAND CENTER`, снизу справа |
| Цвета / тинты | `manifest.json` | красный текст активной вкладки, красные ссылки, красный тинт иконок, тёмный омнибокс |

### Требования

- Google Chrome / Chromium с **Developer mode**.

### Установка (только Load unpacked)

1. `chrome://extensions` → включить **Developer mode** (справа вверху).
2. **Load unpacked** → выбрать папку `chrome-theme/`.
3. Применяется сразу. Снять: `chrome://settings/appearance` → *Сбросить*.

`.crx` не поставляется: stock Chrome не даёт ставить off-store `.crx`, поэтому единственный путь для личного использования — **Load unpacked** (либо Web Store). Для переноса на другую машину: заархивировать папку, скопировать один архив, распаковать, затем Load unpacked распакованной папки.

### Подгонка под ширину окна

`frame_overlay` лево-якорный с фиксированным сдвигом, поэтому центрированная мета настроена под **окно шириной 2560, развёрнутое, масштаб Windows 100%** (`WIN_W` в `gen_assets.py`). Другое разрешение/масштаб или не-развёрнутое окно сдвинут её от центра — поставь `WIN_W` = ширина развёрнутого окна (пиксели монитора ÷ коэффициент масштаба) и пересобери.

### Честные ограничения

Темы Chrome **статичны** — никакой анимации/живого glow/scanline в хроме; движение «запечено» в картинку NTP. Современный Chrome рисует свой поиск и плитки поверх обоев NTP, поэтому кастом NTP = обои плюс несколько цветов. Темой нельзя стилизовать содержимое страниц, выпадашку омнибокса и глифы ─ ▢ ✕. Часть цветовых ключей (`omnibox_*`, `toolbar_button_icon`) применяется только на свежем Chromium и молча игнорируется в остальных.

### Пересборка

Входные данные не вендорятся — логотип 190x4 и шрифт Orbitron тянутся при сборке:

```bash
curl -sL -o /tmp/x4logo.png 'https://i.ibb.co/fd9VqZc9/190x4-logo.png'
curl -sL -o /tmp/Orbitron.ttf \
  'https://github.com/google/fonts/raw/main/ofl/orbitron/Orbitron%5Bwght%5D.ttf'
python3 gen_assets.py        # пересобирает images/ из токенов --x4-
```

Палитра и все эффекты — в `gen_assets.py`; правь константы-токены сверху для перенастройки.

### Changelog

#### 1.2.0

- Первый публичный релиз.
- Полный набор рамок: активная / неактивная / incognito / incognito-inactive, неоновая красная кромка.
- Тулбар и фон неактивных вкладок подогнаны так, чтобы активная вкладка и омнибокс оставались читаемыми.
- `window_control_bg`: тёмная HUD-плашка с красной верхней кромкой.
- `frame_overlay`: глитч-«190x4» по центру стрипа вкладок (настроено под 2560 развёрнутое @ 100%).
- NTP: кибер-самурай-вотермарк, контролируемая красная ambience, края доведены ровно до `#06060a` — обои бесшовны на 1080p / 1440p / 4K / 21:9 / 32:9.
- Палитра и тинты заведены из канонических токенов `--x4-`.
