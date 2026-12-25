import streamlit as st
from storage.local_storage import ensure_data_dirs, list_images

st.set_page_config(page_title="YOLO Inventory", page_icon="📦", layout="wide")
ensure_data_dirs()

st.title("📦 YOLO Inventory")
st.caption("Local-first image collection and object detection")

images = list_images()
a, b, c = st.columns(3)
a.metric("Foto terkumpul", len(images))
b.metric("Folder crops", "data/crops")
c.metric("Mode", "Local")

st.subheader("Mulai")
st.write("Kumpulkan foto dari kamera atau galeri, lalu analisis objek dengan YOLO.")
left, right = st.columns(2)
with left:
    st.page_link("pages/1_Camera.py", label="📷 Buka Kamera", use_container_width=True)
with right:
    st.page_link("pages/2_Album.py", label="🖼️ Buka Album", use_container_width=True)

st.info("Data disimpan di folder data/ pada mesin yang menjalankan aplikasi. Belum ada sinkronisasi cloud.")
import streamlit as st
from storage.local_storage import ensure_data_dirs, list_images

st.set_page_config(page_title="YOLO Inventory", page_icon="📦", layout="wide")
ensure_data_dirs()

st.title("📦 YOLO Inventory")
st.caption("Local-first image collection and object detection")

images = list_images()
a, b, c = st.columns(3)
a.metric("Foto terkumpul", len(images))
b.metric("Folder crops", "data/crops")
c.metric("Mode", "Local")

st.subheader("Mulai")
st.write("Kumpulkan foto dari kamera atau galeri, lalu analisis objek dengan YOLO.")
left, right = st.columns(2)
with left:
    st.page_link("pages/1_Camera.py", label="📷 Buka Kamera", use_container_width=True)
with right:
    st.page_link("pages/2_Album.py", label="🖼️ Buka Album", use_container_width=True)

st.info("Data disimpan di folder data/ pada mesin yang menjalankan aplikasi. Belum ada sinkronisasi cloud.")
