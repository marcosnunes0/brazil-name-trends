from pprint import pprint
import requests
import sys
import streamlit as st
import pandas as pd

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
    if not data_decades:
        return {}
    
    dict_decades = {}
    
    for data in data_decades[0]['res']:
        decade = data['periodo']
        quantity = data['frequencia']
        dict_decades[decade] = quantity
    return dict_decades
    
def main():
    st.title('Web App - Brazil Name Trends')
    st.write('IBGE data source: https://servicodados.ibge.gov.br/api/docs/')
    
    name = st.text_input('Consult a name:')
    if not name:
        st.stop()    

    dict_decades = get_name_per_decade(name)
    if not dict_decades:
        st.warning(f'No data found for name {name}')
        st.stop()
        
    df = pd.DataFrame.from_dict(dict_decades, orient='index')
    
    col1,col2 = st.columns([0.3, 0.7])
    
    with col1:
        st.write('Frequency per decade')
        st.dataframe(df)
    
    with col2:
        st.write('Evolution over time')
        st.line_chart(df)
    
if __name__ == '__main__':
    main()