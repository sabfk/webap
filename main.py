from dotenv import load_dotenv

import os

import urllib.request

import json

load_dotenv()

API_KEY = os.getenv('API_KEY')

def get_json_from_url(url):
    
    try:

        with urllib.request.urlopen(url) as response:

        # Check for HTTP success

            if response.status != 200:

                print(f"Error: HTTP {response.status}\n")

                return None

        # Read and decode the response

            data = response.read().decode('utf-8')

        # Parse JSON

            try:

                return json.loads(data)

            except json.JSONDecodeError as e:

                print(f"Error decoding JSON: {e}\n")

                return None

    except urllib.error.URLError as e:

        print(f"URL Error: {e.reason}\n")

    except urllib.error.HTTPError as e:

        print(f"HTTP Error: {e.code} - {e.reason}\n")
    
    except Exception as e:

        print(f"Unexpected error: {e}\n")


def get_symbol_info(symbol_type, symbol):

    url = "https://api.massive.com/v3/reference/tickers"
    
    ticker = symbol

    market = symbol_type

    req = url + "?" + "ticker=" + symbol + "&market=" + market + "&apiKey=" + API_KEY

    return get_json_from_url(req)


def get_integer():

    try:
        user_input = int(input());

        return user_input

    except ValueError:
        
        print("That was not a valid option. please try again\n")

        return -1

def get_symbol(msg):
        
        print("Please input the ", msg, " symbol: ", end= '')

        user_input = input()
        
        print()

        return user_input.upper()

def get_option():

        user_input, count = -1, 0

        while(user_input < 0 or user_input > 2):
            
            if count > 0:

                print("That was not a valid option. Please try again")

            count = count + 1

            user_input = get_integer();

        print()

        return user_input
        

def print_options():

    print("please enter a command")

    print("0: exit\n1: stock\n2: crypto\n")


def print_json(response):

    print()

    print(json.dumps(response, indent=4))

    print()

def main():

    my_dict = {}

    while True:
        
        print_options()

        user_input = get_option()

        if user_input == 0:
            
            break

        elif user_input == 1:

            symbol = get_symbol("stock")

            if my_dict.get(symbol) is None:

                info = get_symbol_info("stocks", symbol)
                
                if info is not None:

                    my_dict[symbol] = info

                    print_json(info)

            else:

                info = my_dict[symbol]

                print_json(info)

        else:
            
            symbol = get_symbol("crypto")

            if my_dict.get(symbol) is None:

                info = get_symbol_info("crypto", "X:" + symbol)

                if info is not None:

                    my_dict[symbol] = info

                    print_json(info)
            else:

                info = my_dict[symbol]
            
                print_json(info)


if __name__ == "__main__":

    main()
