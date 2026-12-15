# Crawlora Chrome Web Store API client for Ruby (`crawlora-chromewebstore`)

This Ruby gem calls Crawlora's hosted Chrome Web Store API at `https://api.crawlora.net/api/v1`. It exposes 12 endpoints covering extension and theme search, charts, categories and collections, item details, developers, reviews, permissions, and privacy disclosures; it does not call or scrape Chrome Web Store directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-ruby-pricing)

## Install

```ruby
gem "crawlora-chromewebstore"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/chromewebstore"

client = Crawlora::Chromewebstore::Client.new
result = client.request("chromewebstore-search", JSON.parse("{\"term\": \"notion\", \"num\": 5}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 12 API operations.

```ruby
client = Crawlora::Chromewebstore::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Chrome Web Store API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-chromewebstore/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-chromewebstore) for account setup, the API operation reference, and release history.
