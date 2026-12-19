import streamlit as st
import cv2
import numpy as np
from PIL import Image
import io

st.set_page_config(page_title="Smart Photo editor", layout='wide')
st.title('Smart photo Editor')
st.write('Upload you photo')

st.sidebar.header('Filter Settings')
uploaded_file = st.sidebar.file_uploader('Choose the photo...', type=['jpg', 'jpeg', 'png'])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    img_array = np.array(image)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader('Original photo')
        st.image(img_array, use_container_width=True)

    filter_option = st.sidebar.selectbox(
        'Choose the filter:',
        ["Original", 'White-Black',
         'Blur', 'Saturation',
         'Contrast', 'Inversion'])

    processed_img = img_array.copy()

    if filter_option == 'White-Black':
        gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        processed_img = cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)

    with col2:
        st.subheader('Filtered photo')
        st.image(processed_img)
