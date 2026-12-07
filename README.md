# Голий король: запуск шоу

## Найпростіше
Двічі клацніть `site/index.html`: шоу відкриється в браузері (Chrome, Edge, Firefox). Інтернет потрібен лише для шрифтів.

## Через Python (без встановлення пакетів)
- Windows: двічі клацніть `start.bat`
- Mac/Linux: `./start.command` або `python3 server.py`
Відкриється http://localhost:8080. Адреса «в одній Wi-Fi» дозволяє відкрити шоу з телефона.

## Через Docker
    docker compose up --build
Шоу на http://localhost:8080. Або: `docker build -t golyi-korol .` і `docker run -p 8080:8080 golyi-korol`.

## Як поділитися посиланням в інтернеті
- Netlify Drop (https://app.netlify.com/drop): перетягніть папку `site`, отримаєте посилання.
- GitHub Pages або Cloudflare Pages: завантажте `site/index.html` у репозиторій.
Посилання буде доступне всім, хто його має.

## Керування в шоу
→ / пробіл: далі, ←: назад, F: повний екран, N: нотатки доповідача.
