""" A program for looking up a country's name from a country code. """

import country_api 

def main():
    while True:
        code = input('Enter country code or press enter to quit ')
        
        # End the loop if user presses enter
        if code == '':
            break
        
        # Check code is 2 letters
        if len(code) != 2 or not code.isalpha():
            print('Please enter a valid 2-letter country code')
            continue
        
        found, country, error = country_api.get_country_name(code)
        
        if found:
            print(f'{code} is the country code for {country["name"]}. Capital: {country["capital"]}')
        elif not found and not error:
            print('No country found for that code')
        else:
            print('Error fetching data')
        

main()
