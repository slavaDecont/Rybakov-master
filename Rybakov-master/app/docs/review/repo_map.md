# Карта репозитория Demo27

**Дата:** 2026-11-25  
**Ревьюер:** Рыбаков С. П.


| Путь | Назначение |
|------|------------|
| `app/` | Основной код Flask-приложения: `__init__.py`, `config.py`, `models.py`, `extensions.py`, `auth.py` |
| `app/api/` | Blueprint'ы API: `auth.py`, `admin.py` |
| `app/views/` | Классовые представления: `base_views.py`, `customer_views.py`, `items_views.py`, `production_orders_views.py`, `customer_orders_views.py`, `specification_views.py`, `note_views.py` |
| `app/services/` | Сервисный слой: `customer_service.py`, `items_service.py`, `production_order_service.py`, `customer_order_service.py` |
| `app/models.py` | SQLAlchemy-модели |
| `app/extensions.py` | Инициализация `db`, `login_manager` |
| `database/` | Скрипты инициализации БД, SQL-схема |
| `docs/` | Документация: `er_diagram.pdf`, отчёты ревью |
| `docs/review/` | Артефакты практики |
| `scripts/` | Вспомогательные скрипты |
| `tests/` | Тесты (pytest) |
| `web/` | HTML-шаблоны Jinja2 |
| `web/static/` | CSS, изображения пазл-капчи |
| `run.py` | Точка входа |
| `requirements.txt` | Зависимости Python |
| `postman_collection.json` | Коллекция Postman |

## Инструкция по запуску

1. `pip install -r requirements.txt`
2. Создать `.env`: