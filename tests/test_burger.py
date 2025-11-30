import pytest
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestBurger:

    def test_set_buns(self):
        burger = Burger()
        mock_bun = Mock(spec=Bun)
        
        burger.set_buns(mock_bun)
        
        assert burger.bun == mock_bun

    def test_add_ingredient(self):
        burger = Burger()
        mock_ingredient = Mock(spec=Ingredient)
        
        burger.add_ingredient(mock_ingredient)
        
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient

    def test_remove_ingredient(self):
        burger = Burger()
        mock_ingredient1 = Mock(spec=Ingredient)
        mock_ingredient2 = Mock(spec=Ingredient)
        
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        burger.remove_ingredient(0)
        
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient2

    def test_move_ingredient(self):
        burger = Burger()
        mock_ingredient1 = Mock(spec=Ingredient)
        mock_ingredient2 = Mock(spec=Ingredient)
        mock_ingredient3 = Mock(spec=Ingredient)
        
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        burger.add_ingredient(mock_ingredient3)
        burger.move_ingredient(0, 2)
        
        assert burger.ingredients[0] == mock_ingredient2
        assert burger.ingredients[1] == mock_ingredient3
        assert burger.ingredients[2] == mock_ingredient1

    @pytest.mark.parametrize("bun_price,ingredients_prices,expected", [
        (100, [50, 75], 325),  
        (0, [10, 20], 30),     
        (50, [], 100),         
        (200, [150], 550),     
    ])
    def test_get_price_with_parametrization(self, bun_price, ingredients_prices, expected):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = bun_price
        
        mock_ingredients = []
        for price in ingredients_prices:
            mock_ingredient = Mock()
            mock_ingredient.get_price.return_value = price
            mock_ingredients.append(mock_ingredient)
        
        burger.set_buns(mock_bun)
        for ingredient in mock_ingredients:
            burger.add_ingredient(ingredient)
        
        assert burger.get_price() == expected

    def test_get_price_with_mocks(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = 100
        
        mock_ingredient1 = Mock()
        mock_ingredient1.get_price.return_value = 50
        mock_ingredient2 = Mock()
        mock_ingredient2.get_price.return_value = 75
        
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        
        assert burger.get_price() == 325  

    @pytest.mark.parametrize("bun_name,ingredient_types,ingredient_names,expected_patterns", [
        ("black bun", [INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING], ["hot sauce", "cutlet"], 
         ["(==== black bun ====)", "= sauce hot sauce =", "= filling cutlet =", "Price:"]),
        ("white bun", [INGREDIENT_TYPE_SAUCE], ["sour cream"], 
         ["(==== white bun ====)", "= sauce sour cream =", "Price:"]),
    ])
    def test_get_receipt_with_parametrization(self, bun_name, ingredient_types, ingredient_names, expected_patterns):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = bun_name
        mock_bun.get_price.return_value = 100
        
        mock_ingredients = []
        for i in range(len(ingredient_types)):
            mock_ingredient = Mock()
            mock_ingredient.get_type.return_value = ingredient_types[i]
            mock_ingredient.get_name.return_value = ingredient_names[i]
            mock_ingredient.get_price.return_value = 50
            mock_ingredients.append(mock_ingredient)
        
        burger.set_buns(mock_bun)
        for ingredient in mock_ingredients:
            burger.add_ingredient(ingredient)
        
        receipt = burger.get_receipt()
        
        for pattern in expected_patterns:
            assert pattern in receipt

    def test_get_receipt_with_mocks(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = "red bun"
        mock_bun.get_price.return_value = 150
        
        mock_sauce = Mock()
        mock_sauce.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_sauce.get_name.return_value = "chili sauce"
        mock_sauce.get_price.return_value = 100
        
        mock_filling = Mock()
        mock_filling.get_type.return_value = INGREDIENT_TYPE_FILLING
        mock_filling.get_name.return_value = "dinosaur"
        mock_filling.get_price.return_value = 200
        
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        
        receipt = burger.get_receipt()
        
        assert "(==== red bun ====)" in receipt
        assert "= sauce chili sauce =" in receipt
        assert "= filling dinosaur =" in receipt
        assert "Price: 600" in receipt  