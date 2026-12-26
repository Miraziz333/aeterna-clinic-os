import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

st.set_page_config(
    page_title="æ | ÆTERNA Clinic OS — Умный статист ЭКО",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-header {font-size: 2.1rem; font-weight: 700; color: #38BDF8; margin-bottom: 0.2rem;}
    .sub-header {font-size: 1rem; color: #94A3B8; margin-bottom: 1.5rem;}
    .disclaimer-box {
        background-color: #FEF3C7;
        border-left: 4px solid #F59E0B;
        padding: 10px 14px;
        border-radius: 6px;
        font-size: 0.85rem;
        color: #78350F;
        margin-top: 10px;
    }
</style>
""", unsafe_allow_html=True)

""", unsafe_allow_html=True)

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
        {"ID_карты": "ER-2027-011", "Дата": "2027-01-20", "Возраст": 32, "АМГ": 2.2, "ФСГ": 6.8, "Диагноз": "Эндометриоз", "Протокол": "Антагонисты ГнРГ", "Гинеколог": "Д-р Азимова Л.Р.", "Эмбриолог": "Музыченко И.А.", "Ооциты_MII": 9, "Оплодотворение_2PN": 8, "Бластоцисты": 4, "Перенос": "1 крио (5 сут)", "Исход_ХГЧ": "Положительный (+)"},
        {"ID_карты": "ER-2027-012", "Дата": "2027-01-21", "Возраст": 35, "АМГ": 1.4, "ФСГ": 8.4, "Диагноз": "Трубный фактор", "Протокол": "Антагонисты ГнРГ", "Гинеколог": "Д-р Каримова Н.А.", "Эмбриолог": "Д-р Садыков Т.М.", "Ооциты_MII": 7, "Оплодотворение_2PN": 5, "Бластоцисты": 2, "Перенос": "1 свежий (5 сут)", "Исход_ХГЧ": "Отрицательный (-)"},
    ]
    return pd.DataFrame(data)

if "df" not in st.session_state:
    st.session_state.df = load_demo_data()

with st.sidebar:
    st.markdown("### 🧬 æ | ÆTERNA Clinic OS")
    st.caption("Клиническая аналитика и поддержка решений для центров ВРТ / ЭКО")
    st.divider()
    st.markdown("**📂 Импорт базы клиники (Excel / CSV)**")
    uploaded_file = st.file_uploader("Загрузить выгрузку циклов (.xlsx или .csv)", type=["xlsx", "csv"])
    if uploaded_file is not None:
        try:
            if uploaded_file.name.endswith(".csv"):
                new_df = pd.read_csv(uploaded_file)
            else:
                new_df = pd.read_excel(uploaded_file)
            st.session_state.df = new_df
            st.success(f"Загружено {len(new_df)} циклов из файла!")
        except Exception as e:
            st.error(f"Ошибка чтения файла: {e}")

    if st.button("🔄 Сбросить на демо-базу клиники"):
        st.session_state.df = load_demo_data()
        st.rerun()

    st.divider()
    st.markdown("🔒 **Защита данных (ЗРУ-547):** Система работает строго по обезличенным ID карт без хранения ФИО и телефонов пациентов.")

df = st.session_state.df.copy()
df["Успех"] = df["Исход_ХГЧ"].apply(lambda x: 1 if "+" in str(x) or "Полож" in str(x) else 0)
df["Выход_бластоцист_%"] = (df["Бластоцисты"] / df["Оплодотворение_2PN"].replace(0, 1) * 100).round(1)

st.markdown('<div class="main-header">æ | ÆTERNA Clinic OS — Умный статист ЭКО</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Единый контур: Гинеколог + Эмбриолог • Автоматический аудит KPI • Генератор выписок • ÆTERNA Vision</div>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Умный статист и KPI врачей",
    "📝 Единая карта цикла ЭКО",
    "📄 Автовыписка и протокол",
    "🔬 ÆTERNA Vision (Эмбриология)"
])
with tab1:
    total_cycles = len(df)
    pos_hcg = int(df["Успех"].sum())
    preg_rate = round((pos_hcg / total_cycles * 100), 1) if total_cycles > 0 else 0
    avg_blast_rate = round(df["Выход_бластоцист_%"].mean(), 1) if total_cycles > 0 else 0
    avg_amg = round(df["АМГ"].mean(), 2) if total_cycles > 0 else 0

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Всего циклов ВРТ", f"{total_cycles}")
    c2.metric("Частота наступления бер. (ХГЧ+)", f"{preg_rate}%", f"{pos_hcg} из {total_cycles}")
    c3.metric("Средний выход бластоцист (2PN→Бл)", f"{avg_blast_rate}%")
    c4.metric("Средний АМГ пациенток", f"{avg_amg} нг/мл")

    st.divider()
    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("👩‍⚕️ KPI Гинекологов (Эффективность по ХГЧ+)")
        gyn_kpi = df.groupby("Гинеколог").agg(
            Циклов=("ID_карты", "count"),
            Беременностей=("Успех", "sum"),
            Средний_АМГ=("АМГ", "mean")
        ).reset_index()
        gyn_kpi["Эффективность_%"] = (gyn_kpi["Беременностей"] / gyn_kpi["Циклов"] * 100).round(1)
        gyn_kpi["Средний_АМГ"] = gyn_kpi["Средний_АМГ"].round(2)

        fig_gyn = px.bar(
            gyn_kpi,
            x="Гинеколог",
            y="Эффективность_%",
            text="Эффективность_%",
            color="Эффективность_%",
            color_continuous_scale="Teal",
            labels={"Эффективность_%": "Успех ХГЧ+ (%)"}
        )
        fig_gyn.update_traces(texttemplate="%{text}%", textposition="outside")
        fig_gyn.update_layout(height=320, showlegend=False, yaxis_range=[0, 110])
        st.plotly_chart(fig_gyn, use_container_width=True)
        st.dataframe(gyn_kpi, use_container_width=True, hide_index=True)

    with col_right:
        st.subheader("🔬 KPI Эмбриологов (Бластуляция и ХГЧ+)")
        emb_kpi = df.groupby("Эмбриолог").agg(
            Циклов=("ID_карты", "count"),
            Выход_бластоцист_ср=("Выход_бластоцист_%", "mean"),
            Беременностей=("Успех", "sum")
        ).reset_index()
        emb_kpi["Выход_бластоцист_ср"] = emb_kpi["Выход_бластоцист_ср"].round(1)
        emb_kpi["Эффективность_ХГЧ_%"] = (emb_kpi["Беременностей"] / emb_kpi["Циклов"] * 100).round(1)

        fig_emb = px.bar(
            emb_kpi,
            x="Эмбриолог",
            y="Выход_бластоцист_ср",
            text="Выход_бластоцист_ср",
            color="Выход_бластоцист_ср",
            color_continuous_scale="Blues",
            labels={"Выход_бластоцист_ср": "Выход бластоцист (%)"}
        )
        fig_emb.update_traces(texttemplate="%{text}%", textposition="outside")
        fig_emb.update_layout(height=320, showlegend=False, yaxis_range=[0, 100])
        st.plotly_chart(fig_emb, use_container_width=True)
        st.dataframe(emb_kpi, use_container_width=True, hide_index=True)

    st.subheader("📈 Результативность по факторам бесплодия (Диагнозам)")
    diag_kpi = df.groupby("Диагноз").agg(
        Циклов=("ID_карты", "count"),
        Успешных=("Успех", "sum"),
        Ср_ооцитов_MII=("Ооциты_MII", "mean"),
        Ср_бластоцист=("Бластоцисты", "mean")
    ).reset_index()
    diag_kpi["Процент_успеха_%"] = (diag_kpi["Успешных"] / diag_kpi["Циклов"] * 100).round(1)
    diag_kpi["Ср_ооцитов_MII"] = diag_kpi["Ср_ооцитов_MII"].round(1)
    diag_kpi["Ср_бластоцист"] = diag_kpi["Ср_бластоцист"].round(1)
    st.dataframe(diag_kpi, use_container_width=True, hide_index=True)

    with st.expander("📋 Посмотреть полную таблицу циклов клиники и скачать Excel/CSV"):
        st.dataframe(df.drop(columns=["Успех"]), use_container_width=True, hide_index=True)
        csv_export = df.drop(columns=["Успех"]).to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            "⬇️ Скачать сводку в CSV / Excel",
            data=csv_export,
            file_name="aeterna_ivf_report.csv",
            mime="text/csv"
        )
with tab2:
    st.subheader("➕ Добавить новый цикл в единую базу (Гинеколог + Эмбриолог)")
    with st.form("new_cycle_form"):
        col_g, col_e = st.columns(2)
        with col_g:
            st.markdown("#### 👩‍⚕️ Блок гинеколога-репродуктолога")
            card_id = st.text_input("ID карты пациентки (без ФИО)", value=f"ER-2027-0{len(df)+1}")
            cycle_date = st.date_input("Дата пункции", value=date.today())
            age = st.number_input("Возраст (лет)", min_value=18, max_value=52, value=32)
            amg = st.number_input("АМГ (нг/мл)", min_value=0.01, max_value=20.0, value=2.1, step=0.1)
            fsg = st.number_input("ФСГ (мМЕ/мл)", min_value=1.0, max_value=40.0, value=6.8, step=0.1)
            diagnosis = st.selectbox("Ведущий диагноз", ["Эндометриоз", "Трубный фактор", "Мужской фактор (ИКСИ)", "СПКЯ", "Сниженный овариальный резерв", "Неясный генез"])
            protocol = st.selectbox("Схема стимуляции", ["Антагонисты ГнРГ", "Длинный протокол", "Мягкая стимуляция", "Естественный цикл"])
            gynecologist = st.selectbox("Лечащий гинеколог", ["Д-р Каримова Н.А.", "Д-р Азимова Л.Р.", "Д-р Рахимова Д.Ш."])

        with col_e:
            st.markdown("#### 🔬 Блок эмбриолога")
            embryologist = st.selectbox("Эмбриолог", ["Музыченко И.А.", "Д-р Садыков Т.М."])
            oocytes_mii = st.number_input("Зрелых ооцитов (MII)", min_value=0, max_value=40, value=9)
            fert_2pn = st.number_input("Нормальное оплодотворение (2PN)", min_value=0, max_value=40, value=7)
            blastocysts = st.number_input("Получено бластоцист (5–6 сут)", min_value=0, max_value=30, value=4)
            transfer_type = st.selectbox("Тактика переноса", ["1 свежий (5 сут)", "1 крио (5 сут)", "1 крио (ПГТ-А)", "1 крио (сегментация)", "Отмена (нет бл.)"])
            outcome = st.selectbox("Клинический исход (ХГЧ)", ["Положительный (+)", "Отрицательный (-)", "Ожидается"])

        submitted = st.form_submit_button("💾 Сохранить цикл в базу и обновить KPI")
        if submitted:
            new_row = pd.DataFrame([{
                "ID_карты": card_id,
                "Дата": str(cycle_date),
                "Возраст": age,
                "АМГ": amg,
                "ФСГ": fsg,
                "Диагноз": diagnosis,
                "Протокол": protocol,
                "Гинеколог": gynecologist,
                "Эмбриолог": embryologist,
                "Ооциты_MII": oocytes_mii,
                "Оплодотворение_2PN": fert_2pn,
                "Бластоцисты": blastocysts,
                "Перенос": transfer_type,
                "Исход_ХГЧ": outcome
            }])
            st.session_state.df = pd.concat([st.session_state.df, new_row], ignore_index=True)
            st.success(f"Цикл {card_id} успешно добавлен! Статистика клиники пересчитана.")
            st.rerun()

with tab3:
    st.subheader("📄 Автоматическая генерация выписки и эмбриологического протокола")
    selected_id = st.selectbox("Выберите ID карты пациента", df["ID_карты"].tolist())
    row = df[df["ID_карты"] == selected_id].iloc[0]
    fert_rate = round((row["Оплодотворение_2PN"] / row["Ооциты_MII"] * 100), 1) if row["Ооциты_MII"] > 0 else 0
    blast_rate = round((row["Бластоцисты"] / row["Оплодотворение_2PN"] * 100), 1) if row["Оплодотворение_2PN"] > 0 else 0

    if st.button("⚡ Сформировать клиническое заключение в 1 клик"):
        lines = [
            "ВЫПИСНОЙ ЭПИКРИЗ И ЭМБРИОЛОГИЧЕСКИЙ ПРОТОКОЛ ПРОГРАММЫ ВРТ (ЭКО/ИКСИ)",
            f"ID карты пациента: {row['ID_карты']} | Дата цикла: {row['Дата']}",
            f"Лечащий врач-репродуктолог: {row['Гинеколог']} | Эмбриолог: {row['Эмбриолог']}",
            "",
            "1. КЛИНИКО-АНАМНЕСТИЧЕСКИЕ ДАННЫЕ:",
            f"Пациентка, {row['Возраст']} лет. Основной фактор бесплодия: {row['Диагноз']}.",
            f"Овариальный резерв: АМГ {row['АМГ']} нг/мл, ФСГ {row['ФСГ']} мМЕ/мл.",
            f"Схема стимуляции: {row['Протокол']}.",
            "",
            "2. ЭМБРИОЛОГИЧЕСКИЙ ЭТАП:",
            f"- Зрелых ооцитов (MII): {row['Ооциты_MII']} шт.",
            f"- Нормальное оплодотворение (2PN): {row['Оплодотворение_2PN']} зигот ({fert_rate}%).",
            f"- Получено бластоцист (5-6 сут): {row['Бластоцисты']} шт. (бластуляция: {blast_rate}%).",
            f"- Тактика переноса: {row['Перенос']}.",
            "",
            "3. ИСХОД ПРОГРАММЫ И РЕКОМЕНДАЦИИ:",
            f"Биохимический результат (ХГЧ): {row['Исход_ХГЧ']}.",
            "Рекомендовано: соблюдение протокола поддержки лютеиновой фазы и контроль УЗИ."
        ]
        summary_text = "\n".join(lines)
        st.text_area("Готовый черновик документа (можно скопировать в МИС или распечатать):", value=summary_text, height=340)
        st.markdown('<div class="disclaimer-box">⚠️ <b>Дисклеймер Human-in-the-Loop:</b> Сформировано модулем ÆTERNA Docs как черновой шаблон. Документ подлежит обязательной проверке и подписи лечащим врачом.</div>', unsafe_allow_html=True)

    with tab4:
    st.subheader("🔬 ÆTERNA Vision — Визуальный паспорт и архив эмбрионов")
    st.info("Модуль компьютерного зрения интегрируется непосредственно в карту пациента для стандартизированного фотоархива ооцитов и бластоцист перед переносом/криоконсервацией.")
    col_v1, col_v2 = st.columns([2, 1])
    with col_v1:
        st.markdown("**Возможности интегрированного модуля Vision:**")
        st.markdown("- Автоматическая сегментация внутренней клеточной массы (`ICM`) и трофэктодермы (`TE`) по фото с микроскопа (`mAP@50 = 98.1%`);")
        st.markdown("- Привязка снимков эмбрионов к обезличенному ID карты (`ER-2027-...`);")
        st.markdown("- Формирование единого визуального паспорта эмбриона для внутреннего контроля качества лаборатории.")
        st.link_button("🚀 Открыть живой стенд ÆTERNA Vision (Streamlit)", "https://streamlit.app")
    with col_v2:
        st.metric("Точность сегментации ICM", "98.1%", "mAP@50")
        st.metric("Время обработки снимка", "< 0.8 сек", "Cloud Inference")

       
