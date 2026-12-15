<?php

declare(strict_types=1);

namespace Crawlora\Chromewebstore;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'chromewebstore';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 12;
    public const OPERATION_IDS = ["chromewebstore-categories", "chromewebstore-category", "chromewebstore-charts", "chromewebstore-collection", "chromewebstore-developer", "chromewebstore-item", "chromewebstore-permissions", "chromewebstore-privacy", "chromewebstore-reviews", "chromewebstore-search", "chromewebstore-similar", "chromewebstore-suggest"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"chromewebstore-categories": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-categories", "method": "GET", "params": [], "path": "/chromewebstore/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "chromewebstore-category": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-category", "method": "GET", "params": [{"description": "Category slug under extensions", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "productivity/tools"}, {"description": "Maximum number of items", "in": "query", "name": "num", "type": "integer", "x-example": 50}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-charts": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-charts", "method": "GET", "params": [{"default": "popular", "description": "Top chart to list", "enum": ["trending", "popular", "notable"], "in": "query", "name": "chart", "type": "string"}, {"description": "Maximum number of items", "in": "query", "name": "num", "type": "integer", "x-example": 50}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/charts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["trending", "popular", "notable"], "in": "query", "name": "chart", "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-collection": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-collection", "method": "GET", "params": [{"description": "Curated collection slug", "in": "query", "name": "collection", "required": true, "type": "string", "x-example": "editors_picks_extensions"}, {"description": "Maximum number of items", "in": "query", "name": "num", "type": "integer", "x-example": 50}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "collection", "required": true, "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-developer": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-developer", "method": "GET", "params": [{"description": "Chrome Web Store publisher id (u + 32 hex chars)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "u63f06aecfdc45d32c13ccc24f56c3d2d"}, {"description": "Maximum number of items", "in": "query", "name": "num", "type": "integer", "x-example": 50}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/developer", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-item": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-item", "method": "GET", "params": [{"description": "Chrome Web Store item id (32-character extension/theme id)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "cjpalhdlnbpafiamejdnhcphjbkeiagm"}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/item", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-permissions": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-permissions", "method": "GET", "params": [{"description": "Chrome Web Store item id (32-character extension id)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "cjpalhdlnbpafiamejdnhcphjbkeiagm"}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/permissions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-privacy": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-privacy", "method": "GET", "params": [{"description": "Chrome Web Store item id (32-character extension/theme id)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "cjpalhdlnbpafiamejdnhcphjbkeiagm"}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/privacy", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-reviews": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-reviews", "method": "GET", "params": [{"description": "Chrome Web Store item id (32-character extension/theme id)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "cjpalhdlnbpafiamejdnhcphjbkeiagm"}, {"description": "Maximum number of reviews", "in": "query", "name": "num", "type": "integer", "x-example": 100}, {"default": "recent", "description": "Review sort order", "enum": ["recent", "helpful"], "in": "query", "name": "sort", "type": "string"}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"enum": ["recent", "helpful"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-search": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-search", "method": "GET", "params": [{"description": "Search keyword", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "vpn"}, {"description": "Maximum number of results", "in": "query", "name": "num", "type": "integer", "x-example": 30}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-similar": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-similar", "method": "GET", "params": [{"description": "Chrome Web Store item id (32-character extension/theme id)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "cjpalhdlnbpafiamejdnhcphjbkeiagm"}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/similar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "chromewebstore-suggest": {"bodyParam": null, "bodyRequired": false, "id": "chromewebstore-suggest", "method": "GET", "params": [{"description": "Search prefix to autocomplete", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "ad blo"}, {"description": "Maximum number of suggestions", "in": "query", "name": "num", "type": "integer", "x-example": 8}, {"description": "Two-letter storefront country code", "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "Two-letter language code", "in": "query", "name": "lang", "type": "string", "x-example": "en"}], "path": "/chromewebstore/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}, {"in": "query", "name": "num", "type": "integer"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-chromewebstore-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chromewebstore-categories", $params, $responseType);
    }
    public function category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chromewebstore-category", $params, $responseType);
    }
    public function charts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chromewebstore-charts", $params, $responseType);
    }
    public function collection(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chromewebstore-collection", $params, $responseType);
    }
    public function developer(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chromewebstore-developer", $params, $responseType);
    }
    public function item(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chromewebstore-item", $params, $responseType);
    }
    public function permissions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chromewebstore-permissions", $params, $responseType);
    }
    public function privacy(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chromewebstore-privacy", $params, $responseType);
    }
    public function reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chromewebstore-reviews", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chromewebstore-search", $params, $responseType);
    }
    public function similar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chromewebstore-similar", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("chromewebstore-suggest", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
