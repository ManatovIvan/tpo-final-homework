from pages.main_page import MainPage
from pages.payment_form import APPROVED_CARD, DECLINED_CARD, PaymentForm


def last_order(db):
    with db.cursor() as cursor:
        cursor.execute(
            "SELECT payment_id, credit_id FROM order_entity ORDER BY created DESC LIMIT 1"
        )
        return cursor.fetchone()


def test_credit_purchase_is_saved_as_credit(driver, base_url, db):
    """Покупка в кредит должна сохраняться в заказе как credit_id."""
    MainPage(driver).open(base_url).buy_on_credit()
    form = PaymentForm(driver).fill(APPROVED_CARD).submit()

    assert form.notification_title() == "Успешно"
    payment_id, credit_id = last_order(db)
    assert credit_id is not None, (
        f"Покупка в кредит сохранена как обычный платёж: payment_id={payment_id}, credit_id=None"
    )


def test_declined_card_on_credit_shows_error(driver, base_url):
    """Отклонённая карта при покупке в кредит не должна давать «Успешно»."""
    MainPage(driver).open(base_url).buy_on_credit()
    form = PaymentForm(driver).fill(DECLINED_CARD).submit()

    assert form.notification_title() == "Ошибка"
