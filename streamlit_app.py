import streamlit as st
import pandas as pd
from app.config import ACTIVITIES_FILE
from app.calculator import yearly_cost, weekly_cost, monthly_cost
from app.valitation import validate


st.set_page_config(page_title='Калькулятор клубу', layout='wide')
st.title('Калькулятор виручки гуртків дитячого клубу за викладачами')
st.write("Це перший застосунок на Streamlit.")


#sidebar
uploaded = st.sidebar.file_uploader('Свій CSV зі активностями', type='csv')
if uploaded is not None:
    df = pd.read_csv(uploaded)
else:
    df = pd.read_csv(ACTIVITIES_FILE)
    st.info('Файл не завантажено, показано приклад data/activities.csv')

problems = validate(df)
if problems:
    for p in problems:
        st.error(p)
    st.stop()

#Сформували таблицю викладач -днів_на_тиждень 
df_teacher_times = df.groupby('викладач')['днів_на_тиждень'].sum().sort_values(ascending=True)

st.sidebar.title('Калькулятор гуртків')
teacher = st.sidebar.selectbox("**Викладач**", df_teacher_times.index)
teacher_subject = (df[df['викладач'] == teacher])

st.sidebar.markdown('**Предмети викладача**')
kids_counts= []
for subject in teacher_subject['назва']:
    c1, c2 = st.sidebar.columns([3,1])
    c1.write(f'- {subject}')
    count = c2.number_input('Дітей', value = 0, min_value=0, key=f'kids_{teacher}_{subject}')
    kids_counts.append(count)

#головна сторінка
c1,c2,c3 = st.columns(3)
c1.metric('Викладачів у клубі', df['викладач'].dropna().nunique())
c2.metric('Гуртків у клубі',df['назва'].dropna().nunique())
c3.metric('Занять на тиждень', int(df['днів_на_тиждень'].sum()))



#Додаємо стовпці до інформації по викладачу
teacher_subject['кількість_дітей'] = kids_counts

price = teacher_subject['ціна_грн']
times = teacher_subject['днів_на_тиждень']
teacher_subject['за_тиждень_грн'] = weekly_cost(price, times)*kids_counts
teacher_subject['за_місяць_грн'] = monthly_cost(price, times)*kids_counts
teacher_subject['за_рік_грн'] = yearly_cost(price, times)*kids_counts


#Вкладки на основной сторінці
tab_general, tab_teacher = st. tabs(["Загальна інформація", "Обраний викладач"])

with tab_general:
    
    st.dataframe(df_teacher_times)
    st.bar_chart(df_teacher_times, horizontal=True)

with tab_teacher:
    st.markdown(f"Викладач: {teacher}")
    if sum(kids_counts) == 0:
        st.warning('Оберіть кількість дітей хоча б в одній активності.')
    st.dataframe(teacher_subject.drop(columns=["викладач"]), hide_index=True )
    st.divider()
    st.markdown(f"Загальна вартість активностей викладача:  {teacher}")
    c1,c2, c3 = st.columns(3)    

total_week = int(teacher_subject['за_тиждень_грн'].sum())
total_month = int(teacher_subject['за_місяць_грн'].sum())
total_year = int(teacher_subject['за_рік_грн'].sum())

c1.metric("За тиждень, грн", total_week)
c2.metric("За місяць, грн", total_month )
c3.metric("За рік, грн", total_year)





