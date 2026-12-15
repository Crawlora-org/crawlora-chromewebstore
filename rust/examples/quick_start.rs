use crawlora_chromewebstore::{
    ChromewebstoreSearchParams, Client, ModelChromewebstoreSearchResponseDoc,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .chromewebstore
        .search(ChromewebstoreSearchParams {
            term: Some("notion".to_owned()),
            num: Some(5),
            ..Default::default()
        })
        .await?;
    let data: ModelChromewebstoreSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
