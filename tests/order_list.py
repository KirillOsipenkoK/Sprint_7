import allure
import requests
from endpoints import Endpoints
from urls import Urls


class TestOrdersList:

    @allure.feature("Список заказов")
    @allure.story("Получение списка всех заказов")
    def test_get_orders_list(self):
        with allure.step("Отправляем запрос на получение списка заказов"):
            response = requests.get(
                Urls.API_BASE + Endpoints.ORDERS_LIST
            )

        with allure.step("Проверяем статус ответа"):
            assert response.status_code == 200

        with allure.step("Проверяем структуру ответа"):
            data = response.json()
            assert isinstance(data, list)

            for order in data:
                with allure.step("Проверяем наличие обязательных полей в каждом заказе"):
                    assert "id" in order
                    assert "track" in order
                    assert "weight" in order
                    assert "region" in order

    @allure.story("Проверка пустого списка заказов")
    def test_empty_orders_list(self):
        with allure.step("Очищаем базу заказов (если возможно)"):
            # Здесь можно добавить логику очистки, если она доступна
            pass

        with allure.step("Получаем список заказов"):
            response = requests.get(
                Urls.API_BASE + Endpoints.ORDERS_LIST
            )

        with allure.step("Проверяем пустой список"):
            assert response.status_code == 200
            assert isinstance(response.json(), list)
            assert len(response.json()) == 0

    @allure.story("Проверка типа данных ответа")
    def test_response_data_type(self):
        with allure.step("Получаем список заказов"):
            response = requests.get(
                Urls.API_BASE + Endpoints.ORDERS_LIST
            )

        with allure.step("Проверяем тип данных"):
            assert isinstance(response.json(), list)
            assert response.headers['Content-Type'] == 'application/json'
