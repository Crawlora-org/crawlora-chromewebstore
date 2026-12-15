# Crawlora Chrome Web Store API client for Java

The official Java client for Crawlora's hosted Chrome Web Store API. It exposes 12 endpoints covering extension and theme search, charts, categories and collections, item details, developers, reviews, permissions, and privacy disclosures. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-chromewebstore</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-java-console) to get an API key.

```java
import net.crawlora.chromewebstore.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("term", "notion"), Map.entry("num", 5)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Chrome Web Store API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-chromewebstore/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-chromewebstore)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-java-api-docs)
