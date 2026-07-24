import pytest
import sender_stand_request

# Вспомогательная функция для получения токена
def get_token():
    return sender_stand_request.get_new_user_token()

# Позитивная проверка (ожидаем 201 и совпадение имени)
def positive_assert(kit_body):
    token = get_token()
    response = sender_stand_request.post_new_client_kit(kit_body, token)
    assert response.status_code == 201
    assert response.json()["name"] == kit_body["name"]

# Негативная проверка (ожидаем 400)
def negative_assert_code_400(kit_body):
    token = get_token()
    response = sender_stand_request.post_new_client_kit(kit_body, token)
    assert response.status_code == 400

# Тесты (по чек-листу из задания)

def test_1_name_1_symbol():
    kit_body = {"name": "a"}
    positive_assert(kit_body)

def test_2_name_511_symbols():
    name_511 = ("AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabC")
    kit_body = {"name": name_511}
    positive_assert(kit_body)

def test_3_name_0_symbols():
    kit_body = {"name": ""}
    negative_assert_code_400(kit_body)

def test_4_name_512_symbols():
    name_512 = ("AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcD")
    kit_body = {"name": name_512}
    negative_assert_code_400(kit_body)

def test_5_name_english_letters():
    kit_body = {"name": "QWErty"}
    positive_assert(kit_body)

def test_6_name_russian_letters():
    kit_body = {"name": "Мария"}
    positive_assert(kit_body)

def test_7_name_special_symbols():
    kit_body = {"name": "\"№%@\",\""}
    positive_assert(kit_body)

def test_8_name_spaces():
    kit_body = {"name": " Человек и КО "}
    positive_assert(kit_body)

def test_9_name_numbers():
    kit_body = {"name": "123"}
    positive_assert(kit_body)

def test_10_name_missing():
    kit_body = {}
    negative_assert_code_400(kit_body)

def test_11_name_number_type():
    kit_body = {"name": 123}
    negative_assert_code_400(kit_body)