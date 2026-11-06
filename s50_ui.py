import streamlit as st

st.set_page_config(page_title="IT Career Mentor", page_icon="🧭", layout="wide")

pagina_ghiduri = st.Page("pages/guides.py", title="Career Guides", icon="📚", default=True)
pagina_adauga = st.Page("pages/add_guide.py", title="Add a Guide", icon="➕")
pagina_cautare = st.Page("pages/search.py", title="Semantic Search", icon="🔎")
pagina_mentor = st.Page("pages/mentor.py", title="AI Mentor", icon="🧭")

navigare = st.navigation([pagina_ghiduri, pagina_adauga, pagina_cautare, pagina_mentor])

navigare.run()
