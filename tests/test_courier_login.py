import allure
import pytest
from courier_methods import CourierMethods
from data import CourierData

class TestCourierLogin:
    @allure.title('Успешная авторизация курьера')
    def test_successful_login(self, new_courier):
        with allure.step('Авторизация курьера'):
            response = CourierMethods.login_courier(new_courier)
        with allure.step('Проверить код ответа и наличие id'):
            assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"
            assert "id" in response.json(), 'Отсутствует id курьера в теле ответа'

    @allure.title('Ошибка при отсутствии логина или пароля')
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_missing_field_error(self, new_courier, missing_field):
        with allure.step('Отправить запрос на авторизацию без обязательного поля'):
            payload = new_courier.copy()
            payload.pop(missing_field)
            response = CourierMethods.login_courier(payload)
        with allure.step('Проверить код и тело ответа'):
            assert response.status_code == 400, f"Ожидался код 400, получен {response.status_code}"
            json_response = response.json()
            assert "message" in json_response, "В ответе нет поля message"
            assert json_response["message"] == "Недостаточно данных для входа", f"Ожидалось сообщение 'Недостаточно данных для входа', получено: {json_response['message']}"

   
    @allure.title('Ошибка при неправильном логине/пароле или несуществующем пользователе')
    @pytest.mark.parametrize("payload", [
        pytest.param(lambda new_courier: {**new_courier, "login": CourierData.generate_new_courier_data()["login"]}, id="wrong login"),
        pytest.param(lambda new_courier: {**new_courier, "password": CourierData.generate_new_courier_data()["password"]}, id="wrong password"),
        pytest.param(lambda _: CourierData.generate_login_data(), id="nonexistent user")
    ])
    def test_login_errors(self, new_courier, payload):
        with allure.step('Сформировать payload'):
            actual_payload = payload(new_courier)

        with allure.step('Отправить запрос на авторизацию'):
            response = CourierMethods.login_courier(actual_payload)

        with allure.step('Проверить код и сообщение об ошибке'):
            assert response.status_code == 404, f"Ожидался код 404, получен {response.status_code}"
            json_response = response.json()
            assert "message" in json_response, "В ответе нет поля message"
            assert json_response["message"] == "Учетная запись не найдена", f"Ожидалось сообщение 'Учетная запись не найдена', получено: {json_response['message']}"