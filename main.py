import requests
from bs4 import BeautifulSoup
import time

# --- AYARLAR ---
TOKEN = "8460421492:AAH5T1lUL-MF5bRQm3w3iexf2MuGNg7xncw"
CHAT_ID = "649364236"
# Filtrelenmiş URL (Sizin verdiğiniz URL)
URL = "https://www.holland2stay.com/residences?available_to_book%5Bfilter%5D=Available+to+book%2C179"

# Daha önce görülen ilanları hafızada tutmak için
known_apartments = set()


def send_telegram_msg(message):
    send_text = f'https://api.telegram.org/bot{TOKEN}/sendMessage?chat_id={CHAT_ID}&parse_mode=Markdown&text={message}'
    requests.get(send_text)


def check_apartments():
    print("Sayfa kontrol ediliyor...")
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    try:
        response = requests.get(URL, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')

        # Holland2Stay ilan kartlarını bul (CSS class isimleri zamanla değişebilir)
        # Genellikle 'reg-item' veya 'product-item' gibi sınıflar kullanılır
        items = soup.find_all("div", class_="reg-item")

        found_new = False

        for item in items:
            # İlan başlığını ve linkini çekmeye çalışalım
            link_tag = item.find("a", class_="reg-item__link")
            if link_tag:
                title = link_tag.get_text(strip=True)
                link = link_tag['href']

                if link not in known_apartments:
                    msg = f"🏠 *YENİ İLAN!*\n\n📍 {title}\n🔗 [İlana Git]({link})"
                    send_telegram_msg(msg)
                    known_apartments.add(link)
                    found_new = True

        if not found_new:
            print("Yeni ilan bulunamadı.")

    except Exception as e:
        print(f"Hata oluştu: {e}")


# Döngü: Her 5 dakikada bir kontrol et
if __name__ == "__main__":
    print("Bot başlatıldı...")
    while True:
        check_apartments()
        time.sleep(300)  # 300 saniye = 5 dakika