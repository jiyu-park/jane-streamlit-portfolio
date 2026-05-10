
import streamlit as st

st.set_page_config(
    page_title="Jane Developer Portfolio",
    page_icon="🥭",
    layout="wide"
)

projects = [
    {
        "title": "Coffee Sales Analysis",
        "category": "Data",
        "desc": "카페 매출 데이터를 분석해서 시간대별 매출 패턴과 추천 운영 전략을 정리한 프로젝트입니다.",
        "stack": ["Python", "Pandas", "Matplotlib"],
        "status": "완성"
    },
    {
        "title": "Today in Busan",
        "category": "Web",
        "desc": "외국인 관광객을 위한 부산 문화·역사·맛집 큐레이션 서비스 기획형 웹앱입니다.",
        "stack": ["Streamlit", "API", "UX"],
        "status": "제작중"
    },
    {
        "title": "Jane Developer Blog",
        "category": "Web",
        "desc": "개발 공부 기록과 에러 해결 과정을 정리하는 개인 개발 블로그입니다.",
        "stack": ["Python", "Streamlit", "CSS"],
        "status": "제작중"
    },
    {
        "title": "Seoul Rent Risk Map",
        "category": "Data",
        "desc": "청년 주거 정책 입지 선정을 위한 월세 급등 위험지역 분석 프로젝트입니다.",
        "stack": ["Python", "EDA", "Public Data"],
        "status": "아이디어"
    }
]

st.markdown("""
<style>
.block-container{
    padding-top:2rem;
    max-width:1200px;
}

.hero-title{
    font-size:5rem;
    line-height:1.05;
    font-weight:900;
    letter-spacing:-0.08em;
}

.hero-desc{
    font-size:1.3rem;
    color:#666;
    line-height:1.8;
}

.card{
    border:1px solid #e8e3dc;
    border-radius:24px;
    padding:24px;
    background:rgba(255,255,255,0.72);
    backdrop-filter: blur(14px);
    height:100%;
    box-shadow:0 18px 55px rgba(0,0,0,0.04);
}

.stack{
    display:inline-block;
    padding:6px 12px;
    border-radius:999px;
    background:#f5f1eb;
    margin:4px;
    font-size:0.85rem;
    font-weight:700;
}

.section-title{
    font-size:2.4rem;
    font-weight:900;
    letter-spacing:-0.05em;
    margin-top:3rem;
}

.quote{
    text-align:center;
    font-size:2rem;
    padding:3rem 0;
    font-family:cursive;
}

.small{
    color:#777;
}
</style>
""", unsafe_allow_html=True)

# NAV
nav1, nav2, nav3 = st.columns([1,5,1])

with nav1:
    st.markdown("## 🥭")

with nav2:
    st.markdown("### Blog &nbsp;&nbsp;&nbsp; Projects &nbsp;&nbsp;&nbsp; About &nbsp;&nbsp;&nbsp; Archive")

with nav3:
    st.button("Subscribe")

st.divider()

# HERO
left, right = st.columns([1.05, 1])

with left:
    st.markdown("### 👋 HELLO!")
    st.markdown('<div class="hero-title">I build things<br>for the web.</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-desc">개발하고, 만들고, 때로는 부수고,<br>다시 고치는 그런 하루들을 기록합니다.</div>',
        unsafe_allow_html=True
    )
    st.write("")
    st.button("Latest Posts →")

with right:
    st.image("jane.png", use_container_width=True)

# PORTFOLIO
st.markdown('<div class="section-title">Portfolio</div>', unsafe_allow_html=True)

p1, p2 = st.columns([2,1])

with p1:
    st.markdown("""
    <div class="card">
    <h2>데이터와 웹을 연결하는 주니어 개발자</h2>
    <p class="small">
    Python 기반 데이터 분석을 공부하며,
    분석 결과를 사람들이 보기 쉬운 웹 서비스로 표현하는 것에 관심이 있습니다.
    작게 만들고 빠르게 개선하며 성장 중입니다.
    </p>
    </div>
    """, unsafe_allow_html=True)

with p2:
    st.markdown("""
    <div class="card">
    <h3>Skills</h3>
    <div class="stack">Python</div>
    <div class="stack">Streamlit</div>
    <div class="stack">Pandas</div>
    <div class="stack">SQL</div>
    <div class="stack">HTML/CSS</div>
    <div class="stack">GitHub</div>
    </div>
    """, unsafe_allow_html=True)

# FILTER
st.markdown('<div class="section-title">Projects</div>', unsafe_allow_html=True)

categories = ["All"] + sorted(list(set([p["category"] for p in projects])))
selected = st.radio("카테고리", categories, horizontal=True)

filtered = projects
if selected != "All":
    filtered = [p for p in projects if p["category"] == selected]

# PROJECT CARDS
cols = st.columns(2)

for idx, project in enumerate(filtered):
    with cols[idx % 2]:
        stacks = "".join([f'<div class="stack">{s}</div>' for s in project["stack"]])

        st.markdown(f"""
        <div class="card">
            <p><b>{project["category"]}</b> · {project["status"]}</p>
            <h2>{project["title"]}</h2>
            <p class="small">{project["desc"]}</p>
            <div>{stacks}</div>
        </div>
        """, unsafe_allow_html=True)

# QUOTE
st.markdown("""
<div class="quote">
“<br>
Code. Create. Repeat.<br>
— Jane
</div>
""", unsafe_allow_html=True)

# CONTACT
st.markdown('<div class="section-title">Contact</div>', unsafe_allow_html=True)

with st.container(border=True):
    email = st.text_input("이메일")
    if st.button("구독하기"):
        if "@" in email:
            st.success(f"{email} 구독 완료!")
        else:
            st.error("이메일 형식으로 입력해주세요.")

st.caption("© 2024 Jane. All rights reserved.")
