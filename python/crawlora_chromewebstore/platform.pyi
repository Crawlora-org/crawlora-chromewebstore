from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelChromewebstoreSuggestResponseDoc = TypedDict('ModelChromewebstoreSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[ModelChromewebstoreSuggestion]],
    'msg': NotRequired[str],
}, total=False)

ModelChromewebstoreSuggestion = TypedDict('ModelChromewebstoreSuggestion', {
    'term': NotRequired[str],
}, total=False)

ModelChromewebstoreSimilarResponseDoc = TypedDict('ModelChromewebstoreSimilarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChromewebstoreSimilarResult],
    'msg': NotRequired[str],
}, total=False)

ModelChromewebstoreSimilarResult = TypedDict('ModelChromewebstoreSimilarResult', {
    'count': NotRequired[int],
    'id': NotRequired[str],
    'results': NotRequired[list[ModelChromewebstoreCard]],
}, total=False)

ModelChromewebstoreCard = TypedDict('ModelChromewebstoreCard', {
    'category': NotRequired[str],
    'category_id': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'icon': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'publisher': NotRequired[str],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'summary': NotRequired[str],
    'tile_image': NotRequired[str],
    'url': NotRequired[str],
    'users': NotRequired[int],
}, total=False)

ModelChromewebstoreSearchResponseDoc = TypedDict('ModelChromewebstoreSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChromewebstoreSearchResult],
    'msg': NotRequired[str],
}, total=False)

ModelChromewebstoreSearchResult = TypedDict('ModelChromewebstoreSearchResult', {
    'count': NotRequired[int],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelChromewebstoreCard]],
}, total=False)

ModelChromewebstoreReviewsResponseDoc = TypedDict('ModelChromewebstoreReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChromewebstoreReviewsResult],
    'msg': NotRequired[str],
}, total=False)

ModelChromewebstoreReviewsResult = TypedDict('ModelChromewebstoreReviewsResult', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'reviews': NotRequired[list[ModelChromewebstoreReview]],
    'total': NotRequired[int],
}, total=False)

ModelChromewebstoreReview = TypedDict('ModelChromewebstoreReview', {
    'author': NotRequired[str],
    'avatar': NotRequired[str],
    'edited': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'helpful': NotRequired[int],
    'id': NotRequired[str],
    'language': NotRequired[str],
    'posted': NotRequired[str],
    'posted_unix': NotRequired[int],
    'rating': NotRequired[int],
    'text': NotRequired[str],
    'version': NotRequired[str],
}, total=False)

ModelChromewebstorePrivacyResponseDoc = TypedDict('ModelChromewebstorePrivacyResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChromewebstorePrivacy],
    'msg': NotRequired[str],
}, total=False)

ModelChromewebstorePrivacy = TypedDict('ModelChromewebstorePrivacy', {
    'collects_data': NotRequired[bool],
    'data_collected': NotRequired[list[str]],
    'declarations': NotRequired[list[str]],
    'disclosure': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'privacy_policy': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelChromewebstorePermissionsResponseDoc = TypedDict('ModelChromewebstorePermissionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChromewebstorePermissions],
    'msg': NotRequired[str],
}, total=False)

ModelChromewebstorePermissions = TypedDict('ModelChromewebstorePermissions', {
    'host_permissions': NotRequired[list[str]],
    'id': NotRequired[str],
    'item_type': NotRequired[str],
    'manifest_version': NotRequired[int],
    'min_browser_version': NotRequired[str],
    'name': NotRequired[str],
    'optional_host_permissions': NotRequired[list[str]],
    'optional_permissions': NotRequired[list[str]],
    'permissions': NotRequired[list[str]],
    'url': NotRequired[str],
}, total=False)

ModelChromewebstoreItemResponseDoc = TypedDict('ModelChromewebstoreItemResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChromewebstoreItem],
    'msg': NotRequired[str],
}, total=False)

ModelChromewebstoreItem = TypedDict('ModelChromewebstoreItem', {
    'category': NotRequired[str],
    'category_id': NotRequired[int],
    'description': NotRequired[str],
    'developer': NotRequired[str],
    'developer_email': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'header_image': NotRequired[str],
    'icon': NotRequired[str],
    'id': NotRequired[str],
    'language_codes': NotRequired[list[str]],
    'languages': NotRequired[list[str]],
    'min_browser_version': NotRequired[str],
    'name': NotRequired[str],
    'privacy_policy': NotRequired[str],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'screenshots': NotRequired[list[str]],
    'size': NotRequired[str],
    'summary': NotRequired[str],
    'support_url': NotRequired[str],
    'tile_image': NotRequired[str],
    'updated': NotRequired[str],
    'updated_unix': NotRequired[int],
    'url': NotRequired[str],
    'users': NotRequired[int],
    'version': NotRequired[str],
}, total=False)

ModelChromewebstoreDeveloperResponseDoc = TypedDict('ModelChromewebstoreDeveloperResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChromewebstoreDeveloper],
    'msg': NotRequired[str],
}, total=False)

ModelChromewebstoreDeveloper = TypedDict('ModelChromewebstoreDeveloper', {
    'address': NotRequired[str],
    'count': NotRequired[int],
    'duns': NotRequired[str],
    'email': NotRequired[str],
    'id': NotRequired[str],
    'is_trader': NotRequired[bool],
    'items': NotRequired[list[ModelChromewebstoreCard]],
    'legal_name': NotRequired[str],
    'name': NotRequired[str],
    'phone': NotRequired[str],
    'url': NotRequired[str],
    'website': NotRequired[str],
}, total=False)

ModelChromewebstoreListResponseDoc = TypedDict('ModelChromewebstoreListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChromewebstoreListResult],
    'msg': NotRequired[str],
}, total=False)

ModelChromewebstoreListResult = TypedDict('ModelChromewebstoreListResult', {
    'count': NotRequired[int],
    'kind': NotRequired[str],
    'results': NotRequired[list[ModelChromewebstoreCard]],
    'value': NotRequired[str],
}, total=False)

ModelChromewebstoreCategoriesResponseDoc = TypedDict('ModelChromewebstoreCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChromewebstoreCategoriesResult],
    'msg': NotRequired[str],
}, total=False)

ModelChromewebstoreCategoriesResult = TypedDict('ModelChromewebstoreCategoriesResult', {
    'categories': NotRequired[list[ModelChromewebstoreCategoryGroup]],
    'charts': NotRequired[list[str]],
    'collections': NotRequired[list[str]],
}, total=False)

ModelChromewebstoreCategoryGroup = TypedDict('ModelChromewebstoreCategoryGroup', {
    'group': NotRequired[str],
    'subcategories': NotRequired[list[str]],
}, total=False)

ChromewebstoreCategoriesResponse = ModelChromewebstoreCategoriesResponseDoc
ChromewebstoreCategoriesParams = TypedDict('ChromewebstoreCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

ChromewebstoreCategoryResponse = ModelChromewebstoreListResponseDoc
ChromewebstoreCategoryParams = TypedDict('ChromewebstoreCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreChartsResponse = ModelChromewebstoreListResponseDoc
ChromewebstoreChartsParams = TypedDict('ChromewebstoreChartsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chart': NotRequired[Literal['trending', 'popular', 'notable']],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreCollectionResponse = ModelChromewebstoreListResponseDoc
ChromewebstoreCollectionParams = TypedDict('ChromewebstoreCollectionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'collection': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreDeveloperResponse = ModelChromewebstoreDeveloperResponseDoc
ChromewebstoreDeveloperParams = TypedDict('ChromewebstoreDeveloperParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreItemResponse = ModelChromewebstoreItemResponseDoc
ChromewebstoreItemParams = TypedDict('ChromewebstoreItemParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstorePermissionsResponse = ModelChromewebstorePermissionsResponseDoc
ChromewebstorePermissionsParams = TypedDict('ChromewebstorePermissionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstorePrivacyResponse = ModelChromewebstorePrivacyResponseDoc
ChromewebstorePrivacyParams = TypedDict('ChromewebstorePrivacyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreReviewsResponse = ModelChromewebstoreReviewsResponseDoc
ChromewebstoreReviewsParams = TypedDict('ChromewebstoreReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'num': NotRequired[int],
    'sort': NotRequired[Literal['recent', 'helpful']],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreSearchResponse = ModelChromewebstoreSearchResponseDoc
ChromewebstoreSearchParams = TypedDict('ChromewebstoreSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'term': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreSimilarResponse = ModelChromewebstoreSimilarResponseDoc
ChromewebstoreSimilarParams = TypedDict('ChromewebstoreSimilarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreSuggestResponse = ModelChromewebstoreSuggestResponseDoc
ChromewebstoreSuggestParams = TypedDict('ChromewebstoreSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'term': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

class ChromewebstoreGroup:
    @overload
    def categories(self, **params: Unpack[ChromewebstoreCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[ChromewebstoreCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[ChromewebstoreCategoriesDefaultParams]) -> ChromewebstoreCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[ChromewebstoreCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[ChromewebstoreCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[ChromewebstoreCategoryDefaultParams]) -> ChromewebstoreCategoryResponse: ...
    @overload
    def charts(self, **params: Unpack[ChromewebstoreChartsStreamParams]) -> BinaryIO: ...
    @overload
    def charts(self, **params: Unpack[ChromewebstoreChartsTextResponseParams]) -> str: ...
    @overload
    def charts(self, **params: Unpack[ChromewebstoreChartsDefaultParams]) -> ChromewebstoreChartsResponse: ...
    @overload
    def collection(self, **params: Unpack[ChromewebstoreCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[ChromewebstoreCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[ChromewebstoreCollectionDefaultParams]) -> ChromewebstoreCollectionResponse: ...
    @overload
    def developer(self, **params: Unpack[ChromewebstoreDeveloperStreamParams]) -> BinaryIO: ...
    @overload
    def developer(self, **params: Unpack[ChromewebstoreDeveloperTextResponseParams]) -> str: ...
    @overload
    def developer(self, **params: Unpack[ChromewebstoreDeveloperDefaultParams]) -> ChromewebstoreDeveloperResponse: ...
    @overload
    def item(self, **params: Unpack[ChromewebstoreItemStreamParams]) -> BinaryIO: ...
    @overload
    def item(self, **params: Unpack[ChromewebstoreItemTextResponseParams]) -> str: ...
    @overload
    def item(self, **params: Unpack[ChromewebstoreItemDefaultParams]) -> ChromewebstoreItemResponse: ...
    @overload
    def permissions(self, **params: Unpack[ChromewebstorePermissionsStreamParams]) -> BinaryIO: ...
    @overload
    def permissions(self, **params: Unpack[ChromewebstorePermissionsTextResponseParams]) -> str: ...
    @overload
    def permissions(self, **params: Unpack[ChromewebstorePermissionsDefaultParams]) -> ChromewebstorePermissionsResponse: ...
    @overload
    def privacy(self, **params: Unpack[ChromewebstorePrivacyStreamParams]) -> BinaryIO: ...
    @overload
    def privacy(self, **params: Unpack[ChromewebstorePrivacyTextResponseParams]) -> str: ...
    @overload
    def privacy(self, **params: Unpack[ChromewebstorePrivacyDefaultParams]) -> ChromewebstorePrivacyResponse: ...
    @overload
    def reviews(self, **params: Unpack[ChromewebstoreReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[ChromewebstoreReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[ChromewebstoreReviewsDefaultParams]) -> ChromewebstoreReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[ChromewebstoreSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ChromewebstoreSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ChromewebstoreSearchDefaultParams]) -> ChromewebstoreSearchResponse: ...
    @overload
    def similar(self, **params: Unpack[ChromewebstoreSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def similar(self, **params: Unpack[ChromewebstoreSimilarTextResponseParams]) -> str: ...
    @overload
    def similar(self, **params: Unpack[ChromewebstoreSimilarDefaultParams]) -> ChromewebstoreSimilarResponse: ...
    @overload
    def suggest(self, **params: Unpack[ChromewebstoreSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[ChromewebstoreSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[ChromewebstoreSuggestDefaultParams]) -> ChromewebstoreSuggestResponse: ...

OperationId = Literal[
    'chromewebstore-categories',
    'chromewebstore-category',
    'chromewebstore-charts',
    'chromewebstore-collection',
    'chromewebstore-developer',
    'chromewebstore-item',
    'chromewebstore-permissions',
    'chromewebstore-privacy',
    'chromewebstore-reviews',
    'chromewebstore-search',
    'chromewebstore-similar',
    'chromewebstore-suggest',
]

class CrawloraClient:
    chromewebstore: ChromewebstoreGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chromewebstore-categories'],
        params: ChromewebstoreCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chromewebstore-category'],
        params: ChromewebstoreCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chromewebstore-charts'],
        params: ChromewebstoreChartsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreChartsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chromewebstore-collection'],
        params: ChromewebstoreCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreCollectionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chromewebstore-developer'],
        params: ChromewebstoreDeveloperParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreDeveloperResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chromewebstore-item'],
        params: ChromewebstoreItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreItemResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chromewebstore-permissions'],
        params: ChromewebstorePermissionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstorePermissionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chromewebstore-privacy'],
        params: ChromewebstorePrivacyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstorePrivacyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chromewebstore-reviews'],
        params: ChromewebstoreReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chromewebstore-search'],
        params: ChromewebstoreSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chromewebstore-similar'],
        params: ChromewebstoreSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreSimilarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chromewebstore-suggest'],
        params: ChromewebstoreSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['chromewebstore-categories'],
        params: ChromewebstoreCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chromewebstore-category'],
        params: ChromewebstoreCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chromewebstore-charts'],
        params: ChromewebstoreChartsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreChartsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chromewebstore-collection'],
        params: ChromewebstoreCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreCollectionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chromewebstore-developer'],
        params: ChromewebstoreDeveloperParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreDeveloperResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chromewebstore-item'],
        params: ChromewebstoreItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreItemResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chromewebstore-permissions'],
        params: ChromewebstorePermissionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstorePermissionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chromewebstore-privacy'],
        params: ChromewebstorePrivacyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstorePrivacyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chromewebstore-reviews'],
        params: ChromewebstoreReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chromewebstore-search'],
        params: ChromewebstoreSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chromewebstore-similar'],
        params: ChromewebstoreSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreSimilarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chromewebstore-suggest'],
        params: ChromewebstoreSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChromewebstoreSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class ChromeWebStoreClient(CrawloraClient):
    def __enter__(self) -> ChromeWebStoreClient: ...
    @overload
    def categories(self, **params: Unpack[ChromewebstoreCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[ChromewebstoreCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[ChromewebstoreCategoriesDefaultParams]) -> ChromewebstoreCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[ChromewebstoreCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[ChromewebstoreCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[ChromewebstoreCategoryDefaultParams]) -> ChromewebstoreCategoryResponse: ...
    @overload
    def charts(self, **params: Unpack[ChromewebstoreChartsStreamParams]) -> BinaryIO: ...
    @overload
    def charts(self, **params: Unpack[ChromewebstoreChartsTextResponseParams]) -> str: ...
    @overload
    def charts(self, **params: Unpack[ChromewebstoreChartsDefaultParams]) -> ChromewebstoreChartsResponse: ...
    @overload
    def collection(self, **params: Unpack[ChromewebstoreCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[ChromewebstoreCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[ChromewebstoreCollectionDefaultParams]) -> ChromewebstoreCollectionResponse: ...
    @overload
    def developer(self, **params: Unpack[ChromewebstoreDeveloperStreamParams]) -> BinaryIO: ...
    @overload
    def developer(self, **params: Unpack[ChromewebstoreDeveloperTextResponseParams]) -> str: ...
    @overload
    def developer(self, **params: Unpack[ChromewebstoreDeveloperDefaultParams]) -> ChromewebstoreDeveloperResponse: ...
    @overload
    def item(self, **params: Unpack[ChromewebstoreItemStreamParams]) -> BinaryIO: ...
    @overload
    def item(self, **params: Unpack[ChromewebstoreItemTextResponseParams]) -> str: ...
    @overload
    def item(self, **params: Unpack[ChromewebstoreItemDefaultParams]) -> ChromewebstoreItemResponse: ...
    @overload
    def permissions(self, **params: Unpack[ChromewebstorePermissionsStreamParams]) -> BinaryIO: ...
    @overload
    def permissions(self, **params: Unpack[ChromewebstorePermissionsTextResponseParams]) -> str: ...
    @overload
    def permissions(self, **params: Unpack[ChromewebstorePermissionsDefaultParams]) -> ChromewebstorePermissionsResponse: ...
    @overload
    def privacy(self, **params: Unpack[ChromewebstorePrivacyStreamParams]) -> BinaryIO: ...
    @overload
    def privacy(self, **params: Unpack[ChromewebstorePrivacyTextResponseParams]) -> str: ...
    @overload
    def privacy(self, **params: Unpack[ChromewebstorePrivacyDefaultParams]) -> ChromewebstorePrivacyResponse: ...
    @overload
    def reviews(self, **params: Unpack[ChromewebstoreReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[ChromewebstoreReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[ChromewebstoreReviewsDefaultParams]) -> ChromewebstoreReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[ChromewebstoreSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ChromewebstoreSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ChromewebstoreSearchDefaultParams]) -> ChromewebstoreSearchResponse: ...
    @overload
    def similar(self, **params: Unpack[ChromewebstoreSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def similar(self, **params: Unpack[ChromewebstoreSimilarTextResponseParams]) -> str: ...
    @overload
    def similar(self, **params: Unpack[ChromewebstoreSimilarDefaultParams]) -> ChromewebstoreSimilarResponse: ...
    @overload
    def suggest(self, **params: Unpack[ChromewebstoreSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[ChromewebstoreSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[ChromewebstoreSuggestDefaultParams]) -> ChromewebstoreSuggestResponse: ...

class AsyncChromeWebStoreClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncChromeWebStoreClient: ...
    chromewebstore: _AsyncChromewebstoreGroup
    @overload
    async def categories(self, **params: Unpack[ChromewebstoreCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[ChromewebstoreCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[ChromewebstoreCategoriesDefaultParams]) -> ChromewebstoreCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[ChromewebstoreCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[ChromewebstoreCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[ChromewebstoreCategoryDefaultParams]) -> ChromewebstoreCategoryResponse: ...
    @overload
    async def charts(self, **params: Unpack[ChromewebstoreChartsStreamParams]) -> BinaryIO: ...
    @overload
    async def charts(self, **params: Unpack[ChromewebstoreChartsTextResponseParams]) -> str: ...
    @overload
    async def charts(self, **params: Unpack[ChromewebstoreChartsDefaultParams]) -> ChromewebstoreChartsResponse: ...
    @overload
    async def collection(self, **params: Unpack[ChromewebstoreCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[ChromewebstoreCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[ChromewebstoreCollectionDefaultParams]) -> ChromewebstoreCollectionResponse: ...
    @overload
    async def developer(self, **params: Unpack[ChromewebstoreDeveloperStreamParams]) -> BinaryIO: ...
    @overload
    async def developer(self, **params: Unpack[ChromewebstoreDeveloperTextResponseParams]) -> str: ...
    @overload
    async def developer(self, **params: Unpack[ChromewebstoreDeveloperDefaultParams]) -> ChromewebstoreDeveloperResponse: ...
    @overload
    async def item(self, **params: Unpack[ChromewebstoreItemStreamParams]) -> BinaryIO: ...
    @overload
    async def item(self, **params: Unpack[ChromewebstoreItemTextResponseParams]) -> str: ...
    @overload
    async def item(self, **params: Unpack[ChromewebstoreItemDefaultParams]) -> ChromewebstoreItemResponse: ...
    @overload
    async def permissions(self, **params: Unpack[ChromewebstorePermissionsStreamParams]) -> BinaryIO: ...
    @overload
    async def permissions(self, **params: Unpack[ChromewebstorePermissionsTextResponseParams]) -> str: ...
    @overload
    async def permissions(self, **params: Unpack[ChromewebstorePermissionsDefaultParams]) -> ChromewebstorePermissionsResponse: ...
    @overload
    async def privacy(self, **params: Unpack[ChromewebstorePrivacyStreamParams]) -> BinaryIO: ...
    @overload
    async def privacy(self, **params: Unpack[ChromewebstorePrivacyTextResponseParams]) -> str: ...
    @overload
    async def privacy(self, **params: Unpack[ChromewebstorePrivacyDefaultParams]) -> ChromewebstorePrivacyResponse: ...
    @overload
    async def reviews(self, **params: Unpack[ChromewebstoreReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[ChromewebstoreReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[ChromewebstoreReviewsDefaultParams]) -> ChromewebstoreReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[ChromewebstoreSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ChromewebstoreSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ChromewebstoreSearchDefaultParams]) -> ChromewebstoreSearchResponse: ...
    @overload
    async def similar(self, **params: Unpack[ChromewebstoreSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def similar(self, **params: Unpack[ChromewebstoreSimilarTextResponseParams]) -> str: ...
    @overload
    async def similar(self, **params: Unpack[ChromewebstoreSimilarDefaultParams]) -> ChromewebstoreSimilarResponse: ...
    @overload
    async def suggest(self, **params: Unpack[ChromewebstoreSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[ChromewebstoreSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[ChromewebstoreSuggestDefaultParams]) -> ChromewebstoreSuggestResponse: ...

class _AsyncChromewebstoreGroup:
    @overload
    async def categories(self, **params: Unpack[ChromewebstoreCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[ChromewebstoreCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[ChromewebstoreCategoriesDefaultParams]) -> ChromewebstoreCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[ChromewebstoreCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[ChromewebstoreCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[ChromewebstoreCategoryDefaultParams]) -> ChromewebstoreCategoryResponse: ...
    @overload
    async def charts(self, **params: Unpack[ChromewebstoreChartsStreamParams]) -> BinaryIO: ...
    @overload
    async def charts(self, **params: Unpack[ChromewebstoreChartsTextResponseParams]) -> str: ...
    @overload
    async def charts(self, **params: Unpack[ChromewebstoreChartsDefaultParams]) -> ChromewebstoreChartsResponse: ...
    @overload
    async def collection(self, **params: Unpack[ChromewebstoreCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[ChromewebstoreCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[ChromewebstoreCollectionDefaultParams]) -> ChromewebstoreCollectionResponse: ...
    @overload
    async def developer(self, **params: Unpack[ChromewebstoreDeveloperStreamParams]) -> BinaryIO: ...
    @overload
    async def developer(self, **params: Unpack[ChromewebstoreDeveloperTextResponseParams]) -> str: ...
    @overload
    async def developer(self, **params: Unpack[ChromewebstoreDeveloperDefaultParams]) -> ChromewebstoreDeveloperResponse: ...
    @overload
    async def item(self, **params: Unpack[ChromewebstoreItemStreamParams]) -> BinaryIO: ...
    @overload
    async def item(self, **params: Unpack[ChromewebstoreItemTextResponseParams]) -> str: ...
    @overload
    async def item(self, **params: Unpack[ChromewebstoreItemDefaultParams]) -> ChromewebstoreItemResponse: ...
    @overload
    async def permissions(self, **params: Unpack[ChromewebstorePermissionsStreamParams]) -> BinaryIO: ...
    @overload
    async def permissions(self, **params: Unpack[ChromewebstorePermissionsTextResponseParams]) -> str: ...
    @overload
    async def permissions(self, **params: Unpack[ChromewebstorePermissionsDefaultParams]) -> ChromewebstorePermissionsResponse: ...
    @overload
    async def privacy(self, **params: Unpack[ChromewebstorePrivacyStreamParams]) -> BinaryIO: ...
    @overload
    async def privacy(self, **params: Unpack[ChromewebstorePrivacyTextResponseParams]) -> str: ...
    @overload
    async def privacy(self, **params: Unpack[ChromewebstorePrivacyDefaultParams]) -> ChromewebstorePrivacyResponse: ...
    @overload
    async def reviews(self, **params: Unpack[ChromewebstoreReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[ChromewebstoreReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[ChromewebstoreReviewsDefaultParams]) -> ChromewebstoreReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[ChromewebstoreSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ChromewebstoreSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ChromewebstoreSearchDefaultParams]) -> ChromewebstoreSearchResponse: ...
    @overload
    async def similar(self, **params: Unpack[ChromewebstoreSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def similar(self, **params: Unpack[ChromewebstoreSimilarTextResponseParams]) -> str: ...
    @overload
    async def similar(self, **params: Unpack[ChromewebstoreSimilarDefaultParams]) -> ChromewebstoreSimilarResponse: ...
    @overload
    async def suggest(self, **params: Unpack[ChromewebstoreSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[ChromewebstoreSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[ChromewebstoreSuggestDefaultParams]) -> ChromewebstoreSuggestResponse: ...

ChromewebstoreCategoriesDefaultParams = TypedDict('ChromewebstoreCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

ChromewebstoreCategoriesTextResponseParams = TypedDict('ChromewebstoreCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

ChromewebstoreCategoriesStreamParams = TypedDict('ChromewebstoreCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

ChromewebstoreCategoryDefaultParams = TypedDict('ChromewebstoreCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreCategoryTextResponseParams = TypedDict('ChromewebstoreCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreCategoryStreamParams = TypedDict('ChromewebstoreCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreChartsDefaultParams = TypedDict('ChromewebstoreChartsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chart': NotRequired[Literal['trending', 'popular', 'notable']],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreChartsTextResponseParams = TypedDict('ChromewebstoreChartsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chart': NotRequired[Literal['trending', 'popular', 'notable']],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreChartsStreamParams = TypedDict('ChromewebstoreChartsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chart': NotRequired[Literal['trending', 'popular', 'notable']],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreCollectionDefaultParams = TypedDict('ChromewebstoreCollectionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'collection': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreCollectionTextResponseParams = TypedDict('ChromewebstoreCollectionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'collection': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreCollectionStreamParams = TypedDict('ChromewebstoreCollectionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'collection': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreDeveloperDefaultParams = TypedDict('ChromewebstoreDeveloperDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreDeveloperTextResponseParams = TypedDict('ChromewebstoreDeveloperTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreDeveloperStreamParams = TypedDict('ChromewebstoreDeveloperStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreItemDefaultParams = TypedDict('ChromewebstoreItemDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreItemTextResponseParams = TypedDict('ChromewebstoreItemTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreItemStreamParams = TypedDict('ChromewebstoreItemStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstorePermissionsDefaultParams = TypedDict('ChromewebstorePermissionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstorePermissionsTextResponseParams = TypedDict('ChromewebstorePermissionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstorePermissionsStreamParams = TypedDict('ChromewebstorePermissionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstorePrivacyDefaultParams = TypedDict('ChromewebstorePrivacyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstorePrivacyTextResponseParams = TypedDict('ChromewebstorePrivacyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstorePrivacyStreamParams = TypedDict('ChromewebstorePrivacyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreReviewsDefaultParams = TypedDict('ChromewebstoreReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'num': NotRequired[int],
    'sort': NotRequired[Literal['recent', 'helpful']],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreReviewsTextResponseParams = TypedDict('ChromewebstoreReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'num': NotRequired[int],
    'sort': NotRequired[Literal['recent', 'helpful']],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreReviewsStreamParams = TypedDict('ChromewebstoreReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'num': NotRequired[int],
    'sort': NotRequired[Literal['recent', 'helpful']],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreSearchDefaultParams = TypedDict('ChromewebstoreSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'term': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreSearchTextResponseParams = TypedDict('ChromewebstoreSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'term': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreSearchStreamParams = TypedDict('ChromewebstoreSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'term': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreSimilarDefaultParams = TypedDict('ChromewebstoreSimilarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreSimilarTextResponseParams = TypedDict('ChromewebstoreSimilarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreSimilarStreamParams = TypedDict('ChromewebstoreSimilarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreSuggestDefaultParams = TypedDict('ChromewebstoreSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'term': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreSuggestTextResponseParams = TypedDict('ChromewebstoreSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'term': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ChromewebstoreSuggestStreamParams = TypedDict('ChromewebstoreSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'term': Required[str],
    'num': NotRequired[int],
    'country': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)
