from dataclasses import dataclass

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


@dataclass(frozen=True)
class Card:
    number: str
    month: str
    year: str
    owner: str
    cvc: str


APPROVED_CARD = Card("4444 4444 4444 4441", "12", "26", "Ivan Ivanov", "123")
DECLINED_CARD = Card("4444 4444 4444 4442", "12", "26", "Petr Petrov", "321")


class PaymentForm(BasePage):
    """Форма оплаты тура (обычная покупка или покупка в кредит).

    У полей нет data-test-id, поэтому они адресуются по порядку:
    номер карты, месяц, год, владелец, CVC/CVV.
    """

    INPUTS = (By.CSS_SELECTOR, "form input")
    SUBMIT = (By.XPATH, "//form//button[contains(normalize-space(.), 'Продолжить')]")
    NOTIFICATION_TITLE = (By.CSS_SELECTOR, ".notification_visible .notification__title")

    def __init__(self, driver, timeout=25):
        super().__init__(driver, timeout)

    def fill(self, card):
        values = [card.number, card.month, card.year, card.owner, card.cvc]
        fields = self.driver.find_elements(*self.INPUTS)
        for field, value in zip(fields, values):
            field.clear()
            field.send_keys(value)
        return self

    def submit(self):
        self.click(self.SUBMIT)
        return self

    def notification_title(self):
        """Заголовок видимого уведомления: «Успешно» или «Ошибка»."""
        return self.wait.until(
            lambda d: d.find_element(*self.NOTIFICATION_TITLE).text.strip() or False
        )
