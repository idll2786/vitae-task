import streamlit as st

st.set_page_config(page_title="个人简历生成器", page_icon="", layout="wide")
st.title('🔥烈火战神')

c1,c2=st.columns([1,2])
with c1:
    st.title('宠物信息表单')
    st.markdown('***')
    
    mingzi = st.text_input('名字', autocomplete='')

    xingge = st.text_input('性格', autocomplete='')

    shuxing = st.text_input('属性', autocomplete='')

    zhongzu = st.text_input('种族', autocomplete='')

    ate=st.date_input("出生日期",value=None)
    def my_format_func(option):
        return f'{option}'
    xingbie = st.selectbox('性别：', ['男', '女', '其他'], format_func=my_format_func, index=2)

    def my_format_func(option):
        return f'{option}'

    
    city1 = st.selectbox('宠物进化：', ['普通进化', '特殊进化', '超进化'], format_func=my_format_func, index=2)


    


    def my_format_func(option):
        return f'{option}'

    options_1 = st.multiselect(
    '36级配招推荐',
    ['烈焰爆弹', '烈焰冲锋', '爆裂灼烧', '火焰漩涡', '暴击枪', '火烧眉毛'],
    ['烈焰爆弹', '火烧眉毛'],
    format_func=my_format_func,
    )

    def my_format_func(option):
        return f'{option}'

    options_2 = st.multiselect(
    '100级配招推荐',
    ['魔焰瞬击', '巨焰吞噬', '爆裂灼烧', '火焰漩涡', '暗黑诅咒', '火烧眉毛'],
    ['魔焰瞬击', '巨焰吞噬'],
    format_func=my_format_func,
    )

    from datetime import datetime, time

    age = st.slider('精力',36,86,150)

    values = st.slider(
    '种族值均值分析',
    0.0, 200.0, (105.0, 150.0))
    st.write('你选择的范围是：', values)


    init_text = "烈火战神是《洛克王国》中人气颇高的强魔攻型超进化宠物"
    st.text_area(label='宠物简介：', value=init_text,
            height=200, max_chars=200)


    from datetime import datetime, time

    
    w1 = st.time_input("火苗每日捕抓时间刷新")


    photo=st.file_uploader("上传宠物照片")
    if photo is not None:
        bytes_data=photo.getvalue()
    




with c2:
    st.title('简历实时浏览')
    st.markdown('***')
    a1,a2=st.columns(2)
    with a1:

        st.write('名字:',mingzi)
        st.write('性格:',xingge)
        st.write('属性:',shuxing)
        st.write('种族:',zhongzu)
        st.write("出生日期:",ate)
        if photo is not None:
            st.image(bytes_data)
        
    with a2:
        st.write('性别:',xingbie)
        st.write('宠物进化:',city1)
        s = ''
        for i in options_1:
            s=s+i
        st.write('36级配招推荐:',s)


        



        
        q = ''
        for i in options_2:
            q=q+i
            
        st.write('100级配招推荐:',q)
        
        
        st.write('精力:',age)
        st.write('种族值均值分析:',values)
    st.markdown('***')

    
    st.title('宠物简介')
    st.text('烈火战神的前身是火神，而火神的起源可追溯至维苏威火山深处的一颗神秘火种。传说这颗火种吸收了火山亿万年的能量，在某次地壳运动中被激发，孕育出了火神的雏形。诞生之初的火神虽拥有强大的火焰之力，身体却异常脆弱。为了在残酷的自然环境中生存，它开始了漫长的自我修炼。'
'在修炼过程中，火神学会了操控火山中的岩浆与烈焰，甚至能召唤出火焰精灵助战。它曾在火焰山脉单枪匹马击败邪恶的火焰领主，拯救了被困的洛克勇士；也曾深入神秘森林，与黑暗势力展开激战，保卫了王国的和平。这些战斗不仅锤炼了火神的实力，更让它成为洛克王国火系力量的象征')


    st.title('获得方法')
    st.text('玩家需要先拥有火神，火神可以在维苏威火山口刷出，也可能是初始选择的宠物。当火神达到 100 级后，携带燃料棒和火焰玻璃，即可进行超进化成为烈火战神。其中，燃料棒可通过打败维修站的火箭龙获得，火焰玻璃可通过打败维苏威地心的科伦斯获得。')
    
    


    








