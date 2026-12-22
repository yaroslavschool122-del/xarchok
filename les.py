import streamlit as st
from PIL import Image, ImageOps
import os

st.set_page_config(page_title="Карточки с фото", layout="wide")

# 1. Имена сверху над верхними фото (для 4 колонок)
default_top_names = ["Имя 1", "Некита Гейманиць", "Никита Дуб", "Имя 4"]

# 2. Верхний ряд из 4 картинок
top_images = [
    "photo_2026-12-22_10-33-03.jpg",
    "IMG_2768.jpg",
    "IMG_20261205_215312_375.jpg",
    "photo_2026-12-22_10-37-52.jpg"
]

# 3. Ряд из 4 имен под верхними фотками
default_bottom_names = ["Илья ШАхин", "Саксон", "Пердун", "?"]

# 4. Нижний ряд картинок (все 4 колонки теперь заполнены)
bottom_images = [
    "photo_2026-12-22_11-10-49.jpg", # 1-я колонка (новое фото)
    "photo_2026-12-22_10-47-31.jpg", # 2-я колонка
    "photo_2026-12-22_10-47-26.jpg", # 3-я колонка
    "IMG_20260721_181011_220.jpg"    # 4-я колонка (второе новое фото)
]

# --- Боковая панель с паролем только для тебя ---
st.sidebar.title("Админ-панель")
password = st.sidebar.text_input("Введи пароль для изменения:", type="password")

top_names = []
bottom_names = []

if password == "1987":
    st.sidebar.success("Доступ открыт!")
    st.sidebar.markdown("### Верхние имена")
    for i in range(4):
        t_name = st.sidebar.text_input(f"Верхнее имя #{i + 1}", value=default_top_names[i], key=f"top_{i}")
        top_names.append(t_name)
        
    st.sidebar.markdown("### Нижний ряд (под верхними фото)")
    for i in range(4):
        b_name = st.sidebar.text_input(f"Нижнее имя #{i + 1}", value=default_bottom_names[i], key=f"bot_{i}")
        bottom_names.append(b_name)
else:
    top_names = default_top_names
    bottom_names = default_bottom_names

# --- Основной экран ---
st.title("Галерея с именами")

columns = st.columns(4)

for i in range(4):
    with columns[i]:
        # Верхнее имя
        st.subheader(top_names[i])
        
        # Верхняя фотография
        if os.path.exists(top_images[i]):
            img = Image.open(top_images[i])
            img_fixed = ImageOps.fit(img, (600, 600), Image.Resampling.LANCZOS)
            st.image(img_fixed, width="stretch")
        else:
            st.warning(f"Добавь файл {top_images[i]}")
            
        # Нижнее имя
        st.subheader(bottom_names[i])
        
        # Нижняя фотография
        if bottom_images[i] is not None:
            if os.path.exists(bottom_images[i]):
                img_b = Image.open(bottom_images[i])
                img_b_fixed = ImageOps.fit(img_b, (600, 600), Image.Resampling.LANCZOS)
                st.image(img_b_fixed, width="stretch")
            else:
                st.warning(f"Добавь файл {bottom_images[i]}")
