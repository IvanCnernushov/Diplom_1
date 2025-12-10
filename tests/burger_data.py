from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

PRICE_TEST_DATA = [
    (100, [50, 75], 325),
    (0, [10, 20], 30),
    (50, [], 100),
    (200, [150], 550),
]

RECEIPT_TEST_DATA = [
    (
        "black bun",
        [INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING],
        ["hot sauce", "cutlet"],
        ["(==== black bun ====)", "= sauce hot sauce =", "= filling cutlet =", "Price:"],
    ),
    (
        "white bun",
        [INGREDIENT_TYPE_SAUCE],
        ["sour cream"],
        ["(==== white bun ====)", "= sauce sour cream =", "Price:"],
    ),
]