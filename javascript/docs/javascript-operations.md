# Crawlora Chrome Web Store JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `12`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| chromewebstore | `chromewebstore.categories` | `chromewebstore-categories` | `GET /chromewebstore/categories` | none | `ApiKeyAuth` | `ChromewebstoreCategoriesResponse` |  |
| chromewebstore | `chromewebstore.category` | `chromewebstore-category` | `GET /chromewebstore/category` | `category` (query string required)<br>`num` (query number)<br>`country` (query string)<br>`lang` (query string) | `ApiKeyAuth` | `ChromewebstoreCategoryResponse` |  |
| chromewebstore | `chromewebstore.charts` | `chromewebstore-charts` | `GET /chromewebstore/charts` | `chart` (query "trending" \| "popular" \| "notable")<br>`num` (query number)<br>`country` (query string)<br>`lang` (query string) | `ApiKeyAuth` | `ChromewebstoreChartsResponse` |  |
| chromewebstore | `chromewebstore.collection` | `chromewebstore-collection` | `GET /chromewebstore/collection` | `collection` (query string required)<br>`num` (query number)<br>`country` (query string)<br>`lang` (query string) | `ApiKeyAuth` | `ChromewebstoreCollectionResponse` |  |
| chromewebstore | `chromewebstore.developer` | `chromewebstore-developer` | `GET /chromewebstore/developer` | `id` (query string required)<br>`num` (query number)<br>`country` (query string)<br>`lang` (query string) | `ApiKeyAuth` | `ChromewebstoreDeveloperResponse` |  |
| chromewebstore | `chromewebstore.item` | `chromewebstore-item` | `GET /chromewebstore/item` | `id` (query string required)<br>`country` (query string)<br>`lang` (query string) | `ApiKeyAuth` | `ChromewebstoreItemResponse` |  |
| chromewebstore | `chromewebstore.permissions` | `chromewebstore-permissions` | `GET /chromewebstore/permissions` | `id` (query string required)<br>`country` (query string)<br>`lang` (query string) | `ApiKeyAuth` | `ChromewebstorePermissionsResponse` |  |
| chromewebstore | `chromewebstore.privacy` | `chromewebstore-privacy` | `GET /chromewebstore/privacy` | `id` (query string required)<br>`country` (query string)<br>`lang` (query string) | `ApiKeyAuth` | `ChromewebstorePrivacyResponse` |  |
| chromewebstore | `chromewebstore.reviews` | `chromewebstore-reviews` | `GET /chromewebstore/reviews` | `id` (query string required)<br>`num` (query number)<br>`sort` (query "recent" \| "helpful")<br>`country` (query string)<br>`lang` (query string) | `ApiKeyAuth` | `ChromewebstoreReviewsResponse` |  |
| chromewebstore | `chromewebstore.search` | `chromewebstore-search` | `GET /chromewebstore/search` | `term` (query string required)<br>`num` (query number)<br>`country` (query string)<br>`lang` (query string) | `ApiKeyAuth` | `ChromewebstoreSearchResponse` |  |
| chromewebstore | `chromewebstore.similar` | `chromewebstore-similar` | `GET /chromewebstore/similar` | `id` (query string required)<br>`country` (query string)<br>`lang` (query string) | `ApiKeyAuth` | `ChromewebstoreSimilarResponse` |  |
| chromewebstore | `chromewebstore.suggest` | `chromewebstore-suggest` | `GET /chromewebstore/suggest` | `term` (query string required)<br>`num` (query number)<br>`country` (query string)<br>`lang` (query string) | `ApiKeyAuth` | `ChromewebstoreSuggestResponse` |  |
