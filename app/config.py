import os

from dynaconf import Dynaconf

settings = Dynaconf(
    settings_files=["settings.toml"],
    environments=True,
    load_dotenv=True,
    default_env="default",
    dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"),
    # envvar_prefix="DYNACONF",
)

# Seems Dynaconf lazy-loads dotenv file?
# So we call "a" setting here to ensure that the .env settings are loaded at the start of the application.
settings.PROJECT_NAME