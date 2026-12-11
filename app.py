import streamlit as st
from google import genai

# ⚠️ کلید جدید خودت رو اینجا بذار (بین دو تا دابل کوتیشن)
API_KEY = "اینجا-کلید-خودت-رو-بذار"

# تنظیم کلاینت جدید گوگل
client = genai.Client(api_key=API_KEY)

st.title("نویسه")
st.write("دستیار پیش‌نویس قرارداد و اسناد کسب‌وکار")
st.divider()

st.subheader("اطلاعات قرارداد را وارد کنید:")
with st.form("contract_form"):
    party_a = st.text_input("نام طرف اول (مثلاً: آقای احمدی)")
    party_b = st.text_input("نام طرف دوم (مثلاً: خانم رضایی)")
    subject = st.text_input("موضوع قرارداد (مثلاً: طراحی وب‌سایت)")
    amount = st.number_input("مبلغ قرارداد (به تومان)", min_value=0, step=100000)
    
    submitted = st.form_submit_button("ساخت پیش‌نویس با هوش مصنوعی")

if submitted:
    if not party_a or not party_b or not subject:
        st.warning("لطفاً حداقل نام طرفین و موضوع قرارداد را وارد کنید.")
    else:
        with st.spinner("هوش مصنوعی در حال نوشتن قرارداد است... ⏳"):
            try:
                prompt = f"""
                تو یک دستیار حقوقی هستی. بر اساس اطلاعات زیر یک پیش‌نویس قرارداد رسمی به زبان فارسی بنویس.
                - طرف اول: {party_a}
                - طرف دوم: {party_b}
                - موضوع: {subject}
                - مبلغ: {amount} تومان
                حتماً در انتها بنویس: "این متن صرفاً یک پیش‌نویس است و جایگزین مشاوره حقوقی نیست."
                """
                
                # استفاده از مدل جدید و کتابخانه جدید
                response = client.models.generate_content(
                 model='gemini-3.8-flash',
                    contents=prompt,
                )
                
                st.success("پیش‌نویس آماده شد!")
                st.text_area("متن قرارداد:", value=response.text, height=400)
                
            except Exception as e:
                st.error(f"خطایی رخ داد: {e}")