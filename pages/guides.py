import streamlit as st
from api_client import api

st.title("📚 IT Career Guides")

CATEGORY_LABELS = {
    "Resume & Portfolio": "CV si portofoliu",
    "Interviews": "Interviu",
    "Salary Negotiation": "Negociere",
    "IT Career Paths": "Roluri IT",
    "On the Job": "La job",
    "Other": "Altele",
}
CATEGORY_VALUES = {value: label for label, value in CATEGORY_LABELS.items()}

categorie_label = st.sidebar.selectbox("Category", ["All categories", *CATEGORY_LABELS])

params = {}
if categorie_label != "All categories":
    params["categorie"] = CATEGORY_LABELS[categorie_label]

ok, ghiduri = api("GET", "/ghiduri", params=params)
if not ok:
    st.error(ghiduri)
    st.stop()

if not ghiduri:
    st.info("No guides in this category yet. You can add one on the 'Add a Guide' page.")
    st.stop()

st.caption(f"{len(ghiduri)} guides")

for g in ghiduri:
    with st.container(border=True):
        c_info, c_sterge = st.columns([6, 1])

        with c_info:
            st.markdown(f"**{g['titlu']}**")
            shown_category = CATEGORY_VALUES.get(g["categorie"], g["categorie"])
            st.caption(f"{shown_category} · added on {g['data']} · {len(g['continut'])} characters")
            with st.expander("Content"):
                st.markdown(g["continut"])

        with c_sterge:
            if st.button("Delete", key=f"sterge_{g['id']}"):
                ok, rezultat = api("DELETE", f"/ghiduri/{g['id']}")

                if ok:
                    st.rerun()
                else:
                    st.error(rezultat)
