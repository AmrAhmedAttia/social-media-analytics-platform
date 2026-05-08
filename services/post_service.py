from patterns.observer import PostSubject, LoggerObserver, AnalyticsObserver
from patterns.flyweight import PlatformFactory


posts = []


post_subject = PostSubject()

post_subject.add_observer(LoggerObserver())
post_subject.add_observer(AnalyticsObserver())


class PostService:
    def get_all_posts(self):
        return posts


    def get_user_posts(self, username):
        user_posts = []

        for post in posts:
            if post["username"] == username:
                user_posts.append(post)

        return user_posts


    def create_post(self, username, platform, content, likes, comments, shares):
        platform_object = PlatformFactory.get_platform(platform)

        post = {
            "id": len(posts) + 1,
            "username": username,
            "platform": platform_object.name,
            "platform_category": platform_object.category,
            "content": content,
            "likes": int(likes),
            "comments": int(comments),
            "shares": int(shares)
        }

        posts.append(post)

        post_subject.notify_observers(
            f"New post added on {platform_object.name} by {username}"
        )

        return post


    def delete_post(self, post_id, username):
        for post in posts:
            if post["id"] == post_id and post["username"] == username:
                posts.remove(post)

                post_subject.notify_observers(
                    f"Post {post_id} deleted by {username}"
                )

                return True

        return False