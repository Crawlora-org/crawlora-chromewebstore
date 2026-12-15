import { ChromeWebStoreClient } from "../src/index.js";

const client = new ChromeWebStoreClient({ apiKey: "test-key" });
void client.category({"category": "sample"});
void client.request("chromewebstore-category", {"category": "sample"});
const streamResponse: Promise<Response> = client.request("chromewebstore-category", {"category": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("chromewebstore-category", {"category": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.category({"category": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("chromewebstore-category", {"category": "sample", "num": 1, "country": "sample", "lang": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("chromewebstore-category", {"category": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("chromewebstore-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.category();
