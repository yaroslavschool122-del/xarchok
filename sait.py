import streamlit as st
import cv2
import numpy as np
import io
from PIL import Image

st.set_page_config(page_title='Smart Photo Editor', layout='wide')
st.title("📷 Smart Photo Editor")
st.write("Завантажте фото та застосуйте до нього інтелектуальні фільтри")

st.sidebar.header('Filter setup')
