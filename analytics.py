from collections import Counter

def calculate_statistics(repositories):

    total_stars = 0
    total_forks = 0

    languages = []

    most_starred_repo = None
    max_stars = -1

    for repo in repositories:

        stars = repo["stargazers_count"]
        forks = repo["forks_count"]

        total_stars += stars
        total_forks += forks

        if repo["language"]:
            languages.append(repo["language"])

        if stars > max_stars:
            max_stars = stars
            most_starred_repo = repo["name"]

    average_stars = (
        total_stars / len(repositories)
        if repositories else 0
    )

    language_counter = Counter(languages)

    most_used_language = (
        language_counter.most_common(1)[0][0]
        if language_counter else "Unknown"
    )

    return {
        "total_repositories": len(repositories),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "average_stars": round(average_stars, 2),
        "most_used_language": most_used_language,
        "most_starred_repo": most_starred_repo
    }
def calculate_developer_score(profile, repositories):

    repos_score = min(len(repositories), 50) * 0.5

    followers_score = min(
        profile["followers"],
        100
    ) * 0.2

    total_stars = sum(
        repo["stargazers_count"]
        for repo in repositories
    )

    stars_score = min(
        total_stars,
        500
    ) * 0.05

    total_forks = sum(
        repo["forks_count"]
        for repo in repositories
    )

    forks_score = min(
        total_forks,
        200
    ) * 0.05

    score = (
        repos_score +
        followers_score +
        stars_score +
        forks_score
    )

    score = min(round(score), 100)

    return score
def get_developer_level(score):

    if score >= 80:
        return "🏆 Outstanding Developer"

    elif score >= 60:
        return "🚀 Strong Developer"

    elif score >= 40:
        return "📈 Growing Developer"

    return "🌱 Beginner"