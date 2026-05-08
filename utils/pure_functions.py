def calculate_engagement(post):
    return post["likes"] + post["comments"] + post["shares"]


def calculate_total_engagement(posts):
    total = 0

    for post in posts:
        total += calculate_engagement(post)

    return total


def calculate_average_engagement(posts):
    if len(posts) == 0:
        return 0

    total = calculate_total_engagement(posts)

    return total / len(posts)


def find_best_post(posts):
    if len(posts) == 0:
        return None

    best_post = posts[0]
    best_engagement = calculate_engagement(best_post)

    for post in posts:
        engagement = calculate_engagement(post)

        if engagement > best_engagement:
            best_post = post
            best_engagement = engagement

    return best_post


def find_best_platform(posts):
    if len(posts) == 0:
        return "No data"

    platform_stats = {}

    for post in posts:
        platform = post["platform"]
        engagement = calculate_engagement(post)

        if platform not in platform_stats:
            platform_stats[platform] = 0

        platform_stats[platform] += engagement

    return max(platform_stats, key=platform_stats.get)