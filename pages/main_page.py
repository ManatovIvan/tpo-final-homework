from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class MainPage(BasePage):
    """Главная страница сервиса «Путешествие дня»."""

    BUY = (By.XPATH, "//button[normalize-space(.)='Купить']")
    BUY_ON_CREDIT = (By.XPATH, "//button[normalize-space(.)='Купить в кредит']")
    FORM_INPUT = (By.CSS_SELECTOR, "form input")

    def open(self, url):
        self.driver.get(url)
        return self

    def buy(self):
        return self._open_form(self.BUY)

    def buy_on_credit(self):
        return self._open_form(self.BUY_ON_CREDIT)

    def _open_form(self, button):
        """Кликает по кнопке, пока форма не появится.

        Страница отрисовывается на сервере, а обработчики привязываются после
        гидратации React: ранний клик по существующей кнопке может потеряться.
        """
        for _ in range(3):
            self.click(button)
            try:
                WebDriverWait(self.driver, 5).until(
                    lambda d: d.find_element(*self.FORM_INPUT)
                )
                return self
            except TimeoutException:
                continue
        raise TimeoutException("Форма оплаты не открылась после клика")
