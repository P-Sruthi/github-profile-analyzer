import streamlit as st

from github_api import (
    get_user_profile,
    get_user_repositories
)

from analytics import (
    calculate_statistics,
    calculate_developer_score,
    get_developer_level
)

from visualizations import (
    language_pie_chart,
    top_repositories_chart,
    repository_timeline_chart
)

# -------------------------
# Page Configuration
# -------------------------

st.set_page_config(
    page_title="GitHub Profile Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 GitHub Profile Analyzer")
st.write("Analyze any public GitHub profile")

st.markdown("---")

# -------------------------
# Username Input
# -------------------------

username = st.text_input(
    "Enter GitHub Username",
    placeholder="e.g. torvalds"
)

# -------------------------
# Analyze Button
# -------------------------

if st.button("Analyze Profile"):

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

    # -------------------------
    # Profile Section
    # -------------------------

    st.subheader("👤 Profile Information")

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

        st.write(
            profile.get("bio") or "No bio available"
        )

        st.markdown(
            f"🔗 [View GitHub Profile]({profile['html_url']})"
        )

        m1, m2, m3 = st.columns(3)

        m1.metric(
            "Followers",
            profile["followers"]
        )

        m2.metric(
            "Following",
            profile["following"]
        )

        m3.metric(
            "Repositories",
            profile["public_repos"]
        )

    st.markdown("---")

    # -------------------------
    # Analytics Section
    # -------------------------

    st.subheader("📈 Repository Analytics")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "⭐ Total Stars",
        stats["total_stars"]
    )

    c2.metric(
        "🍴 Total Forks",
        stats["total_forks"]
    )

    c3.metric(
        "📊 Average Stars",
        stats["average_stars"]
    )

    c4.metric(
        "💻 Top Language",
        stats["most_used_language"]
    )

    st.success(
        f"🏆 Most Starred Repository: {stats['most_starred_repo']}"
    )

    st.markdown("---")

    # -------------------------
    # Charts
    # -------------------------

    st.subheader("📊 Visualizations")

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

    st.markdown("---")

    # -------------------------
    # Repository Table
    # -------------------------

    st.subheader("📂 Repository Details")

    repo_table = []

    for repo in repos:

        repo_table.append({
            "Repository": repo["name"],
            "Language": repo["language"],
            "Stars": repo["stargazers_count"],
            "Forks": repo["forks_count"],
            "URL": repo["html_url"]
        })

    st.dataframe(
        repo_table,
        use_container_width=True
    )
    st.markdown("## 🏅 Developer Score")

    st.metric(
        "Score",
        f"{score}/100"
    )

    st.success(level)