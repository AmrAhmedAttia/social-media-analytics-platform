class Command:
    def execute(self):
        pass


class CreatePostCommand(Command):
    def __init__(self, post_service, username, platform, content, likes, comments, shares):
        self.post_service = post_service
        self.username = username
        self.platform = platform
        self.content = content
        self.likes = likes
        self.comments = comments
        self.shares = shares


    def execute(self):
        return self.post_service.create_post(
            self.username,
            self.platform,
            self.content,
            self.likes,
            self.comments,
            self.shares
        )


class DeletePostCommand(Command):
    def __init__(self, post_service, post_id, username):
        self.post_service = post_service
        self.post_id = post_id
        self.username = username


    def execute(self):
        return self.post_service.delete_post(
            self.post_id,
            self.username
        )