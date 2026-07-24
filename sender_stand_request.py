import requests
import configuration
import data

def post_new_user():
    #Создание нового пользователя, возвращает ответ.
    url = configuration.BASE_URL + configuration.USERS_PATH
    response = requests.post(url, json=data.user_body, headers={"Content-Type": "application/json"})
    return response

def get_new_user_token():
    #Получение auth_token из ответа при создании пользователя.
    response = post_new_user()
    #в ответе есть поле auth_token
    return response.json().get("authToken")

def post_new_client_kit(kit_body, auth_token):
    #Создание набора для пользователя с переданным токеном.
    url = configuration.BASE_URL + configuration.KITS_PATH
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {auth_token}"
    }
    response = requests.post(url, json=kit_body, headers=headers)
    return response