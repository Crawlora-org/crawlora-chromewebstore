"""Typed Chrome Web Store client for the Crawlora hosted API."""

from .platform import ChromeWebStoreClient, AsyncChromeWebStoreClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = ChromeWebStoreClient
AsyncClient = AsyncChromeWebStoreClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Chrome Web Store'
PLATFORM = 'chromewebstore'
CONTRACT_REVISION = 'sha256:5eb1cc2cb26d474f663129335c3723f8077bd388fa868f2cb960171569380ed5'

__all__ = [
    "ChromeWebStoreClient", "AsyncChromeWebStoreClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
