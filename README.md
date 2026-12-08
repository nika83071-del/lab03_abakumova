# Лабораторная работа №3 

## Описание
Проект демонстрирует работу с Git и инкапсуляцию на примере класса `BankAccount`.

## Класс BankAccount
Моделирует банковский счёт для расчёта процентов, пополнения, снятия и перевода средств.

### Атрибуты
- `account_holder` (public) — владелец счёта
- `_bank_name` (protected) — название банка
- `__balance` (private) — баланс
- `__pin` (private) — PIN-код
- `__interest_rate` (private) — процентная ставка
- `__is_active` (private) — статус счёта

### Инварианты
- `balance >= 0`
- `pin` — ровно 4 цифры
- `interest_rate` от 0 до 100%
- `bank_name` — непустая строка

### Методы
- `deposit(amount, pin)` — внесение средств
- `withdraw(amount, pin)` — снятие средств
- `transfer(target, amount, pin)` — перевод на другой счёт
- `calculate_interest(months, capitalization)` — расчёт итоговой суммы
- `calculate_profit(months, capitalization)` — расчёт прибыли
- `apply_vip_bonus(pin)` — бонус для VIP-клиентов
- `block()` / `unblock(pin)` — блокировка/разблокировка
- `compare_with(other)` — сравнение с другим счётом

## Формулы
- **Простые проценты**: `S = S₀ × (1 + r × n)`
- **Сложные проценты (капитализация)**: `S = S₀ × (1 + r)^n`
- **Прибыль**: `P = S - S₀`

## Запуск
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python bank_account.py