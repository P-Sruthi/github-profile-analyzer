import pandas as pd
import matplotlib.pyplot as plt


def language_pie_chart(repositories):
    """
    Create a pie chart showing language distribution.
    """

    languages = []

    for repo in repositories:
        if repo["language"]:
            languages.append(repo["language"])

    # Handle empty language data
    if not languages:
        fig, ax = plt.subplots(figsize=(5, 5))
        ax.text(
            0.5,
            0.5,
            "No Language Data Available",
            ha="center",
            va="center",
            fontsize=12
        )
        return fig

    language_counts = pd.Series(languages).value_counts()

    fig, ax = plt.subplots(figsize=(5, 5))

    ax.pie(
        language_counts,
        labels=language_counts.index,
        autopct="%1.1f%%"
    )

    ax.set_title("Programming Language Distribution")

    plt.tight_layout()

    return fig


def top_repositories_chart(repositories):
    """
    Create a bar chart of top 10 repositories by stars.
    """

    repo_data = []

    for repo in repositories:
        repo_data.append({
            "name": repo["name"],
            "stars": repo["stargazers_count"]
        })

    df = pd.DataFrame(repo_data)

    if df.empty:
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.text(
            0.5,
            0.5,
            "No Repository Data Available",
            ha="center",
            va="center",
            fontsize=12
        )
        return fig

    df = df.sort_values(
        by="stars",
        ascending=False
    ).head(10)

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.bar(
        df["name"],
        df["stars"]
    )

    ax.set_title("Top 10 Repositories by Stars")
    ax.set_xlabel("Repository")
    ax.set_ylabel("Stars")

    ax.tick_params(
        axis="x",
        rotation=45
    )

    plt.tight_layout()

    return fig


def repository_timeline_chart(repositories):
    """
    Create a timeline showing repository creation trend.
    """

    dates = []

    for repo in repositories:
        dates.append(repo["created_at"][:10])

    if not dates:
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.text(
            0.5,
            0.5,
            "No Timeline Data Available",
            ha="center",
            va="center",
            fontsize=12
        )
        return fig

    df = pd.DataFrame({
        "date": dates
    })

    df["date"] = pd.to_datetime(df["date"])

    timeline = (
        df.groupby(df["date"].dt.year)
        .size()
        .reset_index(name="count")
    )

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.plot(
        timeline["date"],
        timeline["count"],
        marker="o"
    )

    ax.set_title("Repository Creation Timeline")
    ax.set_xlabel("Year")
    ax.set_ylabel("Repositories Created")

    plt.tight_layout()

    return fig