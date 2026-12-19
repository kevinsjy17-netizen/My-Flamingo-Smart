import streamlit as st
import logic  
# Aktifkan kembali jika file logic.py sudah ada di folder yang sama

st.set_page_config(page_title="Summarecon Dahlia Smart Home", page_icon="🏡", layout="wide")

st.title("🏡 Summarecon The Flamingo Springs Smart Home")
st.subheader("Home Energy & Water Usage Dashboard")

tab_listrik, tab_air, tab_enviromental, tab_maintain = st.tabs([
    "⚡ Energi Listrik", 
    "💧 Konsumsi Air", 
    "🍀♻ Enviromental",
    "⚙ Maintain"  
])

# --- TAB 1: ENERGI LISTRIK ---
with tab_listrik:
    st.subheader("Estimasi Penggunaan Listrik")
    if "total_w" not in st.session_state:
        st.session_state.total_w = 0.0
    if "biaya" not in st.session_state:
        st.session_state.biaya = 0.0

    col1, col2, col3 = st.columns(3)

    with col1:
        w_ac = st.number_input("Watt AC (HVAC ❄🌫)", min_value=0, max_value=3000, value=180, step=10)
        durasi_AC = st.number_input("Durasi AC (Jam/hari)", min_value=0.0, max_value=24.0, value=8.0)
        jumlah_AC = st.number_input("Jumlah AC", min_value=0, max_value=30, value=2)

    with col2:
        w_lampu = st.number_input("Watt Lampu 💡🔋", min_value=0, max_value=1000, value=60, step=5)
        durasi_lampu = st.number_input("Durasi Lampu (Jam/hari)", min_value=0.0, max_value=24.0, value=12.0)
        jumlah_lampu = st.number_input("Jumlah Lampu", min_value=0, max_value=30, value=10)

    with col3:
        w_lain = st.number_input("Watt Lain (Others)", min_value=0, max_value=200, value=80, step=10)
        jumlah = st.number_input("Jumlah Penghuni/Ruang", min_value=1.0, max_value=50.0, value=3.0)

    if st.button("Hitung Estimasi Listrik", use_container_width=True):
        st.session_state.total_w = w_ac + w_lampu + w_lain
        st.session_state.biaya = st.session_state.total_w * 1500

        rata_rata_w = st.session_state.total_w / jumlah if jumlah > 0 else 0.0
        st.caption(f"Rata-rata pemakaian: {rata_rata_w:.1f} Wh")

        # PERBAIKAN: Dibungkus ke DataFrame agar st.bar_chart tidak error
        import pandas as pd
        st.caption("Beban Rata-Rata ⚡📊")
        df_beban = pd.DataFrame({
            "Perangkat": ["AC (HVAC)", "Lampu", "Lainnya"],
            "Watt": [w_ac, w_lampu, w_lain]
        }).set_index("Perangkat")
        st.bar_chart(df_beban)

        st.caption("Durasi Pemakaian (Jam) ⏲📈")
        df_durasi = pd.DataFrame({
            "Perangkat": ["AC (HVAC)", "Lampu"],
            "Durasi (Jam)": [durasi_AC, durasi_lampu]
        }).set_index("Perangkat")
        st.bar_chart(df_durasi)

    if st.session_state.biaya > 1000000:
        st.warning("⚠️ Awas! Tagihan listrik berpotensi bengkak.")
    else:
        st.success("✅ Penggunaan listrik tergolong ramah lingkungan.")

    st.metric(
        "Estimasi Biaya Sebulan",
        f"Rp {st.session_state.biaya:,.0f}",
        f"{st.session_state.total_w:.1f} Wh"
    )

# --- TAB 2: KONSUMSI AIR ---
with tab_air:
    st.subheader("Pemantauan Konsumsi Air")

    col_air1, col_air2 = st.columns(2)
    with col_air1:
        total_penghuni = st.number_input("Jumlah Penghuni", min_value=1, value=3)
    with col_air2:
        water_flow = st.slider("Pemakaian Air Harian (Liter)", 1, 1000, 150)

    if st.button("Cek Konsumsi Air", use_container_width=True):
        air_per_orang = water_flow / total_penghuni
        st.metric("Rata-rata Pemakaian per Orang", f"{air_per_orang:.0f} Liter/hari")

        if air_per_orang > 150:
            st.warning("⚠️ Penggunaan air berlebih. Segera matikan keran jika tidak dipakai.")
        else:
            st.success("✅ Penggunaan air sangat hemat dan ramah lingkungan.")

import altair as alt
import pandas as pd
import streamlit as st

st.divider()
# --- Enviroment Monitor ---
with tab_enviromental:
    st.subheader("Enviroment Monitor")

    colWasteManagement_1, colCleaning_2, colCare_3 = st.columns(3)
    with colWasteManagement_1:
        st.caption("Waste Management")
        jenis_sampah = st.selectbox(
            "Jenis Sampah",
            ["organik", "anorganik", "b3"]
        )
        kapasitas_sampah = st.slider(
            "Kapasitas Volume Sampah", 
            min_value=0.0, 
            max_value=115.0, 
            value=15.0,
            step=1.0
        )
        kadar_co2 = st.number_input(
            "Kadar Karbon Dioksida (ppm)", 
            min_value=0.0, 
            max_value=5000.0,
            value=110.7,
            step=10.0
        )
        odor = st.selectbox("Indikator Bau", ["Normal", "Kurang Enak", "Menyengat"])
        jam_angkut = st.slider("Jadwal Angkut", min_value=0.0, max_value=11, value=0)

        st.metric("Volume Sampah", f"{kapasitas_sampah:.0f}%")
        st.metric("Kadar CO2", f"{kadar_co2:.0f} ppm")
        st.metric("Status Bau", odor)

        if kapasitas_sampah >= 80 or odor == "Menyengat" or kadar_co2 > 1200:
            st.warning("Tempat Sampah Anda Sudah Penuh & Berbahaya Segera Jadwalkan Penjemputan Sampah Sebelum H-3.")
        else:
            st.success("Kondisi Lingkungan Aman.")

    with colCleaning_2:
        st.caption("Cleaning")
        aktivitas_perawatan = st.selectbox("Moda Pembersih", ["Nyapu & pel harian", "Cleaning Total", "Perawatan Khusus", "Reboisasi"])
        riwayat_bersih = st.slider("Riwayat Kebersihan", min_value=0, max_value=30, value=4)
        jumlah_orang_env = st.slider("Jumlah Orang", min_value=0, max_value=40, value=2)

        skor_bersih = min(100, riwayat_bersih * 6 + jumlah_orang_env * 4)
        st.metric("Tingkat Kenyamanan Huni", f"{skor_bersih}%")

        if riwayat_bersih >= 7 or skor_bersih > 75:
            st.warning(f"Waktunya Lakukan: {aktivitas_perawatan} Lingkungan & Taman Anda untuk dihuni!")
        else:
            st.success("Kondisi Lingkungan Anda Sangat Nyaman.")

    with colCare_3:
        st.caption("Interior Care")
        musim_hujan = st.checkbox("Musim Hujan", value=True)
        kondisi_tembok = st.selectbox("Kondisi Tembok", ["Bagus", "Cat Robek", "Retak", "Rembes"])
        umur_cat = st.slider("Umur Cat", min_value=0, max_value=365, value=187)

        batas_hari = 90 if musim_hujan else 180
        st.metric("Batas Cek Interior", f"{batas_hari} hari")
        
        if kondisi_tembok != "Bagus" or umur_cat >= batas_hari:
            st.warning(f"Diperlukan Segera Perawatan: {kondisi_tembok}-cek rembes/cat/perbaikan.")
        else:
            st.success("Kondisi Interior Rumah Anda Masih Bagus.")

    st.markdown("---")
    st.subheader("📊 Analisis Lingkungan & Perawatan")

    skor_tembok = min(100, int(umur_cat / max(batas_hari, 1)) * 100)

    st.write("**Chart Batang: **")
    df_env_bar = pd.DataFrame({
        "Indikator": [
            "Kapasitas Sampah(%)", 
            "Riwayat Bersih(%)", 
            "Umur Tembok(%)",
            "Ambang"
        ],
        "Skor": [
            float(kapasitas_sampah),
            float(skor_bersih),
            float(skor_tembok),
            80.0
        ]
    }).set_index("Indikator")
    st.bar_chart(df_env_bar, horizontal=True, height=320)

# --- PREVENTIVE MAINTENANCE MONITOR ---
with tab_maintain:
    st.subheader("Preventive Maintenance Monitor")

    col_AC1, col_Lampu2, col_PamAir3, col_WaterPurify4, col_Filter5 = st.columns(5)
    with col_AC1:
        st.caption("HVAC Performance 🌬❄")
        # PERBAIKAN: Semua angka disamakan menjadi float (.0)
        suhu_ruangan = st.slider("Suhu Ruangan (°C)", min_value=0.0, max_value=38.0, value=22.7)
        tekanan_freon = st.slider("Tekanan Freon (PSI)", min_value=0.0, max_value=450.0, value=227.7)
        perf_index = st.slider("HVAC Performance (%)", min_value=0, max_value=100, value=97)
        status_fisik = st.selectbox(
            "Kondisi Fisik (Ada Bocor/beku)", 
            ["Normal", "Netes Ringan", "Bocor Parah", "Beku total"]
        )
                                   
        st.metric("HVAC Performance", value=f"{perf_index}%", delta="+1.5%")
        st.metric("Suhu Ruangan", value=f"{suhu_ruangan} °C", delta="+2.0 °C (Normal)")
        st.metric("Tekanan Freon", value=f"{tekanan_freon} PSI", delta="-120 PSI")
        st.metric("Indikator Fisik", status_fisik)
        
        if (
            status_fisik != "Normal"
            or suhu_ruangan >= 28 
            or tekanan_freon < 120 
            or perf_index <= 50 
        ):
            st.warning(
                f"Status: HVAC perlu pemeriksaan preventif sebelum H-5. Indikator FIsik: {status_fisik})."
            )
        else:
            st.success("Status: HVAC sangat baik.")

    with col_Lampu2:
        st.caption("Lighting Status 💡")
        kesehatan_lampu = st.slider("Kesehatan Lampu (%)", min_value=0, max_value=100, value=88)
        status = 1

        if status == 0:
            st.success("Lampu Padam")
        else:
            st.metric("Kesehatan Lampu", value=f"{kesehatan_lampu}%", delta="-15% (Degradasi)")
            if kesehatan_lampu <= 50:
                st.warning("Lampu mengalami degradasi, segera ganti.")
            else:
                st.success("Lampu menyala optimal.")

    with col_PamAir3:
        st.caption("Water Irrigation 🌊")
        performa_mesin = st.slider("Putaran PAM (RPM %)", min_value=0, max_value=100, value=90)
        waterflow = st.slider("Laju Aliran Air (LPM)", min_value=0, max_value=100, value=78)
        status_fisik = st.selectbox(
            "Kondisi Fisik Tandon (Normal, Kotor, Bocor)", 
            ["Normal", "Kotor", "Bocor Parah"]
        )
        
        st.metric("Performa PAM", value=f"{performa_mesin}%")
        st.metric("Aliran Air", value=f"{waterflow} L/min")
        st.metric("Kondisi Tandon", status_fisik)
        
        if (
            status_fisik != "Normal":
            or performa_mesin <= 50 
            or waterflow <= 40 
        ):
            st.warning(
                f"Status: Sistem irigasi terganggu, jadwalkan teknisi! Indikaor Tandon{status_fisik}.)"
            )
        else:
            st.success("Irigasi berjalan normal.")

    with col_WaterPurify4:
        st.caption("Water Quality 💧")
        indikator_organisme = "Negatif"
        kekeruhan = st.slider("Simulasi Kekeruhan (NTU)", min_value=0, max_value=45, value=4)
        kadar_o2 = st.slider("Tes O2 (%)", min_value=0, max_value=100, value=87)
        # PERBAIKAN: value diubah jadi 7.0 (float) agar cocok dengan 0.0 dan 14.0
        indikator_ph = st.slider("Simulasi pH Air", min_value=0.0, max_value=14.0, value=7.0)
        taste = st.selectbox(
            "Tingkat Rasa & Sanitasi Air"
            , ["Fresh", "Tidak Fresh"]
        )
        
        st.metric("Kejernihan", value=f"{kekeruhan} NTU")
        st.metric("Kadar O2", value=f"{kadar_o2}%")
        st.metric("Sanitasi", value=taste)
        st.metric("pH Air", value=indikator_ph)
        st.metric("Bio Indikator", value=indikator_organisme)

        if (
            kekeruhan <= 5
            and kadar_o2 >= 70
            and 6.5 <= indikator_ph <= 8.5
            and indikator_organisme == "Negatif"
            and taste == "Fresh"
        ):
            st.success("Air Grade A Layak Konsumsi.")
        else:
            st.warning("Kualitas air menurun, alihkan filtrasi.")

    with col_Filter5:
        st.caption("Membrane Health 🛠️")
        kapasitas_filter = st.slider("Umur Filter (%)", min_value=0, max_value=100, value=97)
        tekanan_membran = st.slider("Tekanan Membran (Bar)", min_value=0.0, max_value=5.0, value=2.4)

        st.metric("Umur Filter", value=f"{kapasitas_filter}%", delta="-28% (Pemakaian)")
        st.metric("Tekanan Membran", value=f"{tekanan_membran} Bar")

        if kapasitas_filter <= 30 or tekanan_membran > 3.5:
            st.warning("Peringatan: Membran RO kotor/tersumbat, jadwalkan backwash atau ganti cartridge!")
        else:
            st.success("Kondisi membran & filter optimal.")

# --- BAGIAN ANALISIS VISUAL ---
st.markdown("---")
st.subheader("📊 Analisis Visual & Statistik Sistem PropTech")

col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.write("**Chart Batang: Parameter Kualitas Air & Ventilasi**")
    df_batang = pd.DataFrame({
        "Parameter": ["Kekeruhan", "Kadar O2", "pH Air", "Target Max", "Suhu Ruangan"],
        "Nilai": [kekeruhan, kadar_o2, indikator_ph, 8.5, suhu_ruangan],
    }).set_index("Parameter")
    st.bar_chart(df_batang, horizontal=True, height=320)

with col_chart2:
    st.write("**Chart Pie: Status Kesehatan Sub-Sistem**")
    df_pie = pd.DataFrame({
        "Komponen": ["HVAC", "Lighting", "PAM Air", "Water Purify", "Membran Filter"],
        # PERBAIKAN: Gunakan perf_index untuk HVAC agar skor kesehatannya akurat (0-100)
        "Skor Kesehatan": [perf_index, kesehatan_lampu, performa_mesin, kadar_o2, kapasitas_filter],
    })

    pie_chart = (
        alt.Chart(df_pie)
        .mark_arc(innerRadius=50)
        .encode(
            theta=alt.Theta(field="Skor Kesehatan", type="quantitative"),
            color=alt.Color(field="Komponen", type="nominal"),
            tooltip=["Komponen", "Skor Kesehatan"],
        )
    )
    st.altair_chart(pie_chart, use_container_width=True)
