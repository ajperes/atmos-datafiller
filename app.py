import requests


route = "valor-capturado"

params = {
        "start_date": 1760561333,
        "end_date": 1760574133
}


tester = requests.get(f'http://localhost:5000/{route}/relatorio/', params=params)

print(tester.text)