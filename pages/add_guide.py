import streamlit as st

from api_client import api

st.title("➕ Add a Career Guide")

# Visible labels are in English; category values remain unchanged for API/DB compatibility.
CATEGORY_LABELS = {
    "Resume & Portfolio": "CV si portofoliu",
    "Interviews": "Interviu",
    "Salary Negotiation": "Negociere",
    "IT Career Paths": "Roluri IT",
    "On the Job": "La job",
    "Other": "Altele",
}

with st.form("form_ghid_nou", clear_on_submit=True):
    c1, c2 = st.columns([3, 1])
    titlu = c1.text_input("Title", placeholder="e.g., Writing an Effective Cover Letter")
    categorie_label = c2.selectbox("Category", list(CATEGORY_LABELS))
    categorie = CATEGORY_LABELS[categorie_label]
    continut = st.text_area("Content", height=300,
                            placeholder="A cover letter explains why your skills and experience fit the role...")

    trimis = st.form_submit_button("Add Guide", type="primary")

if trimis:
    if trimis:
        ok, rezultat = api("POST","/ghiduri", json={"titlu": titlu, "categorie": categorie, "continut": continut}, timeout = 30)

        if ok:
            st.success(f"Guide '{rezultat['titlu']}' was added successfully!")
        else:
            st.error(rezultat)
