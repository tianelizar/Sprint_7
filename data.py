import random
import string

class Urls:

    BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"
    COURIER_URL = "/courier"

    ORDER_URL = "/orders"

class CourierData:

    @staticmethod
    # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string
    
    @staticmethod
    def generate_new_courier_data():     
        # генерируем логин, пароль и имя курьера
        login = CourierData.generate_random_string(10)
        password = CourierData.generate_random_string(10)
        first_name = CourierData.generate_random_string(10)

        # собираем тело запроса
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }

        return payload
    
    @staticmethod
    def generate_login_data():
        # только логин и пароль
        login = CourierData.generate_random_string(10)
        password = CourierData.generate_random_string(10)

        payload = {
            "login": login,
            "password": password
        }

        return payload
    
class OrderData:
    VALID_ORDER_DATA_NO_COLOR = {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2020-06-06",
            "comment": "Saske, come back to Konoha",
            "color": []
        }