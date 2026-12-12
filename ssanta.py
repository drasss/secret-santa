import streamlit as st
import numpy as np
import pandas as pd
import time

nom,out=st.tabs(["Entrer les noms","Télécharger le résultat"])
names=nom.text_area("Noms des participants",value="Marine\nAurélien\nKevin\nElsa\nRaphaël\nEmma\nÉmilie\nLore",height="content")
extract=names.split("\n")
array=np.arange(0,len(extract))
np.random.shuffle(array)

bol=1 #bol = il faut réparer l'array
i=0

    

while bol:
    print(array)
    for i in range(len(array)-1):
        if array[i]==i:
            array[i:i+2]=array[i:i+2][::-1]
    if array[-1]==len(array)-1:
        array[-1],array[0]=array[0],array[-1]
    bol=bool(np.max(array==np.arange(len(array))))

result=pd.DataFrame(np.array([[extract[i] for i in array]]).T,columns=["Reçois le cadeau"],index=extract)
affichage=out.expander("Resultats")
affichage.write(result)



@st.cache_data
def convert_df(df):
   return df.to_string().encode('utf-8')


csv = convert_df(result)
with st.spinner():
    out.download_button(
    "Télécharger le résultat",
    csv,
    "file.txt",
    "text/csv",
    key='download-csv'
    )
    
    
    
