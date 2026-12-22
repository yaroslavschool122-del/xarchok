import streamlit as st
from PIL import Image, ImageOps
import os

st.set_page_config(page_title="Карточки с фото", layout="wide")

# 1. Имена для 4 карточек
default_names = ["Имя 1", "Некита Гейманиць", "Никита Дуб", "Имя 4"]

# 2. По одной картинке в каждой из 4 колонок
images = [
    ["photo_2026-12-22_10-33-03.jpg"],
    ["IMG_2768.jpg"],
    ["IMG_20261205_215312_375.jpg"],
    ["photo_2026-12-22_10-37-52.jpg"]
]

# --- Боковая панель с паролем только для тебя ---
st.sidebar.title("Админ-панель")
password = st.sidebar.text_input("Введи пароль для изменения имен:", type="password")

if password == "1987":
    st.sidebar.success("Доступ открыт!")
    name1 = st.sidebar.text_input("Имя 1", value=default_names[0])
    name2 = st.sidebar.text_input("Имя 2", value=default_names[1])
    name3 = st.sidebar.text_input("Имя 3", value=default_names[2])
    name4 = st.sidebar.text_input("Имя 4", value=default_names[3])
    names = [name1, name2, name3, name4]
else:
    names = default_names

# --- Основной экран (4 колонки) ---
st.title("Галерея с именами")

columns = st.columns(4)

for i in range(4):
    with columns[i]:
        st.subheader(names[i])
        for img_name in images[i]:
            if os.path.exists(img_name):
                img = Image.open(img_name)
                img_fixed = ImageOps.fit(img, (600, 600), Image.Resampling.LANCZOS)
                st.image(img_fixed, width="stretch")
            else:
                st.warning(f"Добавь файл {img_name}")
