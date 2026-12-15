require_relative "lib/crawlora/chromewebstore/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-chromewebstore"
  spec.version = Crawlora::Chromewebstore::VERSION
  spec.summary = "Chrome Web Store API client for Crawlora (12 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Chrome Web Store API. Access extension and theme search, charts, categories and collections, item details, developers, reviews, permissions, and privacy disclosures. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chromewebstore-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-chromewebstore", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-chromewebstore/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
