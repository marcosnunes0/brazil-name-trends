from pprint import pprint
import requests
import sys

sys.stdin.reconfigure(encoding='utf-8')
sys.stdout.reconfigure(encoding='utf-8')

def make_request(url, params=None):
    resposta = requests.get(url, params=params)
    try:
        resposta.raise_for_status()
    except requests.HTTPError as e:
        print(f'Unable to make request! Error: {e}')
        resultado = None
    else:
        resultado = resposta.json()
    return resultado

def get_name_per_decade(name):
    url = f'https://servicodados.ibge.gov.br/api/v2/censos/nomes/{name}'
    data_decades = make_request(url=url)
    dict_decades = {}
    
    for data in data_decades[0]['res']:
        decade = data['periodo']
        quantity = data['frequencia']
        dict_decades[decade] = quantity
    return dict_decades
    
def main(name):
    dict_decades = get_name_per_decade(name)
    pprint(dict_decades)
    
if __name__ == '__main__':
    main('marcos') # Example name