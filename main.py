import streamlit as st

# 1. Налаштування сторінки
st.set_page_config(page_title="Smart Photo Editor", layout="wide")

# 2. Заголовок та опис
st.title("Smart Photo Editor 🎨")
st.write("Зручний вебзастосунок для швидкого редагування та застосування фільтрів до ваших фотографій.")

# 3. Бічна панель (Sidebar)
st.sidebar.header("Налаштування фільтрів")
selected_filter = st.sidebar.selectbox(
    "Оберіть фільтр:",
    ["Оригінал", "Чорно-білий", "Сепія", "Розмиття", "Підвищення різкості", "Інверсія кольорів"]
)

# Кнопка завантаження (зазначена в блоці «Очікуваний результат»)
st.sidebar.file_uploader("Завантажити фотографію", type=["jpg", "jpeg", "png"])

# 4. Відображення фотографій у двох колонках
# Вкажіть назву вашого файлу з фотографією (покладіть його в папку з main.py)
image_path = "photo.png"

col1, col2 = st.columns(2)

with col1:
    st.subheader("Оригінальне фото")
    st.image(image_path, use_container_width=True)

with col2:
    st.subheader("Оброблене фото")
    st.image(image_path, use_container_width=True)
