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

st.set_page_config(page_title="Ada pesan buat kamu 💌", page_icon="💌")

if "halaman" not in st.session_state:
    st.session_state.halaman = "tanya"
    st.session_state.nolak = 0


def jawab_ya():
    st.session_state.halaman = "pesan"


def jawab_nggak():
    st.session_state.nolak += 1


if st.session_state.halaman == "tanya":
    st.title(f"Hai, {NAMA_PASANGAN}! 👋")
    st.subheader("Kamu sayang aku nggak? 👉👈")

    nolak = st.session_state.nolak
    if nolak > 0:
        st.warning(RAYUAN_NOLAK[(nolak - 1) % len(RAYUAN_NOLAK)])

    # Makin sering ditolak, tombol "Sayang" makin lebar
    lebar_ya = 1 + nolak
    kolom_ya, kolom_nggak = st.columns([lebar_ya, 1])
    kolom_ya.button(
        "Sayang banget 💖",
        on_click=jawab_ya,
        type="primary",
        use_container_width=True,
    )
    if nolak < len(RAYUAN_NOLAK):
        kolom_nggak.button("Nggak 😜", on_click=jawab_nggak, use_container_width=True)

else:
    st.balloons()
    st.title("Yeay, aku juga sayang kamu! 🥰")
    st.markdown(f"### Buat {NAMA_PASANGAN},")
    st.write(PESAN)

    st.markdown("### Kenapa aku sayang kamu?")
    for i, alasan in enumerate(ALASAN, start=1):
        with st.expander(f"Alasan #{i} 🎁"):
            st.write(alasan)

    st.markdown(f"**Dengan cinta,**  \n{NAMA_KAMU} ❤️")
