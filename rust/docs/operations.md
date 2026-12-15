# Crawlora Chrome Web Store Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `12`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| chromewebstore | `chromewebstore.categories` | `chromewebstore-categories` | `GET /chromewebstore/categories` | none | `ApiKeyAuth` | `ChromewebstoreCategoriesResponse` |  |
| chromewebstore | `chromewebstore.category` | `chromewebstore-category` | `GET /chromewebstore/category` | `category` (query String required)<br>`num` (query i64)<br>`country` (query String)<br>`lang` (query String) | `ApiKeyAuth` | `ChromewebstoreCategoryResponse` |  |
| chromewebstore | `chromewebstore.charts` | `chromewebstore-charts` | `GET /chromewebstore/charts` | `chart` (query String enum{trending, popular, notable})<br>`num` (query i64)<br>`country` (query String)<br>`lang` (query String) | `ApiKeyAuth` | `ChromewebstoreChartsResponse` |  |
| chromewebstore | `chromewebstore.collection` | `chromewebstore-collection` | `GET /chromewebstore/collection` | `collection` (query String required)<br>`num` (query i64)<br>`country` (query String)<br>`lang` (query String) | `ApiKeyAuth` | `ChromewebstoreCollectionResponse` |  |
| chromewebstore | `chromewebstore.developer` | `chromewebstore-developer` | `GET /chromewebstore/developer` | `id` (query String required)<br>`num` (query i64)<br>`country` (query String)<br>`lang` (query String) | `ApiKeyAuth` | `ChromewebstoreDeveloperResponse` |  |
| chromewebstore | `chromewebstore.item` | `chromewebstore-item` | `GET /chromewebstore/item` | `id` (query String required)<br>`country` (query String)<br>`lang` (query String) | `ApiKeyAuth` | `ChromewebstoreItemResponse` |  |
| chromewebstore | `chromewebstore.permissions` | `chromewebstore-permissions` | `GET /chromewebstore/permissions` | `id` (query String required)<br>`country` (query String)<br>`lang` (query String) | `ApiKeyAuth` | `ChromewebstorePermissionsResponse` |  |
| chromewebstore | `chromewebstore.privacy` | `chromewebstore-privacy` | `GET /chromewebstore/privacy` | `id` (query String required)<br>`country` (query String)<br>`lang` (query String) | `ApiKeyAuth` | `ChromewebstorePrivacyResponse` |  |
| chromewebstore | `chromewebstore.reviews` | `chromewebstore-reviews` | `GET /chromewebstore/reviews` | `id` (query String required)<br>`num` (query i64)<br>`sort` (query String enum{recent, helpful})<br>`country` (query String)<br>`lang` (query String) | `ApiKeyAuth` | `ChromewebstoreReviewsResponse` |  |
| chromewebstore | `chromewebstore.search` | `chromewebstore-search` | `GET /chromewebstore/search` | `term` (query String required)<br>`num` (query i64)<br>`country` (query String)<br>`lang` (query String) | `ApiKeyAuth` | `ChromewebstoreSearchResponse` |  |
| chromewebstore | `chromewebstore.similar` | `chromewebstore-similar` | `GET /chromewebstore/similar` | `id` (query String required)<br>`country` (query String)<br>`lang` (query String) | `ApiKeyAuth` | `ChromewebstoreSimilarResponse` |  |
| chromewebstore | `chromewebstore.suggest` | `chromewebstore-suggest` | `GET /chromewebstore/suggest` | `term` (query String required)<br>`num` (query i64)<br>`country` (query String)<br>`lang` (query String) | `ApiKeyAuth` | `ChromewebstoreSuggestResponse` |  |
