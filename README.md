# CASAVISION — сайт

> Как вносить правки самостоятельно: **[ИНСТРУКЦИЯ.md](ИНСТРУКЦИЯ.md)**. Инструкция для Claude Code: [CLAUDE.md](CLAUDE.md).

Статичный сайт креативного ателье CASAVISION (Дубай), только на английском. Публикуется через GitHub Pages на домене https://www.casavisiondesign.com

## Страницы
- `index.html` — главная: обложка с видео → проекты (сетка 2×3) → услуги → как мы работаем → контакт с формой → подвал.
- `about.html` — об ателье и «What we believe in».
- `fragments-de-paris.html`, `the-hold.html`, `confesso-milano.html`, `velvet-meadow.html`, `sliceit.html`, `sensorial-dive.html` — кейсы: фото → бриф / идея / результат → галерея → «Start a similar project» → следующий проект.
- `ru/*.html` — переадресация со старых русских страниц на английские.

## Как править
Все тексты, ссылки и данные проектов лежат в `tools/build.py`. После правки:
```
python3 tools/build.py
```
- Форма заявки открывает WhatsApp на номере `WA_NUMBER` (в `tools/build.py`) с заполненным сообщением.
- Стили: `assets/css/site.css`, скрипты: `assets/js/site.js`.
- Картинки: `assets/img/<проект>/*.webp`, превью для соцсетей: `assets/og/`.
