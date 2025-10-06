# app.py
# Streamlit 스탯 계산기 (탭 2개)
# - 체력 STEP=50 / 마력 STEP=25
# - 출력: 0.0조 (원단위 풀숫자)

import streamlit as st

# ---------------- 기본 설정 ----------------
st.set_page_config(page_title="스탯 계산기", page_icon="🧮", layout="centered")

BASE_VALUE = 10_000_000
STEP_HP = 50
STEP_MP = 25  # 마력은 1스텝 25

INTERVALS_HP = [
    (0,         300_000,   1),
    (300_000,   500_000,   2),
    (500_000,   1_000_000, 5),
    (1_000_000, 1_300_000, 10),
    (1_300_000, 1_800_000, 20),
    (1_800_000, 2_000_000, 30),
    (2_000_000, 2_300_000, 50),
    (2_300_000, 2_400_000, 100),
    (2_400_000, 2_600_000, 250),
    (2_600_000, 10**12,    300),
]

INTERVALS_MP = [
    (0,         300_000,   1),
    (300_000,   700_000,   2),
    (700_000,   800_000,   5),
    (800_000,   900_000,   10),
    (900_000,   1_000_000, 20),
    (1_000_000, 1_100_000, 30),
    (1_100_000, 1_200_000, 40),
    (1_200_000, 1_400_000, 50),
    (1_400_000, 1_600_000, 100),
    (1_600_000, 1_800_000, 250),
    (1_800_000, 10**12,    300),
]

# ---------------- 유틸 ----------------
def calc_total(x: int, intervals, step: int) -> int:
    total = 0
    for (L, U, M) in intervals:
        used = max(min(x - L, U - L), 0)
        subtotal = (used / step) * BASE_VALUE * M
        if used > 0:
            total += subtotal
        if x < U:
            break
    return int(total)

def fmt_jo(n: int) -> str:
    return f"{n/10**12:,.1f}조"

def fmt_jo_and_full(n: int) -> str:
    return f"{n/10**12:,.1f}조 ({n:,})"

# ---------------- UI ----------------
st.title("🧮 스탯 계산기")

tab1, tab2 = st.tabs(["누적스탯", "목표체마"])

with tab1:
    st.subheader("누적스탯")
    c1, c2 = st.columns(2)
    with c1:
        hp = st.number_input("체력", min_value=0, step=10_000, value=0, format="%d")
    with c2:
        mp = st.number_input("마력", min_value=0, step=10_000, value=0, format="%d")

    total_hp = calc_total(hp, INTERVALS_HP, STEP_HP)
    total_mp = calc_total(mp, INTERVALS_MP, STEP_MP)
    total_sum = total_hp + total_mp

    st.markdown(f"**체력 누적** : {fmt_jo_and_full(total_hp)}")
    st.markdown(f"**마력 누적** : {fmt_jo_and_full(total_mp)}")
    st.markdown(f"**총합** : {fmt_jo_and_full(total_sum)}")

with tab2:
    st.subheader("목표체마")
    left, right = st.columns(2)
    with left:
        st.caption("현재 체마")
        cur_hp = st.number_input("현재 체력", min_value=0, step=10_000, value=0, format="%d", key="cur_hp")
        cur_mp = st.number_input("현재 마력", min_value=0, step=10_000, value=0, format="%d", key="cur_mp")
    with right:
        st.caption("목표 체마")
        goal_hp = st.number_input("목표 체력", min_value=0, step=10_000, value=0, format="%d", key="goal_hp")
        goal_mp = st.number_input("목표 마력", min_value=0, step=10_000, value=0, format="%d", key="goal_mp")

    need_hp = 0 if goal_hp <= cur_hp else (calc_total(goal_hp, INTERVALS_HP, STEP_HP) - calc_total(cur_hp, INTERVALS_HP, STEP_HP))
    need_mp = 0 if goal_mp <= cur_mp else (calc_total(goal_mp, INTERVALS_MP, STEP_MP) - calc_total(cur_mp, INTERVALS_MP, STEP_MP))
    need_sum = need_hp + need_mp

    st.markdown(f"**체력 필요경험치** : {fmt_jo_and_full(need_hp)}")
    st.markdown(f"**마력 필요경험치** : {fmt_jo_and_full(need_mp)}")
    st.markdown(f"**총합 필요경험치** : {fmt_jo_and_full(need_sum)}")
