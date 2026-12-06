# Итоговое домашнее задание по тестированию ПО

Тестирование веб-сервиса «Путешествие дня» (покупка тура по дебетовой карте и в кредит), ручные баг-репорты и автотесты на Pytest + Selenium.

## Структура репозитория

```
.
├── docker-compose.yml       # MySQL, gate-simulator и aqa-shop
├── service/                 # файлы из архива final_hw_service.zip
│   ├── aqa-shop.jar
│   ├── application.properties
│   └── gate-simulator/
├── pages/                   # Page Object
├── tests/                   # автотесты
├── docs/issues/             # баг-репорты для GitHub Issues
├── artifacts/               # скриншоты, которые автотесты сохраняют при падении
└── .github/workflows/ci.yml # CI на GitHub Actions
```

## Запуск сервиса

```bash
docker compose up -d
```

Поднимаются три контейнера: MySQL (3306), gate-simulator (9999) и приложение (8080). После старта сервис открывается на http://localhost:8080.

Остановка:

```bash
docker compose down -v
```

## Запуск автотестов

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```

Нужен установленный Google Chrome: Selenium Manager сам подберёт драйвер. Параметры окружения можно переопределить переменными `BASE_URL`, `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`.

## Найденные дефекты

1. [Покупка в кредит сохраняется как обычный платёж](docs/issues/issue-01-credit-saved-as-payment.md)
2. [Отклонённая карта в кредите показывает «Успешно»](docs/issues/issue-02-credit-declined-shows-success.md)

На каждый дефект есть падающий автотест. Именно поэтому сборка в CI красная: тесты фиксируют текущее некорректное поведение сервиса.
