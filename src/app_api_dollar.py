import requests
from bs4 import BeautifulSoup

url="https://www.tgju.org/profile/price_dollar_rl"

def get():
    response=requests.get(url)
    soup=BeautifulSoup(response.text,'html.parser')
    price_span = soup.select_one('span[data-col="info.last_trade.PDrCotVal"]')
    if price_span:
        price = price_span.get_text(strip=True)
        
        price_clean = price.replace(',', '')
        return price_clean



if __name__ == "__main__":
    print('a')
    print(get())

