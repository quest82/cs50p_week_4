import sys
import requests
# import os
# from dotenv import load_dotenv

def main():    
    try:
        amount = float(sys.argv[1])
    except IndexError:
        sys.exit("Missing command-line argument")
    except ValueError:
        sys.exit("Command-line argument is not a number ")
    else:
        BITCOIN_DATA = get_JSON()
        result = calc_bitcoin_price(BITCOIN_DATA["data"], amount)
        print (result)

def get_JSON(): # Gets the data on bitcoin from CapCoin
    # load_dotenv()
    # API = os.getenv("CRYPTO_KEY")
    API = '9a29621df80f3fc5d16b513f17e95a3974ec65cd176416a646ae6f4f5e91d331'
    try:
        crypto = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=" + API, timeout=5)
        crypto.raise_for_status()
    except requests.RequestException as err:
        print(f"Error occured during connection: {err}")
    else:
        return crypto.json()

def calc_bitcoin_price(data, amount):
    total = round(amount * float(data['priceUsd']), 4)
    return f"${total:,}"
        

if __name__ == '__main__':
    main()