import streamlit as st

# 화면 중앙 정렬 및 기본 설정
st.set_page_config(page_title="모임 회비 관리 계산기")

# --- 🎨 디자인(CSS) 강제 적용 ---
st.markdown("""
    <style>
    /* Submit 버튼 주황색으로 변경 */
    div.stButton > button[kind="primary"] {
        background-color: #ff7f0e !important;
        border-color: #ff7f0e !important;
        color: white !important;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #e67300 !important;
        border-color: #e67300 !important;
    }
    </style>
""", unsafe_allow_html=True)

# 제목과 설명
st.markdown("<h1 style='text-align: center;'>모임 회비 관리 계산기</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.</p>", unsafe_allow_html=True)
st.write("")

# --- 상태 저장(Session State) 초기화 ---
if 'total_amount' not in st.session_state:
    st.session_state.total_amount = 100000
if 'people' not in st.session_state:
    st.session_state.people = 4
if 'slider_key' not in st.session_state:
    st.session_state.slider_key = 10
if 'num_key' not in st.session_state:
    st.session_state.num_key = 10
if 'per_person' not in st.session_state:
    st.session_state.per_person = 0
if 'total_with_tip' not in st.session_state:
    st.session_state.total_with_tip = 0

# 팁 비율 동기화 및 초기화 함수
def update_from_slider():
    st.session_state.num_key = st.session_state.slider_key
def update_from_num():
    st.session_state.slider_key = st.session_state.num_key
def reset_tip():
    st.session_state.slider_key = 10
    st.session_state.num_key = 10

# Clear 버튼 초기화 함수
def clear_inputs():
    st.session_state.total_amount = 100000
    st.session_state.people = 4
    st.session_state.slider_key = 10
    st.session_state.num_key = 10
    st.session_state.per_person = 0
    st.session_state.total_with_tip = 0

# --- 화면 구성 ---
col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.number_input("총 금액 (원)", step=1000, key='total_amount')
        st.number_input("인원 수 (명)", step=1, key='people')
        
        st.write("") # 간격 살짝 띄우기
        
        # 🌟 팁 비율 영역 (Gradio 스타일로 완벽 배치)
        tip_label_col, tip_num_col, tip_reset_col = st.columns([4.5, 3, 1.2])
        
        with tip_label_col:
            # 글씨가 숫자 입력칸과 높이가 맞도록 여백(padding) 추가
            st.markdown("<div style='padding-top: 8px; font-size: 14px;'>팁/서비스 비율 (%)</div>", unsafe_allow_html=True)
        with tip_num_col:
            # 숫자 입력칸
            st.number_input("팁", 0, 20, key="num_key", on_change=update_from_num, label_visibility="collapsed")
        with tip_reset_col:
            # 되돌리기(리셋) 버튼
            st.button("↺", on_click=reset_tip, use_container_width=True, help="팁 비율 10%로 초기화")
        
        # 슬라이더를 그 아래에 넓게 배치
        st.slider("팁", 0, 20, key="slider_key", on_change=update_from_slider, label_visibility="collapsed")
        
        st.write("") # 버튼 위 간격 살짝 띄우기
        
        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            st.button("Clear", on_click=clear_inputs, use_container_width=True)
        with btn_col2:
            submit_btn = st.button("Submit", type="primary", use_container_width=True)

with col2:
    with st.container(border=True):
        if submit_btn:
            if st.session_state.people > 0:
                st.session_state.total_with_tip = int(st.session_state.total_amount * (1 + st.session_state.slider_key / 100))
                st.session_state.per_person = int(st.session_state.total_with_tip / st.session_state.people)
        
        st.text_input("1인당 금액 (원)", value=st.session_state.per_person, disabled=True)
        st.text_input("팁 포함 총 금액 (원)", value=st.session_state.total_with_tip, disabled=True)