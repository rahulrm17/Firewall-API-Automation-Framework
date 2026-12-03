
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def api_request():

    with sync_playwright() as p:

        request = p.request.new_context(
            base_url="http://127.0.0.1:5000",
            extra_http_headers={
                "X-PAN-KEY": "dummy123"
            }
        )

        yield request

        request.dispose()
