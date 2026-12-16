import streamlit as st
from api_client import api

st.title("📚 IT Career Guides")

CATEGORY_LABELS = {
    "Resume & Portfolio": "Resume & Portfolio",
    "Interviews": "Interviews",
    "Salary Negotiation": "Salary Negotiation",
    "IT Career Paths": "IT Career Paths",
    "On the Job": "On the Job",
    "Other": "Other",
}
CATEGORY_VALUES = {value: label for label, value in CATEGORY_LABELS.items()}

category_label = st.sidebar.selectbox("Category", ["All categories", *CATEGORY_LABELS])

params = {}
if category_label != "All categories":
    params["category"] = CATEGORY_LABELS[category_label]

ok, guides = api("GET", "/guides", params=params)
if not ok:
    st.error(guides)
    st.stop()

if not guides:
    st.info("No guides in this category yet. You can add one on the 'Add a Guide' page.")
    st.stop()

st.caption(f"{len(guides)} guides")

for g in guides:
    with st.container(border=True):
        c_info, c_sterge = st.columns([6, 1])

        with c_info:
            st.markdown(f"**{g['titlu']}**")
            shown_category = CATEGORY_VALUES.get(g["categorie"], g["categorie"])
            st.caption(f"{shown_category} · added on {g['data']} · {len(g["continut"])} characters")
            with st.expander("Content"):
                st.markdown(g["continut"])

        with c_sterge:
            if st.button("Delete", key=f"delete_{g['id']}"):
                ok, rezultat = api("DELETE", f"/guides/{g['id']}")

                if ok:
                    st.rerun()
                else:
                    st.error(rezultat)
