import streamlit as st

# ====== GANTI BAGIAN INI ======
NAMA_PASANGAN = "Asyaaaa"
NAMA_KAMU = "Ipooo"
PESAN = (
    "Asyaaaa, makasih ya udah jadi orang favoritnya Ipooo. "
    "Sama kamu, hal biasa jadi seru, capek jadi ringan, "
    "dan HP jadi sering aku cek (nungguin chat kamu, hehe). "
    "Aku nggak janji jadi orang paling sempurna, tapi aku janji "
    "tetap sayang, tetap dengerin, dan tetap nawarin makan "
    "walaupun jawabanmu 'terserah'. Mau ya bareng aku terus? 🤍"
)
ALASAN = [
    "Senyum kamu itu charger-nya Ipooo. Sekali lihat, langsung 100% 🔋",
    "Ngambek aja lucu, apalagi kalau lagi nggak ngambek 😚",
    "Sama kamu, diam-diaman pun tetap nyaman 🫶",
    "Kamu bikin aku pengin jadi versi Ipooo yang lebih baik 🌱",
    "Nama kamu huruf 'a'-nya banyak, sebanyak sayangku ke kamu 💘",
]
# ==============================

RAYUAN_NOLAK = [
    "Eh, kepencet ya? Coba lagi 🥺",
    "Yakin? Aku udah ngoding demi ini lho 💻",
    "Aku traktir seblak deh 🌶️",
    "Tombol 'Nggak' lagi rusak, pencet yang satunya aja 😌",
]

JANJI = [
    "Dengerin cerita kamu, termasuk yang episodenya panjang 📖",
    "Nggak rebutan suapan terakhir (diusahakan) 🍟",
    "Minta maaf duluan kalau aku salah, bukan malah ngelawak 🙇",
    "Tetap pilih kamu, di hari seru maupun hari capek 🤍",
]
KUPON = {
    "🍜 Kupon Jajan": "Berlaku untuk 1x jajan sepuasnya. Ipooo yang bayar!",
    "🤗 Kupon Peluk": "Bisa dipakai kapan aja, tanpa masa kedaluwarsa.",
    "😤 Kupon Ngambek": "1x boleh ngambek, Ipooo wajib bujuk sampai senyum.",
}

st.set_page_config(page_title="Ada pesan buat kamu 💌", page_icon="💌")

if not isinstance(st.session_state.get("halaman"), int):
    st.session_state.halaman = 1
    st.session_state.nolak = 0

TOTAL = 7


def pindah(langkah):
    st.session_state.halaman += langkah


def jawab_nggak():
    st.session_state.nolak += 1


def ulang():
    st.session_state.halaman = 1
    st.session_state.nolak = 0


def navigasi(teks_lanjut):
    st.write("")
    kiri, kanan = st.columns([1, 2])
    kiri.button("⬅️ Balik", on_click=pindah, args=(-1,), use_container_width=True)
    kanan.button(
        teks_lanjut,
        on_click=pindah,
        args=(1,),
        type="primary",
        use_container_width=True,
    )


halaman = st.session_state.halaman
st.progress(halaman / TOTAL)

if halaman == 1:
    st.title(f"Hai, {NAMA_PASANGAN}! 👋")
    st.subheader("Kamu sayang aku nggak? 👉👈")
    nolak = st.session_state.nolak
    if nolak > 0:
        st.warning(RAYUAN_NOLAK[(nolak - 1) % len(RAYUAN_NOLAK)])
    kolom_ya, kolom_nggak = st.columns([1 + nolak, 1])
    kolom_ya.button(
        "Sayang banget 💖",
        on_click=pindah,
        args=(1,),
        type="primary",
        use_container_width=True,
    )
    if nolak < len(RAYUAN_NOLAK):
        kolom_nggak.button("Nggak 😜", on_click=jawab_nggak, use_container_width=True)

elif halaman == 2:
    st.balloons()
    st.title("Yeay, aku juga sayang kamu! 🥰")
    st.write("Sebentar, jangan ditutup dulu. Ipooo punya sesuatu buat kamu...")
    navigasi("Apa tuh? 👀")

elif halaman == 3:
    st.title("Surat kecil 💌")
    st.markdown(f"### Buat {NAMA_PASANGAN},")
    st.write(PESAN)
    navigasi("Lanjut, masih ada 🌷")

elif halaman == 4:
    st.title("Kenapa aku sayang kamu? 🎁")
    st.write("Buka satu-satu ya.")
    for i, alasan in enumerate(ALASAN, start=1):
        with st.expander(f"Alasan #{i}"):
            st.write(alasan)
    navigasi("Udah dibuka semua ✨")

elif halaman == 5:
    st.title("Janji-janji Ipooo 🤞")
    st.write("Centang yang mau kamu tagih:")
    for janji in JANJI:
        st.checkbox(janji)
    navigasi("Oke, dicatat 📝")

elif halaman == 6:
    st.title("Hadiah buat kamu 🎟️")
    st.write("Pilih satu kupon, lalu screenshot dan kirim ke Ipooo!")
    pilihan = st.radio("Mau yang mana?", list(KUPON), index=None)
    if pilihan:
        st.success(KUPON[pilihan])
    navigasi("Satu lagi... 💍")

else:
    st.snow()
    st.title(f"{NAMA_PASANGAN}, makasih udah jadi rumahku 🏡")
    st.write(
        "Kalau disuruh milih lagi dari awal, aku tetap bakal cari kamu. "
        "Mungkin pakai nyasar dikit, tapi pasti ketemu. 🤭"
    )
    st.markdown("## I love you, Asyaaaa ❤️")
    st.markdown(f"**Dengan cinta,**  \n{NAMA_KAMU}")
    st.button("Baca lagi dari awal 🔁", on_click=ulang)
