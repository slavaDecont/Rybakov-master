# Отчёт по логике, работе с БД и тестам

**Дата:** 2026-11-25  
**Ревьюер:** Рыбаков С.П.

## 1. Маршруты и обработчики

| Файл:строка | Замечание | Приоритет | Предложение |
|-------------|-----------|-----------|-------------|
| app/api/auth.py | `/register` принимает `role` | Критично | Жёсткая роль (исправлено) |
| app/api/auth.py | Нет проверки пустых логина/пароля | Важно | Добавить проверку |
| app/views/customer_views.py | `CustomersService()` — NameError | Критично | `CustomerService` |
| app/views/customer_views.py | `get(self, customer_id)` vs `<int:client_id>` | Критично | Переименовать параметр |
| app/views/customer_orders_views.py | `order.countreparties_id` | Критично | `order.customer_id` |
| app/views/production_orders_views.py | `from app.views.base_view` — файла нет | Критично | `from app.views import BaseAPIView` |
| app/views/production_orders_views.py | `date.fromisoformat` без try/except | Важно | Обработать ValueError |
| run.py | `app.run(..., debug=True)` | Критично | Управлять через env |

## 2. Работа с базой данных

| Файл | Замечание | Приоритет | Предложение |
|------|-----------|-----------|-------------|
| database/queries.py | Проверить параметризацию SQL | Критично | `execute("... WHERE id = %s", (id,))` |
| app/config.py | Пароль БД по умолчанию | Критично | env-переменная (исправлено) |
| app/config.py | SECRET_KEY по умолчанию | Критично | env-переменная (исправлено) |
| database/schema.sql | Сверить с `docs/er_diagram.pdf` | Важно | Отметить расхождения |

## 3. Тесты

- `pytest tests/ -v`: результат — …
- Нет тестов для `/api/admin/users` (POST/PUT/DELETE).
- Нет теста для `/api/sales-orders/<id>/cost-calculation`.
- Нет негативных тестов.

## 4. Логика фронтенда

- `web/customer.html`: `loadCustomers()` вместо `loadCustomer()`.
- `web/customer.html`: `id="customersTableBody"` ↔ `CustomerTableBody`.
- `web/customer.html`: `id="ordName"` ↔ `cusName`.
- `web/product_orders.html`: вложенный `<div class="form-group">`.
- `web/admin_dashboard.html`: нет `response.ok` перед `response.json()`.

## Вывод

Критичные: `debug=True`, повышение привилегий через `/register` (исправлено), `NameError` в `customer_views.py`, `AttributeError` в `customer_orders_views.py`, неверный импорт `base_view`.