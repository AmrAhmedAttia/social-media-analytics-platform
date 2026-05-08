class AppConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(AppConfig, cls).__new__(cls)

            cls._instance.app_name = "Social Media Analytics Platform"
            cls._instance.secret_key = "social_media_secret_key"
            cls._instance.debug_mode = True

        return cls._instance