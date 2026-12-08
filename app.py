import streamlit as st
import random

st.set_page_config(page_title="Outfit Mixer", page_icon="👗")

st.title("👗 Outfit Mixer")
st.write("Izveido savu apģērba kombināciju!")

if "skapis" not in st.session_state:
    st.session_state.skapis = []

nosaukums = st.text_input("Apģērba nosaukums")
kategorija = st.selectbox(
    "Kategorija",
    ["Kleitas", "Svārki", "Bikses", "Apavi", "Džemperi", "Topi"]
)

if st.button("Pievienot skapim"):
    if nosaukums.strip():
        st.session_state.skapis.append(
            {"Apģērbs": nosaukums, "Kategorija": kategorija}
        )
        st.success("Apģērbs pievienots!")
    else:
        st.warning("Ieraksti apģērba nosaukumu!")

st.subheader("Mans skapis")
st.dataframe(st.session_state.skapis)

if st.button("Izveidot kombināciju"):
    try:
        dati = st.session_state.skapis
        kleitas = [x["Apģērbs"] for x in dati if x["Kategorija"] == "Kleitas"]
        apavi = [x["Apģērbs"] for x in dati if x["Kategorija"] == "Apavi"]
        apaksdalas = [x["Apģērbs"] for x in dati if x["Kategorija"] in ["Svārki", "Bikses"]]
        topi = [x["Apģērbs"] for x in dati if x["Kategorija"] == "Topi"]
        dzemperi = [x["Apģērbs"] for x in dati if x["Kategorija"] == "Džemperi"]

        varianti = []
        if kleitas and apavi:
            varianti.append("kleita")
        if topi and apaksdalas and apavi:
            varianti.append("komplekts")

        if not varianti:
            raise ValueError("Nepietiek apģērbu kombinācijas izveidošanai!")

        tips = random.choice(varianti)
        if tips == "kleita":
            outfit = [random.choice(kleitas), random.choice(apavi)]
        else:
            outfit = [random.choice(topi), random.choice(apaksdalas), random.choice(apavi)]

        if dzemperi and random.choice([True, False]):
            outfit.append(random.choice(dzemperi))

        st.success("Tava jaunā kombinācija:")
        st.table({"Izvēlētais apģērbs": outfit})

    except ValueError as kluda:
        st.error(str(kluda))
