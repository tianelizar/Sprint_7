import pytest
import allure
from order_methods import OrderMethods

class TestOrders:

    @pytest.mark.parametrize("colors", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    @allure.title('Создание заказа с разными цветами самоката')
    def test_create_order_with_colors(self, order_setup, colors):
        order_data, created_order = order_setup
        order_data["color"] = colors

        response = OrderMethods.create_order(order_data)

        created_order.update(response.json())

        with allure.step('Проверить код ответа и наличие track'):
            assert response.status_code == 201, f"Ожидался код 201, получен {response.status_code}"
            assert "track" in response.json(), "В теле ответа отсутствует track"

    @allure.title('Получение списка заказов без courierId')
    def test_get_orders_list(self):
        with allure.step('Запросить список заказов без параметров'):
            response = OrderMethods.get_orders()
        
        with allure.step('Проверить, что код ответа 200'):
            assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"
        
        with allure.step('Проверить, что в теле есть ключ orders и он список'):
            json_resp = response.json()
            assert "orders" in json_resp, "В ответе нет ключа orders"
            assert isinstance(json_resp["orders"], list), "Поле orders не является списком"