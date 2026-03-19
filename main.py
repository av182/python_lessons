import uvicorn
from fastapi import FastAPI
import requests
import json

app = FastAPI(
    title='FastAPI application',
    description='Fastapi learning',
    version='1.0.0'
)

# TICKER = 'SBER'
# URL_MOEX = f'https://iss.moex.com/iss/engines/stock/markets/shares/boards/TQBR/securities/{TICKER}/.json?iss.meta=off'

TICKERS = "SBER,GAZP,LKOH"


@app.get("/{tickers}")
async def read_root(tickers: str):
    # URL_MOEX = f'https://iss.moex.com/iss/engines/stock/markets/shares/boards/TQBR/securities/.json?iss.meta=off&iss.only=marketdata&securities={ticker}'
    URL_MOEX = f'https://iss.moex.com/iss/engines/stock/markets/shares/boards/TQBR/securities/.json?iss.meta=off&iss.only=marketdata&securities={tickers}'
    r = requests.get(URL_MOEX)
    r = json.loads(r.content)
    data = r['marketdata']['data']
    res = []
    for i in data:
        res.append({i[0]: {'dt': i[47], 'price': i[12]}})
    

    return {'stocks': res}

if __name__ == "__main__":
    uvicorn.run("main:app", host='0.0.0.0', port=9011, reload=True) 
