# @crawlora-org/chromewebstore — Chrome Web Store API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Chrome Web Store API.
It exposes 12 API endpoints for extension and theme search, charts, categories and collections, item details, developers, reviews, permissions, and privacy disclosures through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-javascript-homepage). It does not run a browser or scrape Chrome Web Store locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Chrome Web Store or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-javascript-pricing)

## Install

```sh
npm install @crawlora-org/chromewebstore
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { ChromeWebStoreClient } from "@crawlora-org/chromewebstore";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ChromeWebStoreClient({ apiKey });
const result1 = await client.search({ term: "notion", num: 5 });
console.log(result1);
const result2 = await client.reviews({ id: "cjpalhdlnbpafiamejdnhcphjbkeiagm" });
console.log(result2);
```

The client also exports `Client` as an alias for `ChromeWebStoreClient`. Operation
methods are available directly in camelCase and through the `chromewebstore`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-chromewebstore/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-chromewebstore/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Chrome Web Store API endpoints

This package exposes each route below as a direct method and through the `chromewebstore` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-chromewebstore/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
