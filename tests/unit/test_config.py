from dynamic_mcp_platform.core.config import Settings


def test_default_settings_are_valid() -> None:
    settings = Settings(_env_file=None)

    assert settings.api_port == 8000
    assert settings.agent_max_steps == 8
    assert settings.env == "local"
