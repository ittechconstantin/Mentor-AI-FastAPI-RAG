import streamlit as st
from api_client import api

st.title("🔎 Search Career Guides")
intrebare = st.text_input("Your question")
n = st.slider("Number of results", min_value=1, max_value=5, value=2)

if intrebare:
    ok, rezultate = api("GET", "/cauta", params={"intrebare": intrebare, "n": n}, timeout=30)
    if not ok:
        st.error(rezultate)
        st.stop()

    for r in rezultate:
        with st.container(border=True):
            st.subheader(r["titlu"])
            st.caption(f"Embedding distance: {r['distanta']:.4f} (lower is closer)")
            st.write(r["text"])
