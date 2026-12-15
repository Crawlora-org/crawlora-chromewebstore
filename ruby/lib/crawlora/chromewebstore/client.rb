require "json"
require "net/http"
require "uri"

module Crawlora
  module Chromewebstore
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"chromewebstore-categories": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-categories", "method": "GET", "params": [], "path": "/chromewebstore/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "chromewebstore-category": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-category", "method": "GET", "params": [{"description": "Category slug under extensions", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "productivity/tools"}, {"description": "Maximum number of items", "in": "query", "name": "num", "type": "integer", "x-example": 50}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-charts": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-charts", "method": "GET", "params": [{"default": "popular", "description": "Top chart to list", "enum": ["trending", "popular", "notable"], "in": "query", "name": "chart", "type": "string"}, {"description": "Maximum number of items", "in": "query", "name": "num", "type": "integer", "x-example": 50}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/charts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["trending", "popular", "notable"], "in": "query", "name": "chart", "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-collection": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-collection", "method": "GET", "params": [{"description": "Curated collection slug", "in": "query", "name": "collection", "required": true, "type": "string", "x-example": "editors_picks_extensions"}, {"description": "Maximum number of items", "in": "query", "name": "num", "type": "integer", "x-example": 50}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "collection", "required": true, "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-developer": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-developer", "method": "GET", "params": [{"description": "Chrome Web Store publisher id (u + 32 hex chars)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "u63f06aecfdc45d32c13ccc24f56c3d2d"}, {"description": "Maximum number of items", "in": "query", "name": "num", "type": "integer", "x-example": 50}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/developer", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-item": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-item", "method": "GET", "params": [{"description": "Chrome Web Store item id (32-character extension/theme id)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "cjpalhdlnbpafiamejdnhcphjbkeiagm"}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/item", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-permissions": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-permissions", "method": "GET", "params": [{"description": "Chrome Web Store item id (32-character extension id)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "cjpalhdlnbpafiamejdnhcphjbkeiagm"}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/permissions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-privacy": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-privacy", "method": "GET", "params": [{"description": "Chrome Web Store item id (32-character extension/theme id)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "cjpalhdlnbpafiamejdnhcphjbkeiagm"}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/privacy", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-reviews": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-reviews", "method": "GET", "params": [{"description": "Chrome Web Store item id (32-character extension/theme id)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "cjpalhdlnbpafiamejdnhcphjbkeiagm"}, {"description": "Maximum number of reviews", "in": "query", "name": "num", "type": "integer", "x-example": 100}, {"default": "recent", "description": "Review sort order", "enum": ["recent", "helpful"], "in": "query", "name": "sort", "type": "string"}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"enum": ["recent", "helpful"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-search": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-search", "method": "GET", "params": [{"description": "Search keyword", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "vpn"}, {"description": "Maximum number of results", "in": "query", "name": "num", "type": "integer", "x-example": 30}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-similar": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-similar", "method": "GET", "params": [{"description": "Chrome Web Store item id (32-character extension/theme id)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "cjpalhdlnbpafiamejdnhcphjbkeiagm"}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/similar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-suggest": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-suggest", "method": "GET", "params": [{"description": "Search prefix to autocomplete", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "ad blo"}, {"description": "Maximum number of suggestions", "in": "query", "name": "num", "type": "integer", "x-example": 8}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["chromewebstore-categories", "chromewebstore-category", "chromewebstore-charts", "chromewebstore-collection", "chromewebstore-developer", "chromewebstore-item", "chromewebstore-permissions", "chromewebstore-privacy", "chromewebstore-reviews", "chromewebstore-search", "chromewebstore-similar", "chromewebstore-suggest"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-chromewebstore-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chromewebstore-categories', params, response_type: response_type)
      end
      define_method('category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chromewebstore-category', params, response_type: response_type)
      end
      define_method('charts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chromewebstore-charts', params, response_type: response_type)
      end
      define_method('collection') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chromewebstore-collection', params, response_type: response_type)
      end
      define_method('developer') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chromewebstore-developer', params, response_type: response_type)
      end
      define_method('item') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chromewebstore-item', params, response_type: response_type)
      end
      define_method('permissions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chromewebstore-permissions', params, response_type: response_type)
      end
      define_method('privacy') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chromewebstore-privacy', params, response_type: response_type)
      end
      define_method('reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chromewebstore-reviews', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chromewebstore-search', params, response_type: response_type)
      end
      define_method('similar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chromewebstore-similar', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chromewebstore-suggest', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
