import pytest
import allure

from data import DataDB


class TestDatabase:
    @allure.title("База инициализируется с 3 булками и 6 ингредиентами")
    def test_init_fills_buns_and_ingredients(self, db):
        assert len(db.available_buns()) == 3 and len(db.available_ingredients()) == 6

    @allure.title("Метод available_buns возвращает корректные булки из базы")
    @pytest.mark.parametrize("bun_index, bun_name, bun_price", DataDB.test_data_buns)
    def test_available_buns_returns_correct_buns(
        self, db, bun_index, bun_name, bun_price
    ):
        buns = db.available_buns()
        assert buns[bun_index].name == bun_name and buns[bun_index].price == bun_price

    @allure.title(
        "Метод available_ingredients возвращает корректные ингредиенты из базы"
    )
    @pytest.mark.parametrize(
        "ing_index, ing_type, ing_name, ing_price", DataDB.test_data_ingredients
    )
    def test_available_ingredients_returns_correct_ingredients(
        self, db, ing_index, ing_type, ing_name, ing_price
    ):
        ingredients = db.available_ingredients()
        assert (
            ingredients[ing_index].name == ing_name
            and ingredients[ing_index].price == ing_price
            and ingredients[ing_index].type == ing_type
        )
