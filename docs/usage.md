# Chrome Web Store API endpoint reference and client usage

This reference lists all 12 public Chrome Web Store API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/chromewebstore`, `crawlora-chromewebstore`, and `crawlora-chromewebstore` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Chrome Web Store locally; Crawlora is independent from and not endorsed by Chrome Web Store or its owners.

The package tracks the public API contract revision `sha256:5eb1cc2cb26d474f663129335c3723f8077bd388fa868f2cb960171569380ed5` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `chromewebstore`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `categories` | `categories` | `chromewebstore.categories` | `GET /chromewebstore/categories` | — | List Chrome Web Store categories and collections |
| `category` | `category` | `chromewebstore.category` | `GET /chromewebstore/category` | `category` (query, required), `num` (query, optional), `country` (query, optional), `lang` (query, optional) | List items in a Chrome Web Store category |
| `charts` | `charts` | `chromewebstore.charts` | `GET /chromewebstore/charts` | `chart` (query, optional; values: `trending`, `popular`, `notable`), `num` (query, optional), `country` (query, optional), `lang` (query, optional) | List a Chrome Web Store top chart |
| `collection` | `collection` | `chromewebstore.collection` | `GET /chromewebstore/collection` | `collection` (query, required), `num` (query, optional), `country` (query, optional), `lang` (query, optional) | List items in a curated Chrome Web Store collection |
| `developer` | `developer` | `chromewebstore.developer` | `GET /chromewebstore/developer` | `id` (query, required), `num` (query, optional), `country` (query, optional), `lang` (query, optional) | Retrieve a Chrome Web Store publisher and their items |
| `item` | `item` | `chromewebstore.item` | `GET /chromewebstore/item` | `id` (query, required), `country` (query, optional), `lang` (query, optional) | Retrieve Chrome Web Store item details |
| `permissions` | `permissions` | `chromewebstore.permissions` | `GET /chromewebstore/permissions` | `id` (query, required), `country` (query, optional), `lang` (query, optional) | Retrieve a Chrome Web Store item's declared permissions |
| `privacy` | `privacy` | `chromewebstore.privacy` | `GET /chromewebstore/privacy` | `id` (query, required), `country` (query, optional), `lang` (query, optional) | Retrieve a Chrome Web Store item's privacy disclosures |
| `reviews` | `reviews` | `chromewebstore.reviews` | `GET /chromewebstore/reviews` | `id` (query, required), `num` (query, optional), `sort` (query, optional; values: `recent`, `helpful`), `country` (query, optional), `lang` (query, optional) | Retrieve Chrome Web Store item reviews |
| `search` | `search` | `chromewebstore.search` | `GET /chromewebstore/search` | `term` (query, required), `num` (query, optional), `country` (query, optional), `lang` (query, optional) | Search Chrome Web Store items |
| `similar` | `similar` | `chromewebstore.similar` | `GET /chromewebstore/similar` | `id` (query, required), `country` (query, optional), `lang` (query, optional) | Retrieve related Chrome Web Store items |
| `suggest` | `suggest` | `chromewebstore.suggest` | `GET /chromewebstore/suggest` | `term` (query, required), `num` (query, optional), `country` (query, optional), `lang` (query, optional) | Suggest Chrome Web Store search terms |

## Client forms

- JavaScript: import `ChromeWebStoreClient` (also exported as `Client`) from `@crawlora-org/chromewebstore`; use `new ChromeWebStoreClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `ChromeWebStoreClient` (also exported as `Client`) from `crawlora_chromewebstore`; use `with ChromeWebStoreClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncChromeWebStoreClient`, used with `async with` and `await`.
- Rust: add `crawlora-chromewebstore` with Cargo; import `Client` and the generated operation parameter struct, then call `client.chromewebstore.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-chromewebstore/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
