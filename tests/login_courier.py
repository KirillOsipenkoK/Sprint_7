import allure
import pytest
import requests
from helps import DataCourier, Courier
from endpoints import Endpoints
from urls import Urls


class TestCourierLogin:

    @allure.feature("Авторизация курьера")
    @allure.story("Успешная авторизация")
    def test_successful_login(self):
        with allure.step("Создаем нового курьера"):
            courier = Courier()
            courier.register()

        with allure.step("Выполняем авторизацию"):
            response = requests.post(
                Urls.API_BASE + Endpoints.LOGIN_COURIER,
                json=courier.credentials
            )

        with allure.step("Проверяем успешный ответ"):
            assert response.status_code == 200
            assert 'id' in response.json()
            courier.id = response.json()['id']

        with allure.step("Удаляем тестового курьера"):
            requests.delete(
                f"{Urls.API_BASE}{Endpoints.DELETE_COURIER}{courier.id}"
            )

    @allure.story("Авторизация с неполными данными")
    @pytest.mark.parametrize("invalid_credentials", [
        DataCourier.missing_login(),
        DataCourier.missing_password()
    ])
    def test_login_missing_fields(self, invalid_credentials):
        with allure.step("Попытка авторизации с неполными данными"):
            response = requests.post(
                Urls.API_BASE + Endpoints.LOGIN_COURIER,
                json=invalid_credentials
            )

        with allure.step("Проверяем ошибку"):
            assert response.status_code == 400

    @allure.story("Авторизация с неверными данными")
    def test_login_wrong_credentials(self):
        with allure.step("Создаем валидные учетные данные"):
            valid_credentials = DataCourier.valid_credentials()

        with allure.step("Изменяем логин"):
            wrong_login = valid_credentials.copy()
            wrong_login['login'] = 'wrong_login'

        with allure.step("Изменяем пароль"):
            wrong_password = valid_credentials.copy()
            wrong_password['password'] = 'wrong_password'

        with allure.step("Проверяем авторизацию с неверным логином"):
            login_response = requests.post(
                Urls.API_BASE + Endpoints.LOGIN_COURIER,
                json=wrong_login
            )
            assert login_response.status_code == 404

        with allure.step("Проверяем авторизацию с неверным паролем"):
            password_response = requests.post(
                Urls.API_BASE + Endpoints.LOGIN_COURIER,
                json=wrong_password
            )
            assert password_response.status_code == 404

    @allure.story("Авторизация несуществующего пользователя")
    def test_login_nonexistent_user(self):
        with allure.step("Используем случайные учетные данные"):
            random_credentials = {
                "login": DataCourier.generate_random_login(),
                "password": DataCourier.generate_random_password()
            }

        with allure.step("Выполняем попытку авторизации"):
            response = requests.post(
                Urls.API_BASE + Endpoints.LOGIN_COURIER,
                json=random_credentials
            )

        with allure.step("Проверяем ошибку"):
            assert response.status_code == 404

    @allure.story("Проверка структуры ответа")
    def test_login_response_structure(self):
        with allure.step("Создаем курьера для теста"):
            test_courier = Courier()
            test_courier.register()

        with allure.step("Выполняем успешную авторизацию"):
            response = requests.post(
                Urls.API_BASE + Endpoints.LOGIN_COURIER,
                json=test_courier.credentials
            )

        with allure.step("Проверяем структуру ответа"):
            assert isinstance(response.json(), dict)
            assert 'id' in response.json()
            assert isinstance(response.json()['id'], int)

        with allure.step("Удаляем тестового курьера"):
            requests.delete(f"{Urls.API_BASE}{Endpoints.DELETE_COURIER}{courier.id}"
            )