import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class ChromeWebStoreClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-chromewebstore-js/0.1.0" });
    this["categories"] = (...args) => this.request("chromewebstore-categories", ...args);
    this["category"] = (...args) => this.request("chromewebstore-category", ...args);
    this["charts"] = (...args) => this.request("chromewebstore-charts", ...args);
    this["collection"] = (...args) => this.request("chromewebstore-collection", ...args);
    this["developer"] = (...args) => this.request("chromewebstore-developer", ...args);
    this["item"] = (...args) => this.request("chromewebstore-item", ...args);
    this["permissions"] = (...args) => this.request("chromewebstore-permissions", ...args);
    this["privacy"] = (...args) => this.request("chromewebstore-privacy", ...args);
    this["reviews"] = (...args) => this.request("chromewebstore-reviews", ...args);
    this["search"] = (...args) => this.request("chromewebstore-search", ...args);
    this["similar"] = (...args) => this.request("chromewebstore-similar", ...args);
    this["suggest"] = (...args) => this.request("chromewebstore-suggest", ...args);
  }
}

export { ChromeWebStoreClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default ChromeWebStoreClient;
