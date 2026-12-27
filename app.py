import streamlit as st
import importlib
import html

st.set_page_config(
    page_title="منصة علوم أولى إعدادي 2026/2027",
    page_icon="🔬",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    direction: rtl;
    background-color: #f4f8ff;
}

h1, h2, h3, p, label {
    direction: rtl;
    text-align: right;
}

.lesson-card {
    background: white;
    padding: 30px;
    border-radius: 20px;
    border: 2px solid #dbeafe;
    color: #172554;
    font-size: 25px;
    line-height: 2;
    direction: rtl;
    text-align: right;
    white-space: normal;
}

.stButton button {
    font-size: 22px;
    border-radius: 12px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

LESSONS = {
    "الوحدة الأولى: المادة": [
        ("تركيب الذرة", "lesson_01"),
        ("الجدول الدوري لتصنيف العناصر", "lesson_02"),
        ("المادة وخصائصها", "lesson_03"),
        ("الروابط الكيميائية", "lesson_04"),
    ],
    "الوحدة الثانية: مجالات القوى": [
        ("القوى الكهربية", "lesson_05"),
        ("القوى المغناطيسية", "lesson_06"),
        ("قوى الجاذبية", "lesson_07"),
    ],
    "الوحدة الثالثة: الكائنات الحية": [
        ("الخلايا والحياة", "lesson_08"),
        ("الصفات العامة للكائنات الحية", "lesson_09"),
        ("الميكروبات", "lesson_10"),
    ],
    "الوحدة الرابعة: الأرض والشمس والقمر": [
        ("الأرض والنظام الشمسي", "lesson_11"),
        ("خسوف القمر", "lesson_12"),
    ]
}

st.title("🔬 منصة المراجعة النهائية في العلوم")
st.subheader("الصف الأول الإعدادي | 2026 / 2027")

unit = st.selectbox(
    "📚 اختر الوحدة",
    list(LESSONS.keys())
)

lesson_names = [
    name for name, module in LESSONS[unit]
]

selected_lesson = st.selectbox(
    "📖 اختر الدرس",
    lesson_names
)

module_name = dict(LESSONS[unit])[selected_lesson]

try:
    lesson_module = importlib.import_module(module_name)
    slides = lesson_module.slides
except (ImportError, AttributeError):
    st.warning("ملف الدرس غير موجود أو غير مكتمل بعد.")
    st.stop()

if not slides:
    st.info("لم تتم إضافة شرائح لهذا الدرس بعد.")
    st.stop()

if "current_lesson" not in st.session_state:
    st.session_state.current_lesson = module_name
    st.session_state.slide_index = 0

if st.session_state.current_lesson != module_name:
    st.session_state.current_lesson = module_name
    st.session_state.slide_index = 0

index = st.session_state.slide_index
slide = slides[index]

st.progress((index + 1) / len(slides))

st.write(f"الشريحة {index + 1} من {len(slides)}")

st.markdown(
    f"<h2>{html.escape(slide['title'])}</h2>",
    unsafe_allow_html=True
)

content = html.escape(slide["content"])
content = content.replace("\n", "<br>")

st.markdown(
    f'<div class="lesson-card">{content}</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    if st.button(
        "➡️ الشريحة التالية",
        disabled=index == len(slides) - 1
    ):
        st.session_state.slide_index += 1
        st.rerun()

with col2:
    if st.button(
        "⬅️ الشريحة السابقة",
        disabled=index == 0
    ):
        st.session_state.slide_index -= 1
        st.rerun()

if index == len(slides) - 1:
    st.success("🎉 أحسنت! انتهيت من مراجعة الدرس.")
