import pytest
import allure
from courier_methods import CourierMethods
from order_methods import OrderMethods
from data import OrderData

@pytest.fixture # создание нового курьера для каждого теста и удаление после теста
def new_courier():
    payload = CourierMethods.create_new_courier()[1]
    login_payload = {
        "login": payload["login"],
        "password": payload["password"]
    }
    yield login_payload

    courier_id = CourierMethods.get_courier_id(login_payload)
    with allure.step(f'Удаляем курьера с id {courier_id}'):
            CourierMethods.delete_courier(courier_id)

@pytest.fixture # удаление созданного в тесте курьера
def cleanup_courier():
    courier_ids = []

    def register_courier_id(courier_id):
        courier_ids.append(courier_id)

    yield register_courier_id

    for courier_id in courier_ids:
        with allure.step(f'Удаляем курьера с id {courier_id}'):
            CourierMethods.delete_courier(courier_id)    

@pytest.fixture # получение данных для создания заказа и удаление заказа
def order_setup():
    order_data = OrderData.VALID_ORDER_DATA_NO_COLOR.copy()
    created_order = {}

    yield order_data, created_order

    track = created_order.get("track")
    with allure.step('Удаляем заказ с треком {track}'):
        OrderMethods.cancel_order(track)