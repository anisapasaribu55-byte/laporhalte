import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# ── Page config ──────────────────────────────────────────────
st.set_page_config(
    page_title="LaporHalte",
    page_icon="🚏",
    layout="wide",
)

# ── Session state — simpan laporan selama sesi ────────────────
if "laporan" not in st.session_state:
    st.session_state.laporan = pd.DataFrame([
        {"id": 1, "nama": "Budi Santoso",    "kontak": "081234567890", "jenis": "Kursi tunggu",       "halte": "Halte CSW",         "alamat": "Jl. Sisingamangaraja",   "wilayah": "Jakarta Selatan", "prioritas": "Tinggi",  "status": "Menunggu",  "waktu": "2026-12-01 08:15"},
        {"id": 2, "nama": "Dewi Rahayu",     "kontak": "089876543210", "jenis": "Lampu penerangan",   "halte": "Halte Bundaran HI", "alamat": "Jl. MH Thamrin",          "wilayah": "Jakarta Pusat",   "prioritas": "Sedang",  "status": "Diproses",  "waktu": "2026-12-01 09:30"},
        {"id": 3, "nama": "Ahmad Fauzi",     "kontak": "082345678901", "jenis": "Atap halte",         "halte": "Halte Semanggi",    "alamat": "Jl. Jend. Sudirman",      "wilayah": "Jakarta Selatan", "prioritas": "Tinggi",  "status": "Selesai",   "waktu": "2026-12-01 10:00"},
        {"id": 4, "nama": "Siti Nurhaliza",  "kontak": "085678901234", "jenis": "Papan informasi",    "halte": "Halte Harmoni",     "alamat": "Jl. Gajah Mada",          "wilayah": "Jakarta Barat",   "prioritas": "Rendah",  "status": "Menunggu",  "waktu": "2026-12-02 07:45"},
        {"id": 5, "nama": "Rizki Pratama",   "kontak": "087654321098", "jenis": "Tempat sampah",      "halte": "Halte Blok M",      "alamat": "Jl. Melawai",             "wilayah": "Jakarta Selatan", "prioritas": "Rendah",  "status": "Diproses",  "waktu": "2026-12-02 11:20"},
        {"id": 6, "nama": "Maya Indah",      "kontak": "081122334455", "jenis": "Lantai halte",       "halte": "Halte Dukuh Atas",  "alamat": "Jl. Jend. Sudirman",      "wilayah": "Jakarta Pusat",   "prioritas": "Tinggi",  "status": "Menunggu",  "waktu": "2026-12-03 08:00"},
        {"id": 7, "nama": "Hendra Wijaya",   "kontak": "083344556677", "jenis": "Fasilitas lainnya",  "halte": "Halte Karet",       "alamat": "Jl. HR Rasuna Said",      "wilayah": "Jakarta Selatan", "prioritas": "Sedang",  "status": "Selesai",   "waktu": "2026-12-03 13:10"},
    ])

JENIS_OPTIONS = [
    "Kursi tunggu", "Atap halte", "Lampu penerangan",
    "Papan informasi", "Tempat sampah", "Lantai halte", "Fasilitas lainnya"
]
WILAYAH_OPTIONS = [
    "Jakarta Pusat", "Jakarta Selatan", "Jakarta Barat",
    "Jakarta Timur", "Jakarta Utara"
]
PRIORITAS_OPTIONS = ["Tinggi", "Sedang", "Rendah"]
STATUS_OPTIONS    = ["Menunggu", "Diproses", "Selesai"]

STATUS_COLOR = {"Menunggu": "🔴", "Diproses": "🟡", "Selesai": "🟢"}

# ── Sidebar — navigasi ────────────────────────────────────────
with st.sidebar:
    st.title("🚏 LaporHalte")
    st.caption("Sistem Pelaporan Kerusakan Fasilitas Umum di Halte")
    st.divider()
    menu = st.radio(
        "Navigasi",
        ["🏠 Dashboard", "📋 Buat Laporan", "📂 Daftar Laporan", "✏️ Update Status"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("v1.0 · LaporHalte 2026")

# ═══════════════════════════════════════════════════════════════
# 1. DASHBOARD
# ═══════════════════════════════════════════════════════════════
if menu == "🏠 Dashboard":
    st.title("Dashboard LaporHalte")
    st.caption("Rekapitulasi laporan kerusakan fasilitas umum di halte")

    df = st.session_state.laporan

    # — Metric cards ——————————————————————————————————————————
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Laporan",   len(df))
    col2.metric("Menunggu",        len(df[df.status == "Menunggu"]))
    col3.metric("Diproses",        len(df[df.status == "Diproses"]))
    col4.metric("Selesai",         len(df[df.status == "Selesai"]))

    pct = round(len(df[df.status == "Selesai"]) / len(df) * 100) if len(df) else 0
    st.progress(pct / 100, text=f"Persentase penyelesaian: **{pct}%**")

    st.divider()

    # — Charts ————————————————————————————————————————————————
    tab1, tab2 = st.tabs(["📊 Per Jenis Kerusakan", "🗺️ Per Wilayah"])

    with tab1:
        rekap_jenis = df.groupby("jenis").size().reset_index(name="jumlah")
        fig = px.bar(
            rekap_jenis, x="jenis", y="jumlah", color="jenis",
            labels={"jenis": "Jenis Kerusakan", "jumlah": "Jumlah Laporan"},
            title="Jumlah Laporan per Jenis Kerusakan",
            color_discrete_sequence=px.colors.qualitative.Set2,
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        rekap_wilayah = df.groupby("wilayah").size().reset_index(name="jumlah")
        fig2 = px.pie(
            rekap_wilayah, names="wilayah", values="jumlah",
            title="Distribusi Laporan per Wilayah",
            color_discrete_sequence=px.colors.qualitative.Pastel,
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.divider()

    # — Tabel ringkasan status ————————————————————————————————
    st.subheader("Rekapitulasi Status Laporan")
    rekap_status = df.groupby(["jenis", "status"]).size().unstack(fill_value=0).reset_index()
    st.dataframe(rekap_status, use_container_width=True, hide_index=True)


# ═══════════════════════════════════════════════════════════════
# 2. BUAT LAPORAN
# ═══════════════════════════════════════════════════════════════
elif menu == "📋 Buat Laporan":
    st.title("Buat Laporan Kerusakan")
    st.caption("Isi formulir di bawah untuk melaporkan kerusakan fasilitas halte")

    with st.form("form_laporan", clear_on_submit=True):
        st.subheader("Data Pelapor")
        c1, c2 = st.columns(2)
        nama   = c1.text_input("Nama Lengkap *", placeholder="Contoh: Budi Santoso")
        kontak = c2.text_input("Nomor Kontak *", placeholder="Contoh: 081234567890")

        st.subheader("Informasi Kerusakan")
        c3, c4 = st.columns(2)
        jenis     = c3.selectbox("Jenis Kerusakan *", JENIS_OPTIONS)
        prioritas = c4.selectbox("Tingkat Prioritas *", PRIORITAS_OPTIONS)

        st.subheader("Lokasi Halte")
        c5, c6, c7 = st.columns(3)
        halte   = c5.text_input("Nama Halte *", placeholder="Contoh: Halte Blok M")
        alamat  = c6.text_input("Alamat *",     placeholder="Contoh: Jl. Melawai")
        wilayah = c7.selectbox("Wilayah *",     WILAYAH_OPTIONS)

        deskripsi = st.text_area(
            "Deskripsi Kerusakan",
            placeholder="Jelaskan kondisi kerusakan secara singkat...",
            height=100,
        )

        submitted = st.form_submit_button("📤 Kirim Laporan", use_container_width=True, type="primary")

    if submitted:
        if not nama or not kontak or not halte or not alamat:
            st.error("⚠️ Mohon lengkapi semua field yang bertanda bintang (*)")
        else:
            df_baru = {
                "id":        len(st.session_state.laporan) + 1,
                "nama":      nama,
                "kontak":    kontak,
                "jenis":     jenis,
                "halte":     halte,
                "alamat":    alamat,
                "wilayah":   wilayah,
                "prioritas": prioritas,
                "status":    "Menunggu",
                "waktu":     datetime.now().strftime("%Y-%m-%d %H:%M"),
            }
            st.session_state.laporan = pd.concat(
                [st.session_state.laporan, pd.DataFrame([df_baru])],
                ignore_index=True,
            )
            st.success(f"✅ Laporan berhasil dikirim! ID Laporan: **#{df_baru['id']}**")
            st.balloons()


# ═══════════════════════════════════════════════════════════════
# 3. DAFTAR LAPORAN
# ═══════════════════════════════════════════════════════════════
elif menu == "📂 Daftar Laporan":
    st.title("Daftar Laporan Masuk")

    df = st.session_state.laporan.copy()

    # — Filter sidebar dalam halaman ——————————————————————————
    col_f1, col_f2, col_f3 = st.columns(3)
    filter_jenis    = col_f1.selectbox("Filter Jenis",     ["Semua"] + JENIS_OPTIONS)
    filter_prioritas = col_f2.selectbox("Filter Prioritas", ["Semua"] + PRIORITAS_OPTIONS)
    filter_status   = col_f3.selectbox("Filter Status",    ["Semua"] + STATUS_OPTIONS)

    if filter_jenis     != "Semua": df = df[df.jenis     == filter_jenis]
    if filter_prioritas != "Semua": df = df[df.prioritas == filter_prioritas]
    if filter_status    != "Semua": df = df[df.status    == filter_status]

    st.caption(f"Menampilkan **{len(df)}** laporan")
    st.divider()

    # — Tabs Tabel / Detail ———————————————————————————————————
    tab_tabel, tab_detail = st.tabs(["Tabel", "Detail Laporan"])

    with tab_tabel:
        tampil = df[["id","waktu","nama","jenis","halte","wilayah","prioritas","status"]].copy()
        tampil["status"] = tampil["status"].apply(lambda s: f"{STATUS_COLOR[s]} {s}")
        st.dataframe(
            tampil.rename(columns={
                "id":"ID","waktu":"Waktu","nama":"Pelapor","jenis":"Jenis Kerusakan",
                "halte":"Nama Halte","wilayah":"Wilayah","prioritas":"Prioritas","status":"Status"
            }),
            use_container_width=True, hide_index=True,
        )

    with tab_detail:
        if df.empty:
            st.info("Tidak ada laporan yang cocok dengan filter.")
        else:
            id_pilih = st.selectbox("Pilih ID Laporan", df["id"].tolist())
            row = df[df.id == id_pilih].iloc[0]
            st.markdown(f"""
| Field | Detail |
|---|---|
| **ID Laporan** | #{row.id} |
| **Waktu Laporan** | {row.waktu} |
| **Nama Pelapor** | {row.nama} |
| **Nomor Kontak** | {row.kontak} |
| **Jenis Kerusakan** | {row.jenis} |
| **Tingkat Prioritas** | {row.prioritas} |
| **Nama Halte** | {row.halte} |
| **Alamat** | {row.alamat} |
| **Wilayah** | {row.wilayah} |
| **Status** | {STATUS_COLOR[row.status]} {row.status} |
""")


# ═══════════════════════════════════════════════════════════════
# 4. UPDATE STATUS
# ═══════════════════════════════════════════════════════════════
elif menu == "✏️ Update Status":
    st.title("Update Status Perbaikan")
    st.caption("Halaman khusus petugas untuk memperbarui status penanganan laporan")

    df = st.session_state.laporan

    id_list = df["id"].tolist()
    id_pilih = st.selectbox(
        "Pilih ID Laporan",
        id_list,
        format_func=lambda i: f"#{i} — {df[df.id==i].iloc[0]['halte']} ({df[df.id==i].iloc[0]['jenis']})"
    )

    row = df[df.id == id_pilih].iloc[0]

    st.info(f"""
**Pelapor:** {row['nama']}  
**Jenis Kerusakan:** {row['jenis']}  
**Halte:** {row['halte']}, {row['wilayah']}  
**Status Saat Ini:** {STATUS_COLOR[row['status']]} {row['status']}
""")

    status_baru = st.selectbox(
        "Ubah Status Menjadi",
        STATUS_OPTIONS,
        index=STATUS_OPTIONS.index(row["status"]),
    )

    if st.button("💾 Simpan Perubahan", type="primary"):
        st.session_state.laporan.loc[
            st.session_state.laporan.id == id_pilih, "status"
        ] = status_baru
        st.success(f"✅ Status laporan #{id_pilih} berhasil diubah menjadi **{status_baru}**")
        st.rerun()
