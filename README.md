# Chrome Web Store clients for Crawlora

Official Crawlora client packages for the hosted Chrome Web Store API. Access 12 API endpoints covering extension and theme search, charts, categories and collections, item details, developers, reviews, permissions, and privacy disclosures from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Chrome Web Store locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Chrome Web Store or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/chromewebstore`](javascript/README.md)
- Python: [`crawlora-chromewebstore`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-chromewebstore`](go.mod)
- Ruby: [`crawlora-chromewebstore`](ruby/README.md)
- Java: [`net.crawlora:crawlora-chromewebstore:0.1.0`](java/README.md)
- PHP: [`crawlora/chromewebstore`](php/README.md)
- Rust: [`crawlora-chromewebstore`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 12 selected public Chrome Web Store API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/chromewebstore/categories` | `chromewebstore-categories` | List Chrome Web Store categories and collections |
| `GET` | `/chromewebstore/category` | `chromewebstore-category` | List items in a Chrome Web Store category |
| `GET` | `/chromewebstore/charts` | `chromewebstore-charts` | List a Chrome Web Store top chart |
| `GET` | `/chromewebstore/collection` | `chromewebstore-collection` | List items in a curated Chrome Web Store collection |
| `GET` | `/chromewebstore/developer` | `chromewebstore-developer` | Retrieve a Chrome Web Store publisher and their items |
| `GET` | `/chromewebstore/item` | `chromewebstore-item` | Retrieve Chrome Web Store item details |
| `GET` | `/chromewebstore/permissions` | `chromewebstore-permissions` | Retrieve a Chrome Web Store item's declared permissions |
| `GET` | `/chromewebstore/privacy` | `chromewebstore-privacy` | Retrieve a Chrome Web Store item's privacy disclosures |
| `GET` | `/chromewebstore/reviews` | `chromewebstore-reviews` | Retrieve Chrome Web Store item reviews |
| `GET` | `/chromewebstore/search` | `chromewebstore-search` | Search Chrome Web Store items |
| `GET` | `/chromewebstore/similar` | `chromewebstore-similar` | Retrieve related Chrome Web Store items |
| `GET` | `/chromewebstore/suggest` | `chromewebstore-suggest` | Suggest Chrome Web Store search terms |

## License

MIT. See [LICENSE](LICENSE).
