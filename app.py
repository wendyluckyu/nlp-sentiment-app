import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from snownlp import SnowNLP

# ---------- 页面配置 ----------
st.set_page_config(page_title="情感分析与意见挖掘平台", page_icon="💬", layout="wide")

# ---------- CSS 蓝色主题 ----------
st.markdown(
    """
    <style>
    .main {background-color: #f0f4ff;}
    h1, h2, h3 {color: #1a3e78;}
    .stTabs [data-baseweb="tab-list"] {gap: 8px;}
    .stTabs [data-baseweb="tab"] {
        background-color: #d6e4ff; border-radius: 8px 8px 0 0;
        padding: 8px 20px; font-weight: 600; color: #1a3e78;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1a3e78 !important; color: #ffffff !important;
    }
    .card-positive {
        background: linear-gradient(135deg, #d4edda, #c3e6cb);
        border-left: 6px solid #28a745; border-radius: 10px;
        padding: 20px; margin: 10px 0;
    }
    .card-negative {
        background: linear-gradient(135deg, #f8d7da, #f5c6cb);
        border-left: 6px solid #dc3545; border-radius: 10px;
        padding: 20px; margin: 10px 0;
    }
    .card-neutral {
        background: linear-gradient(135deg, #fff3cd, #ffeeba);
        border-left: 6px solid #ffc107; border-radius: 10px;
        padding: 20px; margin: 10px 0;
    }
    .metric-box {
        background: #ffffff; border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        padding: 20px; text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("💬 电商评论情感分析与意见挖掘平台")
st.caption("Week 10 · 情感分析（Sentiment Analysis）")

# ---------- 预设数据 ----------
SAMPLE_REVIEWS = [
    "这个手机太棒了！屏幕清晰，运行流畅，非常满意！",
    "质量很差，用了一周就坏了，客服态度也不好。",
    "还可以吧，价格合适，但是功能一般。",
    "物流很快，包装完好，产品符合预期。",
    "屏幕在太阳底下根本看不清楚。",
    "电池续航能力很强，充一次电能用两天。",
    "这是我买过最糟糕的产品，完全不值这个价格。",
    "性价比不错，适合日常使用。",
    "拍照效果很好，夜景模式特别清晰。",
    "手机玩游戏半小时就发烫严重。",
    "外观设计很漂亮，手感也很好。",
    "系统经常卡顿，体验很差。",
]

TREND_DATA = {
    "日期": ["5/1", "5/2", "5/3", "5/4", "5/5", "5/6", "5/7"],
    "正面比例": [0.65, 0.70, 0.62, 0.58, 0.72, 0.68, 0.75],
    "负面比例": [0.20, 0.18, 0.25, 0.30, 0.15, 0.20, 0.12],
    "中性比例": [0.15, 0.12, 0.13, 0.12, 0.13, 0.12, 0.13],
}

LABEL_CN = {"positive": "正面 😊", "negative": "负面 😞", "neutral": "中性 😐"}
LABEL_COLOR = {"positive": "#28a745", "negative": "#dc3545", "neutral": "#ffc107"}


# ---------- 核心函数 ----------
def analyze_sentiment(text: str):
    s = SnowNLP(text)
    score = s.sentiments  # 0-1
    if score > 0.6:
        label = "positive"
    elif score < 0.4:
        label = "negative"
    else:
        label = "neutral"
    return label, score


# ---------- 标签页 ----------
tab1, tab2, tab3 = st.tabs(
    ["📝 单文本情感分析", "📊 批量评论分析", "📈 情感趋势分析"]
)

# ==================== 模块1：单文本情感分析 ====================
with tab1:
    st.subheader("单文本情感分析")
    st.markdown("输入一段中文文本，点击按钮即可获得情感分析结果。")

    user_text = st.text_area(
        "请输入文本：",
        value="这款手机拍照效果非常好，夜景模式清晰度很高，非常满意！",
        height=120,
    )

    if st.button("🔍 分析情感", type="primary", key="btn_single"):
        if not user_text.strip():
            st.warning("请输入文本内容。")
        else:
            label, score = analyze_sentiment(user_text)

            col1, col2 = st.columns([1, 1])

            with col1:
                # Plotly 仪表盘
                fig = go.Figure(
                    go.Indicator(
                        mode="gauge+number",
                        value=score,
                        number={"suffix": "", "font": {"size": 48}},
                        title={"text": "情感置信度", "font": {"size": 20}},
                        gauge={
                            "axis": {"range": [0, 1], "tickwidth": 2},
                            "bar": {"color": LABEL_COLOR[label]},
                            "steps": [
                                {"range": [0, 0.4], "color": "#f8d7da"},
                                {"range": [0.4, 0.6], "color": "#fff3cd"},
                                {"range": [0.6, 1], "color": "#d4edda"},
                            ],
                            "threshold": {
                                "line": {"color": "#1a3e78", "width": 3},
                                "thickness": 0.8,
                                "value": score,
                            },
                        },
                    )
                )
                fig.update_layout(height=300, margin=dict(t=60, b=20, l=40, r=40))
                st.plotly_chart(fig, use_container_width=True)

            with col2:
                # 彩色结果卡片
                card_class = f"card-{label}"
                st.markdown(
                    f"""
                    <div class="{card_class}">
                        <h2 style="margin:0 0 8px 0;">{LABEL_CN[label]}</h2>
                        <p style="font-size:16px; margin:0;">情感分数：<b>{score:.4f}</b></p>
                        <p style="font-size:14px; color:#555; margin:8px 0 0 0;">
                            分数范围 0–1，越接近 1 越正面
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                st.markdown("")
                st.info(
                    "**判定规则：** 分数 > 0.6 → 正面 | 分数 < 0.4 → 负面 | 其余 → 中性"
                )

# ==================== 模块2：批量评论分析 ====================
with tab2:
    st.subheader("批量评论分析")
    st.markdown("对预设的电商评论进行批量情感分析，查看整体情感分布。")

    if st.button("🚀 批量分析", type="primary", key="btn_batch"):
        results = []
        for review in SAMPLE_REVIEWS:
            label, score = analyze_sentiment(review)
            results.append(
                {"评论": review, "情感": LABEL_CN[label], "分数": round(score, 4)}
            )

        df = pd.DataFrame(results)

        # 统计
        counts = {"正面 😊": 0, "负面 😞": 0, "中性 😐": 0}
        for r in results:
            counts[r["情感"]] += 1

        col_table, col_pie = st.columns([3, 2])

        with col_table:
            st.markdown("#### 分析结果")
            st.dataframe(df, use_container_width=True, height=440)

        with col_pie:
            st.markdown("#### 情感分布")
            labels = list(counts.keys())
            values = list(counts.values())
            colors = ["#28a745", "#dc3545", "#ffc107"]

            fig_pie = go.Figure(
                go.Pie(
                    labels=labels,
                    values=values,
                    marker=dict(colors=colors),
                    hole=0.4,
                    textinfo="label+percent",
                    textfont=dict(size=14),
                )
            )
            fig_pie.update_layout(
                height=400, margin=dict(t=30, b=20, l=20, r=20), showlegend=False
            )
            st.plotly_chart(fig_pie, use_container_width=True)

            # 摘要指标
            st.markdown("---")
            m1, m2, m3 = st.columns(3)
            m1.metric("正面", f"{counts['正面 😊']} 条")
            m2.metric("负面", f"{counts['负面 😞']} 条")
            m3.metric("中性", f"{counts['中性 😐']} 条")

# ==================== 模块3：情感趋势分析 ====================
with tab3:
    st.subheader("情感趋势分析")
    st.markdown("展示某产品近 7 天的评论情感变化趋势。")

    df_trend = pd.DataFrame(TREND_DATA)

    fig_trend = go.Figure()
    fig_trend.add_trace(
        go.Scatter(
            x=df_trend["日期"],
            y=df_trend["正面比例"],
            mode="lines+markers",
            name="正面",
            line=dict(color="#28a745", width=3),
            marker=dict(size=8),
        )
    )
    fig_trend.add_trace(
        go.Scatter(
            x=df_trend["日期"],
            y=df_trend["负面比例"],
            mode="lines+markers",
            name="负面",
            line=dict(color="#dc3545", width=3),
            marker=dict(size=8),
        )
    )
    fig_trend.add_trace(
        go.Scatter(
            x=df_trend["日期"],
            y=df_trend["中性比例"],
            mode="lines+markers",
            name="中性",
            line=dict(color="#ffc107", width=3),
            marker=dict(size=8),
        )
    )

    fig_trend.update_layout(
        title="近 7 天评论情感趋势",
        xaxis_title="日期",
        yaxis_title="比例",
        yaxis=dict(tickformat=".0%", range=[0, 1]),
        height=450,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
        margin=dict(t=80, b=40, l=60, r=40),
    )

    st.plotly_chart(fig_trend, use_container_width=True)

    st.markdown("---")
    st.dataframe(df_trend, use_container_width=True)
