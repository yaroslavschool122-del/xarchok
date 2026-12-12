import streamlit as st

# Настройка страницы
st.set_page_config(page_title="Мой сайт", page_icon="🚀", layout="centered")

st.title("🚀 Мой первый сайт на Streamlit")

# --- СПИСОК ЛЮБИМЫХ ПРЕДМЕТОВ ---
# Ты можешь менять, добавлять или удалять предметы прямо в этом списке!
favorite_subjects = [
    "Информатика 💻",
    "Математика 📐",
    "Физкультура ⚽",
    "Английский язык 🇬🇧"
]

st.header("📚 Мои любимые предметы")
for subject in favorite_subjects:
    st.write(f"- {subject}")

st.divider() # Разделительная линия

# --- КАЛЬКУЛЯТОР ---
st.header("🧮 Калькулятор")

# Создаем две колонки для удобного ввода чисел
col1, col2 = st.columns(2)
with col1:
    num1 = st.number_input("Первое число", value=0.0, step=1.0)
with col2:
    num2 = st.number_input("Второе число", value=0.0, step=1.0)

# Выбор действия
operation = st.selectbox("Выбери действие", ["Сложение (+)", "Вычитание (-)", "Умножение (*)", "Деление (/)"])

# Кнопка и расчет результата
if st.button("Посчитать"):
    if operation == "Сложение (+)":
        st.success(f"Результат: {num1 + num2}")
    elif operation == "Вычитание (-)":
        st.success(f"Результат: {num1 - num2}")
    elif operation == "Умножение (*)":
        st.success(f"Результат: {num1 * num2}")
    elif operation == "Деление (/)":
        if num2 != 0:
            st.success(f"Результат: {num1 / num2}")
        else:
            st.error("Ошибка: на ноль делить нельзя!")
