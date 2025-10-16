from datetime import datetime, date
from time import time, gmtime, strftime
import sys
import requests
import json
import random


gen = 10 # Quantia gerada

# 2025-10-15 17:48:53.000 -0300
# print(strftime("%z", gmtime()))
# unixtime = int(time())
# print(datetime.datetime.fromtimestamp(unixtime).strftime('%Y-%m-%d %H:%M:%S %z'))

# sys.exit()



route = "valor-capturado/"



estacao = "estacao/"
reqEstacao = requests.get(f'http://localhost:5000/{estacao}')
param = "tipo-parametro/"
reqParam = requests.get(f'http://localhost:5000/{param}')
estparam = "estacao-tipo-parametro/"
reqEstparam = requests.get(f'http://localhost:5000/{estparam}')



jsonEstacao = json.loads(reqEstacao.text)
jsonParam = json.loads(reqParam.text)
jsonEstparam = json.loads(reqEstparam.text)




while gen > 0:
    print("\n\n")
    gen-=1
    unixtime = int(time()) - (6400 * int(gen / 10))
    currdatetime = datetime.fromtimestamp(unixtime).strftime('%Y-%m-%d %H:%M:%S') + " " + strftime("%z", gmtime())
    pkEstacao = random.choice(jsonEstacao)["pk"]
    
    genParam = random.choice(jsonParam)
    pkParam = genParam["pk"]

    pkEstparam = 0
    for ep in jsonEstparam:
        if ep["estacao_est_pk"] == pkEstacao and ep["tipo_parametro_pk"] == pkParam:
            print("esparam: ", ep)
            print("pkEstacao: ", pkEstacao)
            print("pkParam: ", pkParam)
            pkEstparam = ep["pk"]
            break


    valor = f"{random.randint(0, 99)}.0"
    
    valorCapturado = {
        "unixtime": str(currdatetime),
        "Parametros_pk": int(pkEstparam),
        "valor": str(valor),
        "estacao_id": int(pkEstacao),
    }


    print(valorCapturado)
    print(requests.post(f'http://localhost:5000/{route}', valorCapturado).text)



