import os

from crawlora_chromewebstore import ChromeWebStoreClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ChromeWebStoreClient(api_key=api_key) as client:
    search = client.search(term='notion', num=5)
    print('search', search)
    reviews = client.reviews(id='cjpalhdlnbpafiamejdnhcphjbkeiagm')
    print('reviews', reviews)
