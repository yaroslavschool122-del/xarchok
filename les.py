import streamlit as st
from PIL import Image, ImageOps
import os

st.set_page_config(page_title="Карточки с фото", layout="wide")

# 1. Верхний ряд имен (для 4 колонок)
default_top_names = ["Гомосучка", "Некита Гейманиць", "Никита Дуб", "Ярослав Гроховський"]

# 2. Верхний ряд из 4 картинок
top_images = [
    "photo_2026-12-22_10-33-03.jpg",
    "IMG_2768.jpg",
    "IMG_20261205_215312_375.jpg",
    "photo_2026-12-22_10-37-52.jpg"
]

# 3. Надписи над двумя новыми фото
default_bottom_names = ["Пердунчик", "Саксон "]

# 4. Два новых фото с твоих вкладок
bottom_images = [
    "photo_2026-12-22_11-10-49.jpg",
    "IMG_20260721_181011_220.jpg"
]

# --- Боковая панель с паролем только для тебя ---
st.sidebar.title("Админ-панель")
password = st.sidebar.text_input("Введи пароль для изменения:", type="password")

top_names = []
bottom_names = []

if password == "1987":
    st.sidebar.success("Доступ открыт!")
    st.sidebar.markdown("### Верхний ряд (4 имени)")
    for i in range(4):
        t_name = st.sidebar.text_input(f"Верхнее имя #{i + 1}", value=default_top_names[i], key=f"top_{i}")
        top_names.append(t_name)

    st.sidebar.markdown("### Нижний ряд (2 новых фото)")
    for i in range(2):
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
        # Верхнее имя и верхнее фото
        st.subheader(top_names[i])
        if os.path.exists(top_images[i]):
            img = Image.open(top_images[i])
            img_fixed = ImageOps.fit(img, (600, 600), Image.Resampling.LANCZOS)
            st.image(img_fixed, width="stretch")
        else:
            st.warning(f"Добавь файл {top_images[i]}")

        # В 1-й и 2-й колонках добавляем надпись и новое фото снизу
        if i < 2:
            st.subheader(bottom_names[i])
            if os.path.exists(bottom_images[i]):
                img_b = Image.open(bottom_images[i])
                # Для первого нового фото (i == 0) поднимаем кадр выше к лицу (0.15)
                focus_y = 0.15 if i == 0 else 0.5
                img_b_fixed = ImageOps.fit(img_b, (600, 600), Image.Resampling.LANCZOS, centering=(0.5, focus_y))
                st.image(img_b_fixed, width="stretch")
            else:
                st.warning(f"Добавь файл {bottom_images[i]}")
