import requests
import psycopg2

URL = "https://api.coingecko.com/api/v3/coins/markets"

PARAMS = {
    "vs_currency": "usd",
    "order": "market_cap_desc",
    "per_page": 10,
    "page": 1,
    "sparkline": False
}

def extract_crypto_data():
    response = requests.get(URL, params=PARAMS)

    if response.status_code != 200:
        print("Erro ao acessar API")
        return []

    return response.json()


def load_to_postgres(data):

    conn = psycopg2.connect(
        host="postgres_crypto",
        database="crypto_db",
        user="postgres",
        password="regp2569"
    )

    cursor = conn.cursor()

    for coin in data:
        cursor.execute(
            """
            INSERT INTO crypto_prices (symbol, name, price_usd, market_cap)
            VALUES (%s, %s, %s, %s)
            """,
            (
                coin["symbol"],
                coin["name"],
                coin["current_price"],
                coin["market_cap"]
            )
        )

    conn.commit()
    cursor.close()
    conn.close()

    print("Dados inseridos no PostgreSQL")


def main():

    data = extract_crypto_data()

    if data:
        load_to_postgres(data)


if __name__ == "__main__":
    main()
