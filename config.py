from environs import Env

from dataclasses import dataclass


__all__ = [
    "load_config",
    "Config",
    "BotSettings",
]


@dataclass
class BotSettings:
    token: str
    web_app_url: str
    subscription_url: str


@dataclass
class FrontendSettings:
    project_name: str


@dataclass
class Config:
    bot: BotSettings
    frontend: FrontendSettings


def load_config(file_path=None) -> Config:
    """
    Загружает конфигурацию из .env файла.
    """
    env = Env()
    env.read_env(file_path)

    return Config(
        bot=BotSettings(
            token=env("BOT_TOKEN"),
            web_app_url=env("BOT_WEB_APP_URL"),
            subscription_url=env("BOT_SUBSCRIPTION_URL"),
        ),
        frontend=FrontendSettings(
            project_name=env("FRONTEND_PROJECT_NAME"),
        ),
    )
