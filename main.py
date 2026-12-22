import streamlit as st
from PIL import Image, ImageOps
import json
import os

st.set_page_config(page_title="Карточки с фото", layout="wide")

DATA_FILE = "names.json"

# Загружаем сохраненные имена или ставим стандартные
if os.path.exists(DATA_FILE):
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        names = json.load(f)
else:
    names = ["Илья Шахин", "Некита Гейманиць", "Никита Дуб"]

# Точные названия твоих картинок из папки слева
images = [
    "2026-11-29_200333.png",
    "IMG_2768.jpg",
    "IMG_20261205_215312_375.jpg"
]

# --- Боковая панель с паролем только для тебя ---
st.sidebar.title("Админ-панель")
password = st.sidebar.text_input("Введи пароль для изменения имен:", type="password")

if password == "1987":
    st.sidebar.success("Доступ открыт!")
    new_name1 = st.sidebar.text_input("Имя 1", value=names[0])
    new_name2 = st.sidebar.text_input("Имя 2", value=names[1])
    new_name3 = st.sidebar.text_input("Имя 3", value=names[2])

    if st.sidebar.button("Сохранить имена"):
        names = [new_name1, new_name2, new_name3]
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(names, f, ensure_ascii=False)
        st.rerun()

# --- Основной экран ---
st.title("Галерея с именами")

col1, col2, col3 = st.columns(3)
columns = [col1, col2, col3]

for i in range(3):
    with columns[i]:
        st.subheader(names[i])
        if os.path.exists(images[i]):
            img = Image.open(images[i])
            # Делаем все фото строго одного размера (600x600) с аккуратной обрезкой по центру
            img_fixed = ImageOps.fit(img, (600, 600), Image.Resampling.LANCZOS)
            st.image(img_fixed, use_container_width=True)
        else:
            st.warning(f"Файл {images[i]} не найден")
