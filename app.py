import streamlit as st
import pandas as pd
import plotly.express as px
import io
import base64
import requests
from datetime import date

st.set_page_config(page_title="æ | ÆTERNA Clinic OS", page_icon="🧬", layout="wide")

st.markdown('<style>.main-header{font-size:2rem;font-weight:700;color:#38BDF8;}.sub-header{font-size:0.95rem;color:#94A3B8;margin-bottom:1.2rem;}.disclaimer-box{background-color:#FEF3C7;border-left:4px solid #F59E0B;padding:10px 14px;border-radius:6px;font-size:0.85rem;color:#78350F;margin-top:10px;}</style>', unsafe_allow_html=True)

@st.cache_data
def load_demo_data():
    data = [
        {"ID_карты": "ER-2027-001", "Дата": "2027-01-05", "Возраст": 29, "АМГ": 2.4, "ФСГ": 6.1, "Диагноз": "Трубный фактор", "Протокол": "Антагонисты ГнРГ", "Гинеколог": "Д-р Каримова Н.А.", "Эмбриолог": "Музыченко И.А.", "Ооциты_MII": 11, "Оплодотворение_2PN": 9, "Бластоцисты": 5, "Перенос": "1 свежий (5 сут)", "Исход_ХГЧ": "Положительный (+)"},
        {"ID_карты": "ER-2027-002", "Дата": "2027-01-06", "Возраст": 36, "АМГ": 0.9, "ФСГ": 10.4, "Диагноз": "Эндометриоз", "Протокол": "Длинный протокол", "Гинеколог": "Д-р Азимова Л.Р.", "Эмбриолог": "Музыченко И.А.", "Ооциты_MII": 5, "Оплодотворение_2PN": 4, "Бластоцисты": 2, "Перенос": "1 крио (ПГТ-А)", "Исход_ХГЧ": "Положительный (+)"},
        {"ID_карты": "ER-2027-003", "Дата": "2027-01-08", "Возраст": 34, "АМГ": 1.7, "ФСГ": 7.5, "Диагноз": "Эндометриоз", "Протокол": "Антагонисты ГнРГ", "Гинеколог": "Д-р Каримова Н.А.", "Эмбриолог": "Д-р Садыков Т.М.", "Ооциты_MII": 8, "Оплодотворение_2PN": 6, "Бластоцисты": 3, "Перенос": "1 свежий (5 сут)", "Исход_ХГЧ": "Отрицательный (-)"},
        {"ID_карты": "ER-2027-004", "Дата": "2027-01-09", "Возраст": 27, "АМГ": 4.1, "ФСГ": 5.2, "Диагноз": "СПКЯ", "Протокол": "Антагонисты ГнРГ", "Гинеколог": "Д-р Рахимова Д.Ш.", "Эмбриолог": "Музыченко И.А.", "Ооциты_MII": 16, "Оплодотворение_2PN": 13, "Бластоцисты": 7, "Перенос": "1 крио (сегментация)", "Исход_ХГЧ": "Положительный (+)"},
        {"ID_карты": "ER-2027-005", "Дата": "2027-01-11", "Возраст": 39, "АМГ": 0.6, "ФСГ": 12.1, "Диагноз": "Сниженный овариальный резерв", "Протокол": "Мягкая стимуляция", "Гинеколог": "Д-р Азимова Л.Р.", "Эмбриолог": "Д-р Садыков Т.М.", "Ооциты_MII": 3, "Оплодотворение_2PN": 2, "Бластоцисты": 1, "Перенос": "1 свежий (5 сут)", "Исход_ХГЧ": "Отрицательный (-)"},
        {"ID_карты": "ER-2027-006", "Дата": "2027-01-12", "Возраст": 31, "АМГ": 2.9, "ФСГ": 6.0, "Диагноз": "Мужской фактор (ИКСИ)", "Протокол": "Антагонисты ГнРГ", "Гинеколог": "Д-р Каримова Н.А.", "Эмбриолог": "Музыченко И.А.", "Ооциты_MII": 12, "Оплодотворение_2PN": 10, "Бластоцисты": 6, "Перенос": "1 свежий (5 сут)", "Исход_ХГЧ": "Положительный (+)"},
        {"ID_карты": "ER-2027-007", "Дата": "2027-01-14", "Возраст": 33, "АМГ": 1.9, "ФСГ": 7.1, "Диагноз": "Трубный фактор", "Протокол": "Антагонисты ГнРГ", "Гинеколог": "Д-р Рахимова Д.Ш.", "Эмбриолог": "Д-р Садыков Т.М.", "Ооциты_MII": 9, "Оплодотворение_2PN": 7, "Бластоцисты": 4, "Перенос": "1 свежий (5 сут)", "Исход_ХГЧ": "Положительный (+)"},
        {"ID_карты": "ER-2027-008", "Дата": "2027-01-15", "Возраст": 37, "АМГ": 1.1, "ФСГ": 9.3, "Диагноз": "Эндометриоз", "Протокол": "Длинный протокол", "Гинеколог": "Д-р Азимова Л.Р.", "Эмбриолог": "Музыченко И.А.", "Ооциты_MII": 6, "Оплодотворение_2PN": 5, "Бластоцисты": 2, "Перенос": "1 крио (ПГТ-А)", "Исход_ХГЧ": "Положительный (+)"},
        {"ID_карты": "ER-2027-009", "Дата": "2027-01-17", "Возраст": 28, "АМГ": 3.5, "ФСГ": 5.8, "Диагноз": "Мужской фактор (ИКСИ)", "Протокол": "Антагонисты ГнРГ", "Гинеколог": "Д-р Каримова Н.А.", "Эмбриолог": "Музыченко И.А.", "Ооциты_MII": 14, "Оплодотворение_2PN": 11, "Бластоцисты": 6, "Перенос": "1 свежий (5 сут)", "Исход_ХГЧ": "Положительный (+)"},
        {"ID_карты": "ER-2027-010", "Дата": "2027-01-18", "Возраст": 41, "АМГ": 0.4, "ФСГ": 14.2, "Диагноз": "Сниженный овариальный резерв", "Протокол": "Естественный цикл", "Гинеколог": "Д-р Рахимова Д.Ш.", "Эмбриолог": "Д-р Садыков Т.М.", "Ооциты_MII": 2, "Оплодотворение_2PN": 1, "Бластоцисты": 0, "Перенос": "Отмена (нет бл.)", "Исход_ХГЧ": "Отрицательный (-)"},
    ]
    return pd.DataFrame(data)

if "df" not in st.session_state:
    st.session_state.df = load_demo_data()
if "vision_archive" not in st.session_state:
    st.session_state.vision_archive = {}

with st.sidebar:
    st.markdown("### 🧬 æ | ÆTERNA Clinic OS")
    st.caption("Единая платформа статистики и контроля качества клиники ВРТ / ЭКО")
    st.divider()
    st.markdown("**🔍 Фильтры аналитики**")
    selected_diag = st.multiselect("Диагноз", options=st.session_state.df["Диагноз"].unique().tolist(), default=st.session_state.df["Диагноз"].unique().tolist())
    st.divider()
    st.markdown("**📂 Импорт / Шаблон Excel**")
    template_csv = load_demo_data().to_csv(index=False).encode("utf-8-sig")
    st.download_button("📥 Скачать шаблон таблицы клиники", data=template_csv, file_name="shablon_eko_klinika.csv", mime="text/csv")
    uploaded_file = st.file_uploader("Загрузить базу циклов (.xlsx / .csv)", type=["xlsx", "csv"])
    if uploaded_file is not None:
        try:
            new_df = pd.read_csv(uploaded_file) if uploaded_file.name.endswith(".csv") else pd.read_excel(uploaded_file)
            st.session_state.df = new_df
            st.success(f"Загружено {len(new_df)} циклов!")
        except Exception as e:
            st.error(f"Ошибка файла: {e}")
    if st.button("🔄 Сбросить на демо-базу"):
        st.session_state.df = load_demo_data()
        st.rerun()
    st.divider()
    st.caption("🔒 ЗРУ-547: Работа строго по обезличенным ID карт без ФИО и телефонов.")

df_full = st.session_state.df.copy()
df = df_full[df_full["Диагноз"].isin(selected_diag)].copy() if selected_diag else df_full.copy()
df["Успех"] = df["Исход_ХГЧ"].apply(lambda x: 1 if "+" in str(x) or "Полож" in str(x) else 0)
df["Выход_бластоцист_%"] = (df["Бластоцисты"] / df["Оплодотворение_2PN"].replace(0, 1) * 100).round(1)

st.markdown('<div class="main-header">æ | ÆTERNA Clinic OS — Умный статист ЭКО</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Единый контур: Гинеколог + Эмбриолог • Фильтры KPI • Автовыписки • Фотоархив эмбрионов ICM</div>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Аналитика и KPI врачей",
    "📝 Новая карта цикла",
    "📄 Генератор выписок",
    "🔬 ÆTERNA Vision (Фотоархив ICM)"
])
with tab1:
    total_cycles = len(df)
    pos_hcg = int(df["Успех"].sum())
    preg_rate = round((pos_hcg / total_cycles * 100), 1) if total_cycles > 0 else 0
    avg_blast_rate = round(df["Выход_бластоцист_%"].mean(), 1) if total_cycles > 0 else 0
    avg_amg = round(df["АМГ"].mean(), 2) if total_cycles > 0 else 0

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Циклов по фильтру", f"{total_cycles}")
    c2.metric("Успех ХГЧ+", f"{preg_rate}%", f"{pos_hcg} из {total_cycles}")
    c3.metric("Бластуляция (2PN→Бл)", f"{avg_blast_rate}%")
    c4.metric("Средний АМГ", f"{avg_amg} нг/мл")

    st.divider()
    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("👩‍⚕️ KPI Гинекологов (ХГЧ+)")
        gyn_kpi = df.groupby("Гинеколог").agg(Циклов=("ID_карты", "count"), Беременностей=("Успех", "sum"), Средний_АМГ=("АМГ", "mean")).reset_index()
        gyn_kpi["Эффективность_%"] = (gyn_kpi["Беременностей"] / gyn_kpi["Циклов"] * 100).round(1)
        gyn_kpi["Средний_АМГ"] = gyn_kpi["Средний_АМГ"].round(2)
        fig_gyn = px.bar(gyn_kpi, x="Гинеколог", y="Эффективность_%", text="Эффективность_%", color="Эффективность_%", color_continuous_scale="Teal")
        fig_gyn.update_traces(texttemplate="%{text}%", textposition="outside")
        fig_gyn.update_layout(height=300, showlegend=False, yaxis_range=[0, 115])
        st.plotly_chart(fig_gyn, use_container_width=True)
        with st.expander("Таблица KPI гинекологов"):
            st.dataframe(gyn_kpi, use_container_width=True, hide_index=True)

    with col_right:
        st.subheader("🔬 KPI Эмбриологов (Бластуляция)")
        emb_kpi = df.groupby("Эмбриолог").agg(Циклов=("ID_карты", "count"), Выход_бластоцист_ср=("Выход_бластоцист_%", "mean"), Беременностей=("Успех", "sum")).reset_index()
        emb_kpi["Выход_бластоцист_ср"] = emb_kpi["Выход_бластоцист_ср"].round(1)
        emb_kpi["Эффективность_ХГЧ_%"] = (emb_kpi["Беременностей"] / emb_kpi["Циклов"] * 100).round(1)
        fig_emb = px.bar(emb_kpi, x="Эмбриолог", y="Выход_бластоцист_ср", text="Выход_бластоцист_ср", color="Выход_бластоцист_ср", color_continuous_scale="Blues")
        fig_emb.update_traces(texttemplate="%{text}%", textposition="outside")
        fig_emb.update_layout(height=300, showlegend=False, yaxis_range=[0, 100])
        st.plotly_chart(fig_emb, use_container_width=True)
        with st.expander("Таблица KPI эмбриологов"):
            st.dataframe(emb_kpi, use_container_width=True, hide_index=True)

    with st.expander("📈 Сводка по диагнозам и полная база циклов клиники"):
        diag_kpi = df.groupby("Диагноз").agg(Циклов=("ID_карты", "count"), Успешных=("Успех", "sum"), Ср_ооцитов=("Ооциты_MII", "mean"), Ср_бластоцист=("Бластоцисты", "mean")).reset_index()
        diag_kpi["Процент_успеха_%"] = (diag_kpi["Успешных"] / diag_kpi["Циклов"] * 100).round(1)
        st.dataframe(diag_kpi, use_container_width=True, hide_index=True)
        st.dataframe(df.drop(columns=["Успех"]), use_container_width=True, hide_index=True)
        csv_export = df.drop(columns=["Успех"]).to_csv(index=False).encode("utf-8-sig")
        st.download_button("⬇️ Скачать отчёт в CSV / Excel", data=csv_export, file_name="aeterna_ivf_report.csv", mime="text/csv")

with tab2:
    st.subheader("➕ Добавить новый цикл (Гинеколог + Эмбриолог)")
    with st.form("new_cycle_form"):
        col_g, col_e = st.columns(2)
        with col_g:
            st.markdown("#### 👩‍⚕️ Блок гинеколога")
            card_id = st.text_input("ID карты (без ФИО)", value=f"ER-2027-0{len(df_full)+1}")
            cycle_date = st.date_input("Дата пункции", value=date.today())
            age = st.number_input("Возраст", min_value=18, max_value=52, value=32)
            amg = st.number_input("АМГ (нг/мл)", min_value=0.01, max_value=20.0, value=2.1, step=0.1)
            fsg = st.number_input("ФСГ (мМЕ/мл)", min_value=1.0, max_value=40.0, value=6.8, step=0.1)
            diagnosis = st.selectbox("Диагноз", ["Эндометриоз", "Трубный фактор", "Мужской фактор (ИКСИ)", "СПКЯ", "Сниженный овариальный резерв", "Неясный генез"])
            protocol = st.selectbox("Протокол", ["Антагонисты ГнРГ", "Длинный протокол", "Мягкая стимуляция", "Естественный цикл"])
            gynecologist = st.selectbox("Гинеколог", ["Д-р Каримова Н.А.", "Д-р Азимова Л.Р.", "Д-р Рахимова Д.Ш."])
        with col_e:
            st.markdown("#### 🔬 Блок эмбриолога")
            embryologist = st.selectbox("Эмбриолог", ["Музыченко И.А.", "Д-р Садыков Т.М."])
            oocytes_mii = st.number_input("Ооциты MII", min_value=0, max_value=40, value=9)
            fert_2pn = st.number_input("Оплодотворение 2PN", min_value=0, max_value=40, value=7)
            blastocysts = st.number_input("Бластоцисты (5-6 сут)", min_value=0, max_value=30, value=4)
            transfer_type = st.selectbox("Тактика переноса", ["1 свежий (5 сут)", "1 крио (5 сут)", "1 крио (ПГТ-А)", "1 крио (сегментация)", "Отмена (нет бл.)"])
            outcome = st.selectbox("Исход ХГЧ", ["Положительный (+)", "Отрицательный (-)", "Ожидается"])
        if st.form_submit_button("💾 Сохранить цикл в базу"):
            new_row = pd.DataFrame([{"ID_карты": card_id, "Дата": str(cycle_date), "Возраст": age, "АМГ": amg, "ФСГ": fsg, "Диагноз": diagnosis, "Протокол": protocol, "Гинеколог": gynecologist, "Эмбриолог": embryologist, "Ооциты_MII": oocytes_mii, "Оплодотворение_2PN": fert_2pn, "Бластоцисты": blastocysts, "Перенос": transfer_type, "Исход_ХГЧ": outcome}])
            st.session_state.df = pd.concat([st.session_state.df, new_row], ignore_index=True)
            st.success(f"Цикл {card_id} сохранён!")
            st.rerun()

with tab3:
    st.subheader("📄 Генератор выписного эпикриза и протокола")
    selected_id = st.selectbox("Выберите ID карты пациента", df_full["ID_карты"].tolist())
    row = df_full[df_full["ID_карты"] == selected_id].iloc[0]
    fert_rate = round((row["Оплодотворение_2PN"] / row["Ооциты_MII"] * 100), 1) if row["Ооциты_MII"] > 0 else 0
    blast_rate = round((row["Бластоцисты"] / row["Оплодотворение_2PN"] * 100), 1) if row["Оплодотворение_2PN"] > 0 else 0
    if st.button("⚡ Сформировать выписку в 1 клик"):
        lines = [
            "ВЫПИСНОЙ ЭПИКРИЗ И ЭМБРИОЛОГИЧЕСКИЙ ПРОТОКОЛ ВРТ (ЭКО/ИКСИ)",
            f"ID карты: {row['ID_карты']} | Дата: {row['Дата']}",
            f"Гинеколог: {row['Гинеколог']} | Эмбриолог: {row['Эмбриолог']}",
            "",
            f"1. Пациентка {row['Возраст']} лет. Диагноз: {row['Диагноз']}. АМГ {row['АМГ']} нг/мл, ФСГ {row['ФСГ']} мМЕ/мл. Протокол: {row['Протокол']}.",
            f"2. Эмбриология: MII = {row['Ооциты_MII']} шт., 2PN = {row['Оплодотворение_2PN']} шт. ({fert_rate}%), бластоцист = {row['Бластоцисты']} шт. ({blast_rate}%). Перенос: {row['Перенос']}.",
            f"3. Исход (ХГЧ): {row['Исход_ХГЧ']}."
        ]
        st.text_area("Черновик документа:", value="\n".join(lines), height=250)
        st.markdown('<div class="disclaimer-box">⚠️ <b>Human-in-the-Loop:</b> Черновой шаблон подлежит проверке и подписи врачом.</div>', unsafe_allow_html=True)

with tab4:
    st.subheader("🔬 ÆTERNA Vision — Сегментация ICM и фотоархив эмбрионов")
    col_v1, col_v2 = st.columns([1, 1])
    with col_v1:
        vis_card = st.selectbox("Привязать снимок к ID карты пациента", df_full["ID_карты"].tolist(), key="vis_select")
        embryo_img = st.file_uploader("Загрузить фото бластоцисты с микроскопа (JPG / PNG)", type=["jpg", "jpeg", "png"])
        icm_note = st.text_input("Комментарий эмбриолога", value="Бластоциста 5 сут — оценка ICM")
        if embryo_img is not None and st.button("🚀 Запустить ИИ-сегментацию ICM и сохранить"):
            img_bytes = embryo_img.getvalue()
            res_img = img_bytes
            status_msg = "Снимок сохранён в карту."
            api_key = st.secrets.get("ROBOFLOW_API_KEY", "")
            model_id = st.secrets.get("ROBOFLOW_MODEL_ID", "")
            if api_key and model_id:
                try:
                    b64 = base64.b64encode(img_bytes).decode("utf-8")
                    host = "https://detect." + "https://roboflow.com"
                    url = f"{host}{model_id}?api_key={api_key}&format=image&labels=true"
                    r = requests.post(url, data=b64, headers={"Content-Type": "application/x-www-form-urlencoded"}, timeout=15)
                    if r.status_code == 200:
                        res_img = r.content
                        status_msg = "ИИ-сегментация ICM выполнена и привязана к карте!"
                    else:
                        status_msg = f"Ошибка API ({r.status_code}), фото сохранено без разметки."
                except Exception as e:
                    status_msg = f"Сохранено без разметки ({e})"
            st.session_state.vision_archive[vis_card] = {"image": res_img, "note": icm_note}
            st.success(status_msg)
    with col_v2:
        if vis_card in st.session_state.vision_archive:
            st.markdown(f"**Визуальный паспорт карты `{vis_card}`:**")
            st.image(st.session_state.vision_archive[vis_card]["image"], caption=st.session_state.vision_archive[vis_card]["note"], use_container_width=True)
        else:
            st.info(f"Для карты `{vis_card}` снимок не загружен. Загрузите фото слева и нажмите кнопку сегментации.")
