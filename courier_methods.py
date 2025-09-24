import requests

from data import Urls, CourierData


class CourierMethods:

    # создание нового курьера
    @staticmethod
    def create_new_courier(payload=None):
        if payload is None:
            payload = CourierData.generate_new_courier_data()
        response = requests.post(f'{Urls.BASE_URL}{Urls.COURIER_URL}', json=payload)
        return response, payload
    
    # получение логина и пароля созданного курьера
    @staticmethod
    def return_new_courier_login_password():    
        response, payload = CourierMethods.create_new_courier() 
        login_pass = []

        if response.status_code == 201:
            login_pass.append(payload["login"])
            login_pass.append(payload["password"])
            login_pass.append(payload["firstName"])

        return login_pass
    
    # запрос на авторизацию курьера
    @staticmethod
    def login_courier(login_payload):
        # POST запрос на логин
        login_url = f'{Urls.BASE_URL}{Urls.COURIER_URL}/login'
        # login_payload будет браться из фикстуры
        response = requests.post(login_url, json=login_payload)
        return response
    
    # получение id курьера
    @staticmethod
    def get_courier_id(login_payload):
        response = CourierMethods.login_courier(login_payload)
        courier_id = response.json().get("id")
        return courier_id
    
    # удаление курьера
    @staticmethod
    def delete_courier(courier_id):
        url = f'{Urls.BASE_URL}{Urls.COURIER_URL}/{courier_id}'
        response = requests.delete(url)
        return response

   