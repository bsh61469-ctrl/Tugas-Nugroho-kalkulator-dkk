import streamlit as st

# --- Konfigurasi Halaman ---
st.set_page_config(
    page_title="Kalkulator Streamlit Sederhana",
    layout="centered"
)

## 🧮 Judul dan Deskripsi
st.title("🧮 Kalkulator Streamlit Sederhana")
st.markdown("Masukkan dua angka dan pilih operasi untuk menghitung hasilnya.")

# --- Input Angka ---
col1, col2 = st.columns(2)

with col1:
    angka1 = st.number_input("Masukkan Angka Pertama", value=0.0, step=0.1, key="num1")

with col2:
    angka2 = st.number_input("Masukkan Angka Kedua", value=0.0, step=0.1, key="num2")

# --- Pilihan Operasi ---
operasi = st.selectbox(
    "Pilih Operasi",
    ('Tambah (+)', 'Kurang (-)', 'Kali (*)', 'Bagi (/)')
)

# --- Fungsi Perhitungan ---
def hitung_hasil(a, b, op):
    """Melakukan perhitungan berdasarkan operasi yang dipilih."""
    try:
        if op == 'Tambah (+)':
            return a + b
        elif op == 'Kurang (-)':
            return a - b
        elif op == 'Kali (*)':
            return a * b
        elif op == 'Bagi (/)' and b != 0:
            return a / b
        elif op == 'Bagi (/)':
            # Kasus pembagian dengan nol
            return "Error: Pembagian dengan nol tidak diizinkan."
        else:
            return "Operasi tidak valid."
    except Exception as e:
        return f"Terjadi kesalahan: {e}"

# --- Tombol Hitung ---
if st.button("Hitung Hasil"):
    hasil = hitung_hasil(angka1, angka2, operasi)
    
    # Menampilkan Hasil
    st.subheader("✅ Hasil Perhitungan")
    
    if isinstance(hasil, (int, float)):
        # Format angka hasil dengan dua desimal untuk tampilan yang lebih rapi
        st.success(f"Hasil dari {angka1} {operasi.split(' ')[1]} {angka2} adalah **{hasil:,.2f}**")
    else:
        # Menampilkan pesan error jika terjadi
        st.error(hasil)

# --- Garis Pemisah ---
st.markdown("---")
st.caption("Aplikasi sederhana dibuat dengan Streamlit")
