import requests
from bs4 import BeautifulSoup

url = "https://zakupki.gov.ru/epz/order/extendedsearch/results.html"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    print(f"Статус ответа: {response.status_code}")
    
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        
        tenders = soup.find_all('div', class_='search-registry-entry-block')
        print(f"Найдено блоков с закупками: {len(tenders)}")
        print("-" * 60)
        
        for i, tender in enumerate(tenders, 1):
            
            # Номер закупки
            reg_number = tender.find('div', class_='registry-entry__header-mid__number')
            reg_number_text = reg_number.get_text(strip=True) if reg_number else "Не найден"
            
            # Название / объект закупки
            title_text = "Не найдено"
            body_values = tender.find_all('div', class_='registry-entry__body-value')
            for bv in body_values:
                text = bv.get_text(strip=True)
                if text and text not in ('Объект закупки', 'Заказчик', 'Начальная цена', 'Окончание подачи заявок'):
                    title_text = text
                    break
            
            # Если названия нет — проверяем, не закупка ли это по ч. 12 ст. 93
            if title_text == "Не найдено":
                header_top = tender.find('div', class_='registry-entry__header-top__title')
                if header_top and 'частью 12 статьи 93' in header_top.get_text():
                    title_text = "Закупка по ч. 12 ст. 93 (объект не указан)"
            
            # Заказчик
            customer = tender.find('div', class_='registry-entry__body-href')
            customer_text = customer.get_text(strip=True) if customer else "Не найден"
            
            # Цена
            price = tender.find('div', class_='price-block__value')
            price_text = price.get_text(strip=True) if price else "Не найдена"
            
            print(f"{i}. Номер: {reg_number_text}")
            print(f"   Название: {title_text}")
            print(f"   Заказчик: {customer_text}")
            print(f"   Цена: {price_text}")
            print("-" * 60)
    else:
        print(f"⚠️ Сайт вернул код {response.status_code}.")
        
except Exception as e:
    print(f"Ошибка: {e}")