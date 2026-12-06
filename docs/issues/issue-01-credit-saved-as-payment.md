# Покупка в кредит сохраняется как обычный платёж

## Что? Где? Когда?
- **Что:** заказ, оформленный через «Купить в кредит», попадает в базу как обычный платёж: `order_entity.payment_id` заполнен, `order_entity.credit_id` пустой, а запрос к эмулятору банка уходит на `/payment` вместо `/credit`.
- **Где:** главная страница сервиса (http://localhost:8080), сценарий «Купить в кредит».
- **Когда:** 06.12.2026, при оплате картой `4444 4444 4444 4441`.

## Шаги воспроизведения
1. Открыть http://localhost:8080.
2. Нажать «Купить в кредит».
3. Заполнить форму: карта `4444 4444 4444 4441`, месяц `12`, год `26`, владелец `Ivan Ivanov`, CVC `123`.
4. Нажать «Продолжить».
5. Дождаться уведомления, затем проверить логи gate-simulator и таблицы `order_entity`, `payment_entity`, `credit_request_entity`.

## Фактический результат
- В логах gate-simulator: `Incoming request: /payment {"number":"4444 4444 4444 4441",...}`.
- Последняя запись в `order_entity`: `payment_id` заполнен, `credit_id` = `NULL`.
- Операция фиксируется в `payment_entity`, как при обычной оплате.

## Ожидаемый результат
Запрос уходит на `/credit`, в `order_entity` заполнен `credit_id`, а результат кредита хранится в `credit_request_entity`.

## Окружение
- macOS 27.2.1
- Google Chrome 158.0.8127.37
- Selenium 4.54.0, Pytest 9.2.0
- Сервис aqa-shop.jar на OpenJDK 17 (контейнер), MySQL 8.0, gate-simulator (Node 18)

## Скриншот
![Скриншот](../artifacts/test_credit_purchase_is_saved_as_credit.png)

Автотест: `tests/test_checkout.py::test_credit_purchase_is_saved_as_credit`.
