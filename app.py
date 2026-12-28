import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import io
import base64
import requests
from datetime import date

st.set_page_config(page_title="æ | ÆTERNA Clinic OS", page_icon="🧬", layout="wide")

st.markdown('<style>.block-container{padding-top:1.5rem;padding-bottom:2rem;}.main-title{font-size:1.85rem;font-weight:700;color:#0EA5E9;margin-bottom:0;}.sub-title{font-size:0.95rem;color:#94A3B8;margin-bottom:1.2rem;}.med-card{background:rgba(30,41,59,0.55);border:1px solid rgba(148,163,184,0.2);border-radius:12px;padding:16px;margin-bottom:12px;}.warn-box{background:#FEF3C7;border-left:4px solid #F59E0B;padding:10px 14px;border-radius:6px;font-size:0.85rem;color:#78350F;margin-top:10px;}</style>', unsafe_allow_html=True)

@st.cache_data
def load_demo_data():
    data = [
        {"ID_карты": "ER-2027-001", "Дата": "2027-01-05", "Возраст": 29, "АМГ": 2.4, "ФСГ": 6.1, "Эндометрий_мм": 9.8, "HBA_тест_%": 82, "Диагноз": "Трубный фактор", "Протокол": "Антагонисты ГнРГ", "Гинеколог": "Д-р Каримова Н.А.", "Эмбриолог": "Музыченко И.А.", "Ооциты_MII": 11, "Оплодотворение_2PN": 9, "Бластоцисты": 5, "Гарднер_топ": "4AA", "ПГТ_А": "Не проводился", "Перенос": "1 свежий (5 сут)", "Исход_ХГЧ": "Положительный (+)"},
        {"ID_карты": "ER-2027-002", "Дата": "2027-01-06", "Возраст": 36, "АМГ": 0.9, "ФСГ": 10.4, "Эндометрий_мм": 9.2, "HBA_тест_%": 76, "Диагноз": "Эндометриоз", "Протокол": "Длинный протокол", "Гинеколог": "Д-р Азимова Л.Р.", "Эмбриолог": "Музыченко И.А.", "Ооциты_MII": 5, "Оплодотворение_2PN": 4, "Бластоцисты": 2, "Гарднер_топ": "5AA", "ПГТ_А": "Эуплоидный", "Перенос": "1 крио (ПГТ-А)", "Исход_ХГЧ": "Положительный (+)"},
        {"ID_карты": "ER-2027-003", "Дата": "2027-01-08", "Возраст": 34, "АМГ": 1.7, "ФСГ": 7.5, "Эндометрий_мм": 8.1, "HBA_тест_%": 64, "Диагноз": "Эндометриоз", "Протокол": "Антагонисты ГнРГ", "Гинеколог": "Д-р Каримова Н.А.", "Эмбриолог": "Д-р Садыков Т.М.", "Ооциты_MII": 8, "Оплодотворение_2PN": 6, "Бластоцисты": 3, "Гарднер_топ": "4BB", "ПГТ_А": "Не проводился", "Перенос": "1 свежий (5 сут)", "Исход_ХГЧ": "Отрицательный (-)"},
        {"ID_карты": "ER-2027-004", "Дата": "2027-01-09", "Возраст": 27, "АМГ": 4.1, "ФСГ": 5.2, "Эндометрий_мм": 10.5, "HBA_тест_%": 88, "Диагноз": "СПКЯ", "Протокол": "Антагонисты ГнРГ", "Гинеколог": "Д-р Рахимова Д.Ш.", "Эмбриолог": "Музыченко И.А.", "Ооциты_MII": 16, "Оплодотворение_2PN": 13, "Бластоцисты": 7, "Гарднер_топ": "4AA", "ПГТ_А": "Эуплоидный", "Перенос": "1 крио (сегментация)", "Исход_ХГЧ": "Положительный (+)"},
        {"ID_карты": "ER-2027-005", "Дата": "2027-01-11", "Возраст": 39, "АМГ": 0.6, "ФСГ": 12.1, "Эндометрий_мм": 7.6, "HBA_тест_%": 58, "Диагноз": "Сниженный овариальный резерв", "Протокол": "Мягкая стимуляция", "Гинеколог": "Д-р Азимова Л.Р.", "Эмбриолог": "Д-р Садыков Т.М.", "Ооциты_MII": 3, "Оплодотворение_2PN": 2, "Бластоцисты": 1, "Гарднер_топ": "3BC", "ПГТ_А": "Не проводился", "Перенос": "1 свежий (5 сут)", "Исход_ХГЧ": "Отрицательный (-)"},
        {"ID_карты": "ER-2027-006", "Дата": "2027-01-12", "Возраст": 31, "АМГ": 2.9, "ФСГ": 6.0, "Эндометрий_мм": 10.1, "HBA_тест_%": 52, "Диагноз": "Мужской фактор (ИКСИ)", "Протокол": "Антагонисты ГнРГ", "Гинеколог": "Д-р Каримова Н.А.", "Эмбриолог": "Музыченко И.А.", "Ооциты_MII": 12, "Оплодотворение_2PN": 10, "Бластоцисты": 6, "Гарднер_топ": "4AB", "ПГТ_А": "Не проводился", "Перенос": "1 свежий (5 сут)", "Исход_ХГЧ": "Положительный (+)"},
        {"ID_карты": "ER-2027-007", "Дата": "2027-01-14", "Возраст": 33, "АМГ": 1.9, "ФСГ": 7.1, "Эндометрий_мм": 9.4, "HBA_тест_%": 79, "Диагноз": "Трубный фактор", "Протокол": "Антагонисты ГнРГ", "Гинеколог": "Д-р Рахимова Д.Ш.", "Эмбриолог": "Д-р Садыков Т.М.", "Ооциты_MII": 9, "Оплодотворение_2PN": 7, "Бластоцисты": 4, "Гарднер_топ": "4AA", "ПГТ_А": "Не проводился", "Перенос": "1 свежий (5 сут)", "Исход_ХГЧ": "Положительный (+)"},
        {"ID_карты": "ER-2027-008", "Дата": "2027-01-15", "Возраст": 37, "АМГ": 1.1, "ФСГ": 9.3, "Эндометрий_мм": 8.9, "HBA_тест_%": 71, "Диагноз": "Эндометриоз", "Протокол": "Длинный протокол", "Гинеколог": "Д-р Азимова Л.Р.", "Эмбриолог": "Музыченко И.А.", "Ооциты_MII": 6, "Оплодотворение_2PN": 5, "Бластоцисты": 2, "Гарднер_топ": "4AB", "ПГТ_А": "Эуплоидный", "Перенос": "1 крио (ПГТ-А)", "Исход_ХГЧ": "Положительный (+)"},
    ]
    return pd.DataFrame(data)

if "df" not in st.session_state:
    st.session_state.df = load_demo_data()
if "vision_archive" not in st.session_state:
    st.session_state.vision_archive = {}

with st.sidebar:
    st.markdown("### 🧬 æ | ÆTERNA Clinic OS")
    st.caption("Клиническая аналитика ВРТ • Единый контур гинеколога и эмбриолога")
    st.divider()
    selected_diag = st.multiselect("Фильтр по диагнозу:", options=st.session_state.df["Диагноз"].unique().tolist(), default=st.session_state.df["Диагноз"].unique().tolist())
    selected_doc = st.multiselect("Фильтр по гинекологу:", options=st.session_state.df["Гинеколог"].unique().tolist(), default=st.session_state.df["Гинеколог"].unique().tolist())
    st.divider()
    buf_tpl = io.BytesIO()
    load_demo_data().to_excel(buf_tpl, index=False, engine="openpyxl")
    st.download_button("📥 Скачать шаблон Excel (.xlsx)", data=buf_tpl.getvalue(), file_name="aeterna_shablon_eko.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    uploaded_file = st.file_uploader("Загрузить базу клиники (.xlsx / .csv)", type=["xlsx", "csv"])
    if uploaded_file is not None:
        try:
            new_df = pd.read_csv(uploaded_file) if uploaded_file.name.endswith(".csv") else pd.read_excel(uploaded_file)
            st.session_state.df = new_df
            st.success(f"Загружено {len(new_df)} циклов!")
        except Exception as e:
            st.error(f"Ошибка файла: {e}")
    if st.button("🔄 Сбросить демо-базу"):
        st.session_state.df = load_demo_data()
        st.rerun()
    st.divider()
    st.caption("🔒 ЗРУ-547: Обезличенные ID карт без хранения ФИО и контактов.")

df_full = st.session_state.df.copy()
df = df_full[df_full["Диагноз"].isin(selected_diag) & df_full["Гинеколог"].isin(selected_doc)].copy()
df["Успех"] = df["Исход_ХГЧ"].apply(lambda x: 1 if "+" in str(x) or "Полож" in str(x) else 0)
df["Выход_бластоцист_%"] = (df["Бластоцисты"] / df["Оплодотворение_2PN"].replace(0, 1) * 100).round(1)

st.markdown('<div class="main-title">æ | ÆTERNA Clinic OS — Умный статист ЭКО</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Воронка эмбриологии • KPI врачей • Протокол по Гарднеру и HBA • ИИ-сегментация ICM</div>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Аналитика и воронка ВРТ",
    "📝 Новая карта цикла",
    "📄 Эмбриологический протокол",
    "🔬 ÆTERNA Vision (Сегментация ICM)"
])
with tab1:
    total_cycles = len(df)
    pos_hcg = int(df["Успех"].sum())
    preg_rate = round((pos_hcg / total_cycles * 100), 1) if total_cycles > 0 else 0
    avg_blast_rate = round(df["Выход_бластоцист_%"].mean(), 1) if total_cycles > 0 else 0
    avg_endo = round(df["Эндометрий_мм"].mean(), 1) if total_cycles > 0 else 0

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Циклов в выборке", f"{total_cycles}")
    c2.metric("Эффективность ХГЧ+", f"{preg_rate}%", f"{pos_hcg} из {total_cycles}")
    c3.metric("Бластуляция (2PN→Бл)", f"{avg_blast_rate}%")
    c4.metric("Средний эндометрий", f"{avg_endo} мм")

    st.divider()
    col_f, col_g = st.columns([1, 1])

    with col_f:
        st.subheader("🔻 Воронка эмбриологического этапа")
        funnel_stages = ["Ооциты MII", "Оплодотворение 2PN", "Бластоцисты 5–6 сут", "Клинич. исход ХГЧ+"]
        funnel_vals = [int(df["Ооциты_MII"].sum()), int(df["Оплодотворение_2PN"].sum()), int(df["Бластоцисты"].sum()), pos_hcg]
        fig_funnel = go.Figure(go.Funnel(y=funnel_stages, x=funnel_vals, textinfo="value+percent initial", marker={"color": ["#0284C7", "#0EA5E9", "#38BDF8", "#10B981"]}))
        fig_funnel.update_layout(height=310, margin=dict(t=10, b=10, l=10, r=10))
        st.plotly_chart(fig_funnel, use_container_width=True)

    with col_g:
        st.subheader("👩‍⚕️ Эффективность по гинекологам (ХГЧ+)")
        gyn_kpi = df.groupby("Гинеколог").agg(Циклов=("ID_карты", "count"), Беременностей=("Успех", "sum"), Ср_АМГ=("АМГ", "mean")).reset_index()
        gyn_kpi["Успех_%"] = (gyn_kpi["Беременностей"] / gyn_kpi["Циклов"] * 100).round(1)
        gyn_kpi["Ср_АМГ"] = gyn_kpi["Ср_АМГ"].round(2)
        fig_gyn = px.bar(gyn_kpi, x="Гинеколог", y="Успех_%", text="Успех_%", color="Успех_%", color_continuous_scale="Teal")
        fig_gyn.update_traces(texttemplate="%{text}%", textposition="outside")
        fig_gyn.update_layout(height=310, showlegend=False, yaxis_range=[0, 118], margin=dict(t=10, b=10))
        st.plotly_chart(fig_gyn, use_container_width=True)

    with st.expander("📋 Таблицы KPI врачей, эмбриологов и выгрузка отчёта в Excel (.xlsx)"):
        emb_kpi = df.groupby("Эмбриолог").agg(Циклов=("ID_карты", "count"), Бластуляция_ср=("Выход_бластоцист_%", "mean"), Беременностей=("Успех", "sum")).reset_index()
        emb_kpi["Бластуляция_ср"] = emb_kpi["Бластуляция_ср"].round(1)
        st.markdown("**KPI Эмбриологов:**")
        st.dataframe(emb_kpi, use_container_width=True, hide_index=True)
        st.markdown("**Детальная таблица циклов:**")
        st.dataframe(df.drop(columns=["Успех"]), use_container_width=True, hide_index=True)
        buf_rep = io.BytesIO()
        df.drop(columns=["Успех"]).to_excel(buf_rep, index=False, engine="openpyxl")
        st.download_button("⬇️ Скачать отчёт в Excel (.xlsx)", data=buf_rep.getvalue(), file_name="aeterna_ivf_report.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
with tab2:
    st.subheader("➕ Новая карта цикла (Гинеколог + Эмбриолог)")
    with st.form("new_cycle_form"):
        col_g, col_e = st.columns(2)
        with col_g:
            st.markdown("#### 👩‍⚕️ Клинический блок (Гинеколог)")
            card_id = st.text_input("ID карты (без ФИО)", value=f"ER-2027-0{len(df_full)+1}")
            cycle_date = st.date_input("Дата пункции", value=date.today())
            age = st.number_input("Возраст (лет)", min_value=18, max_value=52, value=32)
            amg = st.number_input("АМГ (нг/мл)", min_value=0.01, max_value=20.0, value=2.1, step=0.1)
            fsg = st.number_input("ФСГ (мМЕ/мл)", min_value=1.0, max_value=40.0, value=6.8, step=0.1)
            endo = st.number_input("Эндометрий в день триггера/переноса (мм)", min_value=3.0, max_value=20.0, value=9.5, step=0.1)
            diagnosis = st.selectbox("Ведущий диагноз", ["Эндометриоз", "Трубный фактор", "Мужской фактор (ИКСИ)", "СПКЯ", "Сниженный овариальный резерв", "Неясный генез"])
            protocol = st.selectbox("Схема стимуляции", ["Антагонисты ГнРГ", "Длинный протокол", "Мягкая стимуляция", "Естественный цикл"])
            gynecologist = st.selectbox("Гинеколог", ["Д-р Каримова Н.А.", "Д-р Азимова Л.Р.", "Д-р Рахимова Д.Ш."])
        with col_e:
            st.markdown("#### 🔬 Эмбриологический блок (Лаборатория)")
            embryologist = st.selectbox("Эмбриолог", ["Музыченко И.А.", "Д-р Садыков Т.М."])
            hba = st.number_input("HBA-тест / зрелость сперматозоидов (%)", min_value=0, max_value=100, value=78)
            oocytes_mii = st.number_input("Зрелых ооцитов (MII)", min_value=0, max_value=40, value=9)
            fert_2pn = st.number_input("Оплодотворение (2PN)", min_value=0, max_value=40, value=7)
            blastocysts = st.number_input("Получено бластоцист (5–6 сут)", min_value=0, max_value=30, value=4)
            gardner = st.selectbox("Лучшая бластоциста (по Гарднеру)", ["5AA", "4AA", "4AB", "4BA", "4BB", "3BB", "3BC", "Нет бластоцист"])
            pgt = st.selectbox("Статус ПГТ-А", ["Не проводился", "Эуплоидный", "Анеуплоидный", "Мозаицизм"])
            transfer_type = st.selectbox("Тактика переноса", ["1 свежий (5 сут)", "1 крио (5 сут)", "1 крио (ПГТ-А)", "1 крио (сегментация)", "Отмена (нет бл.)"])
            outcome = st.selectbox("Исход (ХГЧ)", ["Положительный (+)", "Отрицательный (-)", "Ожидается"])
        if st.form_submit_button("💾 Сохранить цикл и обновить воронку"):
            new_row = pd.DataFrame([{"ID_карты": card_id, "Дата": str(cycle_date), "Возраст": age, "АМГ": amg, "ФСГ": fsg, "Эндометрий_мм": endo, "HBA_тест_%": hba, "Диагноз": diagnosis, "Протокол": protocol, "Гинеколог": gynecologist, "Эмбриолог": embryologist, "Ооциты_MII": oocytes_mii, "Оплодотворение_2PN": fert_2pn, "Бластоцисты": blastocysts, "Гарднер_топ": gardner, "ПГТ_А": pgt, "Перенос": transfer_type, "Исход_ХГЧ": outcome}])
            st.session_state.df = pd.concat([st.session_state.df, new_row], ignore_index=True)
            st.success(f"Цикл {card_id} добавлен!")
            st.rerun()

with tab3:
    st.subheader("📄 Эмбриологический протокол и выписной эпикриз")
    selected_id = st.selectbox("Выберите ID карты пациента", df_full["ID_карты"].tolist())
    row = df_full[df_full["ID_карты"] == selected_id].iloc[0]
    fert_rate = round((row["Оплодотворение_2PN"] / row["Ооциты_MII"] * 100), 1) if row["Ооциты_MII"] > 0 else 0
    blast_rate = round((row["Бластоцисты"] / row["Оплодотворение_2PN"] * 100), 1) if row["Оплодотворение_2PN"] > 0 else 0
    if st.button("⚡ Сформировать протокол ВРТ в 1 клик"):
        lines = [
            "ЭМБРИОЛОГИЧЕСКИЙ ПРОТОКОЛ И ВЫПИСКА ПРОГРАММЫ ВРТ (ЭКО/ИКСИ)",
            f"ID карты: {row['ID_карты']} | Дата: {row['Дата']}",
            f"Лечащий гинеколог: {row['Гинеколог']} | Эмбриолог: {row['Эмбриолог']}",
            "",
            f"1. КЛИНИЧЕСКИЙ БЛОК: Пациентка {row['Возраст']} лет. Диагноз: {row['Диагноз']}. АМГ {row['АМГ']} нг/мл, ФСГ {row['ФСГ']} мМЕ/мл, М-эхо (эндометрий) {row['Эндометрий_мм']} мм. Протокол: {row['Протокол']}.",
            f"2. ЭМБРИОЛОГИЯ И АНДРОЛОГИЯ: HBA-тест {row['HBA_тест_%']}%. Ооцитов MII: {row['Ооциты_MII']} шт. Оплодотворение 2PN: {row['Оплодотворение_2PN']} зигот ({fert_rate}%). Бластоцист 5–6 сут: {row['Бластоцисты']} шт. ({blast_rate}%). Ведущий эмбрион (Гарднер): {row['Гарднер_топ']}. ПГТ-А: {row['ПГТ_А']}.",
            f"3. ПЕРЕНОС И ИСХОД: Тактика — {row['Перенос']}. Биохимический результат (ХГЧ): {row['Исход_ХГЧ']}."
        ]
        st.text_area("Готовый текст протокола:", value="\n".join(lines), height=260)
        st.markdown('<div class="warn-box">⚠️ <b>Human-in-the-Loop:</b> Сформировано ÆTERNA Docs как черновой шаблон. Подлежит обязательной проверке и подписи врачом.</div>', unsafe_allow_html=True)

with tab4:
    st.subheader("🔬 ÆTERNA Vision — Сегментация ICM и визуальный паспорт эмбриона")
    col_v1, col_v2 = st.columns([1, 1])
    with col_v1:
        vis_card = st.selectbox("Привязать снимок к ID карты пациента", df_full["ID_карты"].tolist(), key="vis_select")
        embryo_img = st.file_uploader("Загрузить фото бластоцисты с микроскопа (JPG / PNG)", type=["jpg", "jpeg", "png"])
        icm_note = st.text_input("Оценка эмбриолога", value="Бластоциста 5 сут — сегментация ICM")
        if embryo_img is not None and st.button("🚀 Запустить ИИ-сегментацию ICM и сохранить"):
            img_bytes = embryo_img.getvalue()
            res_img = img_bytes
            status_msg = "Снимок сохранён в карту."
            api_key = st.secrets.get("ROBOFLOW_API_KEY", "")
            model_id = st.secrets.get("ROBOFLOW_MODEL_ID", "").lstrip("/")
            if api_key and model_id:
                b64 = base64.b64encode(img_bytes).decode("utf-8")
                for sub in ["serverless", "outline", "detect"]:
                    try:
                        url = f"https://{sub}about:sanitized{model_id}?api_key={api_key}&format=image&labels=true"
                        r = requests.post(url, data=b64, headers={"Content-Type": "application/x-www-form-urlencoded"}, timeout=12)
                        if r.status_code == 200:
                            res_img = r.content
                            status_msg = "ИИ-сегментация ICM выполнена и привязана к карте!"
                            break
                    except Exception:
                        continue
            st.session_state.vision_archive[vis_card] = {"image": res_img, "note": icm_note}
            st.success(status_msg)
    with col_v2:
        if vis_card in st.session_state.vision_archive:
            st.markdown(f"**Визуальный паспорт карты `{vis_card}`:**")
            st.image(st.session_state.vision_archive[vis_card]["image"], caption=st.session_state.vision_archive[vis_card]["note"], use_container_width=True)
        else:
            st.info(f"Для карты `{vis_card}` снимок не загружен. Загрузите фото слева и нажмите кнопку сегментации.")
