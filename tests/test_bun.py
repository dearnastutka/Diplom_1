import allure

from praktikum.bun import Bun
from data import Data


class TestBun:
    @allure.title("Создание булки сохраняет переданные name, price")
    def test_init_bun_sets_name_and_price(self):
        bun = Bun(Data.bun_name, Data.bun_price)
        assert bun.name == Data.bun_name and bun.price == Data.bun_price

    @allure.title("Метод get_name возвращает name булки")
    def test_get_name_returns_bun_name(self):
        bun = Bun(Data.bun_name, Data.bun_price)
        assert bun.get_name() == Data.bun_name

    @allure.title("Метод get_price возвращает price булки")
    def test_get_price_returns_bun_price(self):
        bun = Bun(Data.bun_name, Data.bun_price)
        assert bun.get_price() == Data.bun_price
