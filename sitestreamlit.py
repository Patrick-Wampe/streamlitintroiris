import streamlit as st
import requests
import json
import joblib

st.title("Information sur des films")

nomfilm = st.text_input("Titre du film")

### Mon nettoyage

nomfilm = nomfilm.lower()

st.header(f"Le film dont tu veux voir les infos est : {nomfilm}")
try:
    resultat = json.loads(requests.get(f"http://www.omdbapi.com/?apikey=548c959e&t={nomfilm}").text)
    st.text(resultat["Title"])
    st.text(resultat["Actors"])
    st.text(resultat["Genre"])
    st.text(resultat["Released"])
    st.text(resultat["Plot"])
    st.image(resultat["Poster"])
    
    st.title("Information sur des films")
except:
    st.text("Le film indiqué n'existe pas ou a mal été orthographié")

st.header("Le devinateur de fleurs iris")
st.image("https://editor.analyticsvidhya.com/uploads/51518iris%20img1.png")

sepal_length = st.number_input("Indique le sepal_length")
sepal_width = st.number_input("Indique le sepal_width")
petal_length = st.number_input("Indique le petal_length")
petal_width = st.number_input("Indique le petal_width")

monModelRecupere = joblib.load("supermodeltroptropbienquipreditlesfleursiris.joblib")

if sepal_length == 0 or sepal_width == 0 or petal_length == 0 or petal_width == 0:
    prediction = "Aucune données indiquées ou données erronées"
else:
    prediction = monModelRecupere.predict([[sepal_length, 
                                            sepal_width,
                                            petal_length,
                                            petal_width]])[0]
st.header(f"Ma prédiction est : {prediction}")
if prediction == "setosa":
    st.image("https://upload.wikimedia.org/wikipedia/commons/a/a7/Irissetosa1.jpg")
elif prediction == "versicolor":
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/d/db/Iris_versicolor_4.jpg/1200px-Iris_versicolor_4.jpg")
elif prediction == "virginica":
    st.image("https://upload.wikimedia.org/wikipedia/commons/9/9f/Iris_virginica.jpg")
