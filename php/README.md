# Crawlora Chrome Web Store API client for PHP (`crawlora/chromewebstore`)

This PHP package calls Crawlora's hosted Chrome Web Store API at `https://api.crawlora.net/api/v1`. It exposes 12 endpoints covering extension and theme search, charts, categories and collections, item details, developers, reviews, permissions, and privacy disclosures. It does not call or scrape Chrome Web Store directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-php-pricing)

## Install

```sh
composer require crawlora/chromewebstore
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Chromewebstore\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("chromewebstore-search", ['term' => 'notion', 'num' => 5]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 12 API operations.

## Supported Chrome Web Store API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-chromewebstore/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-chromewebstore). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-chromewebstore/blob/main/docs/usage.md).
