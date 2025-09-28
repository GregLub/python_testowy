# uplad api

import requests

def starwars_api(id):
    response = requests.get("https://swapi.py4e.com/api/people/1")
    data = response.json()

    chare_name = data.get("name")
    hair = data ["hair_color"]
    mass = data.get("mass")

    print (data)
    print(chare_name)
    print(hair)
    print(mass)

    if int(mass) > 80:
        print("Waga spora")
    else:
        print("waga poniżej 80")
starwars_api(1)


