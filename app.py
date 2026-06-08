import streamlit as st

from github_api import (
    get_user_profile,
    get_user_repositories
)

from analytics import (
    calculate_statistics,
    calculate_developer_score,
    get_developer_level,
    generate_insights
)

from visualizations import (
    language_pie_chart,
    top_repositories_chart,
    repository_timeline_chart
)

# -------------------------------------------------
# Page Config
# -------------------------------------------------

st.set_page_config(
    page_title="GitHub Profile Analyzer",
    page_icon="📊",
    layout="wide"
)

# -------------------------------------------------
# Professional Dashboard Styling
# -------------------------------------------------

st.markdown("""
<style>

.block-container{
    padding-top:1rem;
    max-width:1400px;
}

[data-testid="stMetric"]{
    background:#161B22;
    border:1px solid #30363D;
    border-radius:14px;
    padding:18px;
}

[data-testid="stMetricValue"]{
    color:white;
    font-size:30px;
}

[data-testid="stMetricLabel"]{
    color:#CBD5E1;
}

.score-card{
    background:linear-gradient(
        135deg,
        #2563EB,
        #7C3AED
    );
    padding:25px;
    border-radius:18px;
    text-align:center;
    color:white;
    margin-bottom:20px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# Header
# -------------------------------------------------

st.markdown("""
<div style="
background:#161B22;
padding:30px;
border-radius:16px;
border:1px solid #30363D;
">

<h1 style="margin:0;">
GitHub Profile Analyzer
</h1>

<p style="color:#8B949E;">
Analyze GitHub profiles, repositories, developer activity and repository insights.
</p>

</div>
""", unsafe_allow_html=True)
# -------------------------------------------------
# Sidebar
# -------------------------------------------------

st.sidebar.markdown("""
## GitHub Analyzer

Enter a public GitHub username and generate analytics.

---
""")

username = st.sidebar.text_input(
    "GitHub Username",
    placeholder="e.g. torvalds"
)

analyze = st.sidebar.button(
    "Analyze Profile"
)

# -------------------------------------------------
# Main Logic
# -------------------------------------------------

if analyze:

    if not username.strip():
        st.warning("Please enter a GitHub username")
        st.stop()

    profile = get_user_profile(username)

    if profile is None:
        st.error("GitHub user not found")
        st.stop()

    repos = get_user_repositories(username)

    if repos is None:
        st.error("Unable to fetch repositories")
        st.stop()

    stats = calculate_statistics(repos)

    score = calculate_developer_score(
        profile,
        repos
    )

    level = get_developer_level(score)

    # -------------------------------------------------
    # Profile Section
    # -------------------------------------------------

    st.subheader("Overview")

    col1, col2 = st.columns([1, 4])

    with col1:
        st.image(
            profile["avatar_url"],
            width=180
        )

    with col2:

        st.markdown(
            f"## {profile.get('name') or profile['login']}"
        )

        st.markdown(
            f"**Username:** @{profile['login']}"
        )

        st.write(
            profile.get("bio") or "No bio available"
        )

        st.markdown(
            f"[View GitHub Profile]({profile['html_url']})"
        )

    st.divider()

    # -------------------------------------------------
    # Developer Score
    # -------------------------------------------------

    score_color = "#22C55E" if score >= 80 else "#F59E0B"

    st.markdown(f"""
    <div style="
    background:#161B22;
    border:1px solid #30363D;
    padding:20px;
    border-radius:14px;
    ">

    <h3>Developer Score</h3>

    <h1 style="color:{score_color};">
    {score}/100
    </h1>

    <p>{level}</p>

    </div>
    """, unsafe_allow_html=True)
    insights = generate_insights(
        profile,
        repos,
        stats
    )

    st.subheader("Insights")

    for insight in insights:
        st.info(insight)

    # -------------------------------------------------
    # Profile Metrics
    # -------------------------------------------------

    st.subheader("Profile Metrics")

    p1, p2, p3 = st.columns(3)

    p1.metric(
        "Followers",
        profile["followers"]
    )

    p2.metric(
        "Following",
        profile["following"]
    )

    p3.metric(
        "Repositories",
        profile["public_repos"]
    )

    st.divider()

    # -------------------------------------------------
    # Repository Analytics
    # -------------------------------------------------

    st.subheader("Repository Analytics")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Stars",
        stats["total_stars"]
    )

    c2.metric(
        "Total Forks",
        stats["total_forks"]
    )

    c3.metric(
        "Average Stars",
        stats["average_stars"]
    )

    c4.metric(
        "Top Language",
        stats["most_used_language"]
    )

    st.info(
        f"Most Starred Repository: {stats['most_starred_repo']}"
    )

    st.divider()

    # -------------------------------------------------
    # Visualizations
    # -------------------------------------------------

    st.subheader("Visualizations")

    chart1, chart2 = st.columns(2)

    with chart1:
        st.pyplot(
            language_pie_chart(repos)
        )

    with chart2:
        st.pyplot(
            top_repositories_chart(repos)
        )

    st.pyplot(
        repository_timeline_chart(repos)
    )

    st.divider()

    # -------------------------------------------------
    # Repository Table
    # -------------------------------------------------

    st.subheader("Repository Details")

    repo_table = []

    for repo in repos:

        repo_table.append({
            "Repository": repo["name"],
            "Language": repo["language"],
            "Stars": repo["stargazers_count"],
            "Forks": repo["forks_count"]
        })

    st.dataframe(
        repo_table,
        use_container_width=True,
        hide_index=True
    )