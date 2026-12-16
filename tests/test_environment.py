
import os
from utils.config import BASE_URL


def test_environment_configuration():
    required = [
        "SUPABASE_URL",
        "SUPABASE_ANON_KEY",
        "TEST_EMAIL",
        "TEST_PASSWORD",
    ]

    missing = [
        name for name in required
        if not os.getenv(name)
    ]

    assert not missing, (
        f"Missing environment variables: {missing}"
    )

    assert BASE_URL, "BASE_URL is missing"

    print("Environment configuration validated successfully")
