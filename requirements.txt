import streamlit as st

# 1. Знайдіть створення вкладок і додайте третю (tab3)
# Залиште ваші попередні назви для перших двох вкладок замість "Вкладка 1" та "Вкладка 2"
tab1, tab2, tab3 = st.tabs(["Вкладка 1", "Вкладка 2", "🔗 Корисні посилання"])

with tab1:
    # Ваш попередній код для першої вкладки
    pass

with tab2:
    # Ваш попередній код для другої вкладки
    pass

# 2. Опис вмісту третьої вкладки
with tab3:
    st.subheader("Мої улюблені навчальні сайти та ігри")
    
    # Створюємо дві колонки
    col1, col2 = st.columns(2)
    
    # Перша колонка (мінімум 2 посилання)
    with col1:
        st.markdown("🐍 [Python.org — Офіційна документація](https://python.org)")
        st.markdown("🎈 [Streamlit — Документація фреймворку](https://streamlit.io)")
        
    # Друга колонка (мінімум 2 посилання)
    with col2:
        st.markdown("🧩 [Codewars — Задачі з програмування](https://codewars.com)")
        st.markdown("🎮 [CheckiO — Навчальна гра на Python](https://checkio.org)")
