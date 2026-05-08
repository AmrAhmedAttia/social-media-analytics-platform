class Platform:
    def __init__(self, name, category):
        self.name = name
        self.category = category


class PlatformFactory:
    _platforms = {}

    @classmethod
    def get_platform(cls, name):
        if name not in cls._platforms:
            if name == "Facebook":
                cls._platforms[name] = Platform("Facebook", "Social Network")

            elif name == "Instagram":
                cls._platforms[name] = Platform("Instagram", "Photo Sharing")

            elif name == "Twitter":
                cls._platforms[name] = Platform("Twitter", "Microblogging")

            elif name == "TikTok":
                cls._platforms[name] = Platform("TikTok", "Video Sharing")

            else:
                cls._platforms[name] = Platform(name, "Unknown")

        return cls._platforms[name]