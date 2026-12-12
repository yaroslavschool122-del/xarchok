import streamlit as st

tab1, tab2, tab3 = st.tabs(["Вкладка 1", "Вкладка 2", "Конвертер температури"])

with tab1:
    pass

with tab2:
    pass

with tab3:
    st.subheader("🌡️ Конвертер температури")
    
    celsius = st.number_input("Введіть температуру в градусах Цельсія (°C):", value=0.0, step=1.0)
    
    if st.button("Конвертувати"):
        fahrenheit = (celsius * 9 / 5) + 32
        
        # 4. Виведення результату
        st.success(f"{celsius} °C = {fahrenheit:.2f} °F")
Remove-Item -Recurse -Force C:\Users\grokh\.git
