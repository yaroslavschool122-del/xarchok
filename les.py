import streamlit as st
from PIL import Image, ImageOps
import os

st.set_page_config(page_title="Карточки с фото", layout="wide")

# 1. Имена (меняй прямо здесь)
default_names = ["Гомосучка", "Некита Гейманиць", "Никита Дуб"]

# 2. Названия картинок из папки (первая уже обновлена)
images = [
    "photo_2026-12-22_10-33-03.jpg",
    "IMG_2768.jpg",
    "IMG_20261205_215312_375.jpg"
]

# --- Боковая панель с паролем только для тебя ---
st.sidebar.title("Админ-панель")
password = st.sidebar.text_input("Введи пароль для изменения имен:", type="password")

if password == "1987":
    st.sidebar.success("Доступ открыт!")
    name1 = st.sidebar.text_input("Имя 1", value=default_names[0])
    name2 = st.sidebar.text_input("Имя 2", value=default_names[1])
    name3 = st.sidebar.text_input("Имя 3", value=default_names[2])
    names = [name1, name2, name3]
else:
    names = default_names

# --- Основной экран ---
st.title("Галерея с именами")

col1, col2, col3 = st.columns(3)
columns = [col1, col2, col3]

for i in range(3):
    with columns[i]:
        st.subheader(names[i])
        if os.path.exists(images[i]):
            img = Image.open(images[i])
            img_fixed = ImageOps.fit(img, (600, 600), Image.Resampling.LANCZOS)
            st.image(img_fixed, width="stretch")
        else:
            st.warning(f"Файл {images[i]} не найден")
