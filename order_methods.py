import requests
from data import Urls, OrderData

class OrderMethods:

    # создание заказа
    @staticmethod
    def create_order(order_data):
        url = f"{Urls.BASE_URL}{Urls.ORDER_URL}"
        response = requests.post(url, json=order_data)
        return response
    
    # создание заказа с выбором цвета самоката
    @staticmethod
    def create_order_with_data_and_colors(order_data, colors=None):
        data = order_data.copy()  
        if colors is not None:
            data["color"] = colors
        response = OrderMethods.create_order(data)
        return response
    
    # получение списка заказа
    @staticmethod
    def get_orders(courier_id=None):
        url = f"{Urls.BASE_URL}{Urls.ORDER_URL}"
        params = {}
        if courier_id is not None:
            params["courierId"] = courier_id
        response = requests.get(url, params=params)
        return response
    
    # отмена заказа
    @staticmethod
    def cancel_order(track):
        url = f"{Urls.BASE_URL}{Urls.ORDER_URL}/cancel"
        params = {"track": track}  
        response = requests.put(url, params=params)
        return response