import json
import allure
import pytest
import requests
from helps import DataOrder
from endpoints import Endpoints
from urls import Urls


class TestCreateOrder:

    @allure.feature("Создание заказа")
    @allure.story("Создание заказа с одним цветом")
    @pytest.mark.parametrize("color", ["BLACK", "GREY"])
    def test_create_order_with_single_color(self, color):
        with allure.step("Формируем данные заказа"):
            order_data = DataOrder.base_order_data()
            order_data["courier_id"] = DataOrder.get_courier_id()
            order_data["courier_colors"] = [color]

        with allure.step("Создаем заказ"):
            response = requests.post(
                Urls.API_BASE + Endpoints.CREATE_ORDER,
                json=order_data
            )

        with allure.step("Проверяем ответ"):
            assert response.status_code == 201
            assert "track" in response.json()

    @allure.story("Создание заказа с двумя цветами")
    def test_create_order_with_two_colors(self):
        with allure.step("Формируем данные заказа"):
            order_data = DataOrder.base_order_data()
            order_data["courier_id"] = DataOrder.get_courier_id()
            order_data["courier_colors"] = ["BLACK", "GREY"]

        with allure.step("Создаем заказ"):
            response = requests.post(
                Urls.API_BASE + Endpoints.CREATE_ORDER,
                json=order_data
            )

        with allure.step("Проверяем ответ"):
            assert response.status_code == 201
            assert "track" in response.json()

    @allure.story("Создание заказа без указания цвета")
    def test_create_order_without_color(self):
        with allure.step("Формируем данные заказа без цвета"):
            order_data = DataOrder.base_order_data()
            order_data["courier_id"] = DataOrder.get_courier_id()
            del order_data["courier_colors"]

        with allure.step("Создаем заказ"):
            response = requests.post(
                Urls.API_BASE + Endpoints.CREATE_ORDER,
                json=order_data
            )

        with allure.step("Проверяем ответ"):
            assert response.status_code == 201
            assert "track" in response.json()

    @allure.story("Проверка структуры ответа")
    def test_order_response_structure(self):
        with allure.step("Формируем валидные данные заказа"):
            order_data = DataOrder.base_order_data()
            order_data["courier_id"] = DataOrder.get_courier_id()

        with allure.step("Создаем заказ"):
            response = requests.post(
                Urls.API_BASE + Endpoints.CREATE_ORDER,
                json=order_data
            )

        with allure.step("Проверяем структуру ответа"):
            assert response.status_code == 201
            assert isinstance(response.json(), dict)
            assert "track" in response.json()
            assert isinstance(response.json()["track"], str)

    @allure.story("Проверка обязательных полей")
    def test_required_fields(self):
        with allure.step("Формируем неполные данные заказа"):
            incomplete_data = {
                "weight": 1.5,
                "region": 1,
                "delivery_hours": ["12:00-15:00"]
            }

        with allure.step("Попытка создания заказа"):
            response = requests.post(
                Urls.API_BASE + Endpoints.CREATE_ORDER,
                json=incomplete_data
            )

        with allure.step("Проверяем ошибку"):
            assert response.status_code == 400