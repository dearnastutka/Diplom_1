import allure

from praktikum.burger import Burger
from data import Data


class TestBurger:
    @allure.title("Новый бургер создаётся без bun и ingredients")
    def test_init_creates_empty_burger(self):
        burger = Burger()
        assert burger.bun is None and burger.ingredients == []

    @allure.title("Метод set_buns устанавливает bun бургеру")
    def test_set_buns_sets_bun(self, mock_bun):
        burger = Burger()
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    @allure.title("Метод add_ingredient добавляет ингредиент в список")
    def test_add_ingredient_adds_to_list(self, mock_filling):
        burger = Burger()
        burger.add_ingredient(mock_filling)
        assert mock_filling in burger.ingredients

    @allure.title("Метод remove_ingredient удаляет ингредиент из списка")
    def test_remove_ingredient_removes_from_list(self, mock_filling):
        burger = Burger()
        burger.add_ingredient(mock_filling)
        burger.remove_ingredient(0)
        assert mock_filling not in burger.ingredients

    @allure.title("Метод move_ingredient меняет порядок ингредиентов")
    def test_move_ingredient_changes_order(self, mock_filling, mock_sauce):
        burger = Burger()
        burger.add_ingredient(mock_filling)
        burger.add_ingredient(mock_sauce)
        burger.move_ingredient(1, 0)
        assert burger.ingredients[0] == mock_sauce

    @allure.title("Метод get_price возвращает сумму двух булок и ингредиентов")
    def test_get_price_returns_total_sum(self, mock_bun, mock_filling, mock_sauce):
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_filling)
        burger.add_ingredient(mock_sauce)
        assert burger.get_price() == Data.burger_sum_price

    @allure.title("Метод get_receipt возвращает корректно сформированный чек")
    def test_get_receipt_returns_formatted_receipt(
        self, mock_bun, mock_sauce, mock_filling
    ):
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        expected_receipt = (
            f"(==== {Data.bun_name} ====)\n"
            f"= {Data.sauce_type.lower()} {Data.sauce_name} =\n"
            f"= {Data.filling_type.lower()} {Data.filling_name} =\n"
            f"(==== {Data.bun_name} ====)\n"
            "\n"
            f"Price: {Data.burger_sum_price}"
        )
        assert burger.get_receipt() == expected_receipt
