import streamlit as st

tab1, tab2, tab3 = st.tabs(["Вкладка 1", "Вкладка 2", "🔗 Корисні посилання"])

with tab1:
    pass

with tab2:
    pass

with tab3:
    st.subheader("Мої улюблені навчальні сайти та ігри")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("🐍 [Python.org — Офіційна документація](https://python.org)")
        st.markdown("🎈 [Streamlit — Документація фреймворку](https://streamlit.io)")
        
    with col2:
        st.markdown("🧩 [Codewars — Задачі з програмування](https://codewars.com)")d
        st.markdown("🎮 [CheckiO — Навчальна гра на Python](https://checkio.org)")
