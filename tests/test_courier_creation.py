import allure
import pytest
from courier_methods import CourierMethods
from data import CourierData

class TestCourierCreation:

    @allure.title('Успешное создание нового курьера')
    def test_successful_courier_creation(self, cleanup_courier):
        with allure.step('Создать курьера'):
            response, payload = CourierMethods.create_new_courier()

        with allure.step('Получить id для удаления'):
            courier_id = CourierMethods.get_courier_id(payload)
            cleanup_courier(courier_id)

        with allure.step('Проверить код ответа 201'):
            assert response.status_code == 201, f"Ожидался код 201, получен {response.status_code}"
        
        with allure.step('Проверить тело ответа'):
            assert response.json() == {"ok": True}, f"Ожидалось тело {{'ok': True}}, получено {response.json()}"

        with allure.step('Проверить, что данные курьера сгенерированы'):
            assert "login" in payload
            assert "password" in payload
            assert "firstName" in payload

    @allure.title('Ошибка при создании двух одинаковых курьеров')
    def test_courier_double_error(self, cleanup_courier):
        with allure.step('Получить логин и пароль нового курьера'):
            login_pass = CourierMethods.return_new_courier_login_password()
        with allure.step('Создать нового курьера с тем же логином и паролем'):
            payload = {
            "login": login_pass[0],
            "password": login_pass[1],
            "firstName": login_pass[2]
        }
            response = CourierMethods.create_new_courier(payload=payload)[0]

        with allure.step('Получить id для удаления'):
            courier_id = CourierMethods.get_courier_id(payload)
            cleanup_courier(courier_id)

        with allure.step('Проверить ошибку 409 в коде ответа'):
            assert response.status_code == 409, f"Ожидается код 409 для дублирующего курьера, получен {response.status_code}"
            
        with allure.step('Проверить сообщение об ошибке в теле ответа'):
            json_response = response.json()
            assert "message" in json_response, "В ответе нет поля message"
            assert json_response["message"] == "Этот логин уже используется", f"Ожидалось сообщение 'Этот логин уже используется', получено: {json_response['message']}"

    @allure.title('Ошибка при создании курьера без обязательных полей(логин или пароль)')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_create_courier_missing_field(self, missing_field, cleanup_courier):
        with allure.step(f'Сгенерировать данные курьера без поля {missing_field}'):
            payload = CourierData.generate_new_courier_data()
            del payload[missing_field]  # удаляем обязательное поле

        with allure.step('Отправить запрос на создание курьера'):
            response = CourierMethods.create_new_courier(payload=payload)[0]  # берем response

        with allure.step('Если курьер создан, зарегистрировать для удаления'):
            if response.status_code == 201:
                courier_id = CourierMethods.get_courier_id(payload)
                cleanup_courier(courier_id)

        with allure.step('Проверить код ошибки 400 и сообщение'):
            assert response.status_code == 400, f"Ожидался статус 400, получен {response.status_code}"
            json_response = response.json()
            assert "message" in json_response, "В ответе нет поля 'message'"
            assert json_response["message"] == "Недостаточно данных для создания учетной записи", \
                f"Ожидалось сообщение 'Недостаточно данных для создания учетной записи', получено: {json_response['message']}"
