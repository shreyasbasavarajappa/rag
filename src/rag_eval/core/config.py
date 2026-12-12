from pathlib import Path

from pydantic_settings import (
    BaseSettings,
    PydanticBaseSettingsSource,
    SettingsConfigDict,
    YamlConfigSettingsSource,
)

SETTINGS_YAML_PATH = Path(__file__).parent.parent.parent.parent / "config" / "settings.yaml"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(yaml_file=SETTINGS_YAML_PATH, env_file=".env")

    app_name: str
    opensearch_host: str
    opensearch_port: int
    embedding_model: str
    embedding_dims: int
    answer_model: str
    gemini_api_key: str

    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls: type[BaseSettings],
        init_settings: PydanticBaseSettingsSource,
        env_settings: PydanticBaseSettingsSource,
        dotenv_settings: PydanticBaseSettingsSource,
        file_secret_settings: PydanticBaseSettingsSource,
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        return (
            init_settings,
            env_settings,
            dotenv_settings,
            YamlConfigSettingsSource(settings_cls),
            file_secret_settings,
        )


def get_settings() -> Settings:
    return Settings()
