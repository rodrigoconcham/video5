import requests
import time

BASE_URL = "http://localhost:8000"


def print_test(name):
    print(f"\n {name}\n" + "-" * 50)

    

print_test("Prueba 1: Login correcto (admin) y acceso a /admin/")
resp = requests.post(f"{BASE_URL}/token", data={"username": "admin", "password": "admin123"})
if resp.status_code == 200:
        token = resp.json()["access_token"]
        print(token)
        headers = {"Authorization": f"Bearer {token}"}
        admin_resp = requests.get(f"{BASE_URL}/admin/", headers=headers)
        print("Status:", admin_resp.status_code)
        print("Respuesta:", admin_resp.json())
else:
        
        print("Error al obtener el token:",  resp.text)


print_test("Prueba 2: Login con usuario inexistente")
resp = requests.post(f"{BASE_URL}/token", data={"username": "noexiste", "password": "abc"})
print("Status:", resp.status_code)
print("Respuesta:", resp.json())     



print_test("Prueba 3: Login con contraseña incorrecta")
resp = requests.post(f"{BASE_URL}/token", data={"username": "admin", "password": "incorrecta"})
print("Status:", resp.status_code)
print("Respuesta:", resp.json())     


print_test("Prueba 4: Acceso contraseña sin token")
resp = requests.get(f"{BASE_URL}/admin/")
print("Status:", resp.status_code)
print("Respuesta:", resp.json())  


print_test("Prueba 5: Acceso con usuario sin rol de admin (user)")
resp = requests.post(f"{BASE_URL}/token", data={"username": "user", "password": "admin123"})
if resp.status_code == 200:
        token = resp.json()["access_token"]
        print(token)
        headers = {"Authorization": f"Bearer {token}"}
        admin_resp = requests.get(f"{BASE_URL}/admin/", headers=headers)
        print("Status:", admin_resp.status_code)
        print("Respuesta:", admin_resp.json())
else:
         
        print("Error al obtener el token:",  resp.text)



print_test("Prueba 6: token invalido o modificado")
headers = {"Authorization": "Bearer eyJ.ivalid.token"}
resp = requests.get(f"{BASE_URL}/admin/", headers=headers)
print("Status:", resp.status_code)
print("Respuesta:", resp.json())         


