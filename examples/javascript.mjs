import { ChromeWebStoreClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ChromeWebStoreClient({ apiKey });

  const search = await client.search({ term: "notion", num: 5 });
  console.log("search", search);
  const reviews = await client.reviews({ id: "cjpalhdlnbpafiamejdnhcphjbkeiagm" });
  console.log("reviews", reviews);
