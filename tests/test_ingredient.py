import allure

from praktikum.ingredient import Ingredient
from data import Data


class TestBun:
    @allure.title("Создание ингредиента сохраняет ingredient_type, name, price")
    def test_init_ingredient_sets_type_name_price(self):
        ing = Ingredient(Data.sauce_type, Data.sauce_name, Data.sauce_price)
        assert (
            ing.type == Data.sauce_type
            and ing.name == Data.sauce_name
            and ing.price == Data.sauce_price
        )

    @allure.title("Метод get_name возвращает name ингредиента")
    def test_get_name_returns_ingredient_name(self):
        ing = Ingredient(Data.sauce_type, Data.sauce_name, Data.sauce_price)
        assert ing.get_name() == Data.sauce_name

    @allure.title("Метод get_price возвращает price ингредиента")
    def test_get_price_returns_ingredient_price(self):
        ing = Ingredient(Data.sauce_type, Data.sauce_name, Data.sauce_price)
        assert ing.get_price() == Data.sauce_price

    @allure.title("Метод get_type возвращает name ингредиента")
    def test_get_type_returns_ingredient_type(self):
        ing = Ingredient(Data.sauce_type, Data.sauce_name, Data.sauce_price)
        assert ing.get_type() == Data.sauce_type
