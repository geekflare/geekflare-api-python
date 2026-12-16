"""Tests for the hand-written GeekflareClient. No network access is needed."""

import json
import unittest
from unittest import mock

from geekflare_api import ApiToolApi
from geekflare_api.client import GeekflareClient
from geekflare_api.exceptions import ApiException, NotFoundException, UnauthorizedException
from geekflare_api.models import (
    BrandDto,
    CrawlStartRequestDto,
    DiscoveryRequestDto,
    DefaultExtractionFieldDto,
    ExtractionSchemaDto,
    PromptAiPromptDto,
    SelectorExtractionFieldDto,
    WebScrapeAsyncRequestDto,
    WebScrapeDto,
    WebScrapeDtoAiPrompt,
    WebScrapeDtoProxyMode,
)

BASE = "https://api.geekflare.com"
JOB = "4a09d65b-7b57-4cfc-a4c7-b148db7b783e"


class FakeResponse:
    def __init__(self, status, payload):
        self.status = status
        self.reason = "OK"
        self.data = json.dumps(payload).encode()
        self.headers = {"content-type": "application/json"}


class TestGeekflareClient(unittest.TestCase):
    def setUp(self):
        self.client = GeekflareClient(api_key="test-key")
        patcher = mock.patch.object(self.client._client.rest_client.pool_manager, "request")
        self.request = patcher.start()
        self.addCleanup(patcher.stop)
        self.request.return_value = FakeResponse(201, {"id": JOB, "status": "queued"})

    def check(self, result, method, path, body=None):
        self.assertEqual(result["id"], JOB)
        args, kwargs = self.request.call_args
        self.assertEqual((args[0], args[1]), (method, BASE + path))
        self.assertEqual(kwargs["headers"]["x-api-key"], "test-key")
        if body:
            sent = json.loads(kwargs["body"])
            self.assertEqual({k: sent.get(k) for k in body}, body)

    def test_web_scrape_async(self):
        urls = ["https://example.com/1", "https://example.com/2"]
        body = WebScrapeAsyncRequestDto(urls=urls, format=["markdown"])
        self.check(
            self.client.web_scrape_async(body, idempotency_key="abc"),
            "POST", "/webscraping/async", {"urls": urls, "format": ["markdown"]},
        )
        self.assertEqual(self.request.call_args[1]["headers"]["Idempotency-Key"], "abc")

    def test_web_scrape_async_job(self):
        path = f"/webscraping/async/{JOB}"
        self.check(self.client.web_scrape_async_status(JOB), "GET", path)
        self.check(
            self.client.web_scrape_async_status(JOB, offset=50, limit=10), "GET", path + "?offset=50&limit=10"
        )
        self.check(self.client.web_scrape_async_cancel(JOB), "POST", path + "/cancel")
        self.check(self.client.web_scrape_async_download(JOB), "GET", path + "/download")

    def test_map(self):
        body = DiscoveryRequestDto(url="https://example.com", max_pages=10)
        sent = {"url": "https://example.com", "maxPages": 10}
        self.check(self.client.map(body), "POST", "/map", sent)
        self.check(self.client.map_async(body), "POST", "/map/async", sent)
        self.check(self.client.map_async_status(JOB), "GET", f"/map/async/{JOB}")

    def test_crawl(self):
        body = CrawlStartRequestDto(url="https://example.com", max_pages=2)
        sent = {"url": "https://example.com", "maxPages": 2}
        self.check(self.client.crawl_sync(body), "POST", "/crawl/sync", sent)
        self.check(self.client.crawl_start(body), "POST", "/crawl", sent)
        self.check(self.client.crawl_list(limit=5), "GET", "/crawl?limit=5")

    def test_crawl_job(self):
        path = f"/crawl/{JOB}"
        self.check(self.client.crawl_status(JOB, limit=5), "GET", path + "?limit=5")
        self.check(self.client.crawl_errors(JOB), "GET", path + "/errors")
        self.check(
            self.client.crawl_trace(JOB, "https://example.com/a?b=1&c=2"),
            "GET", path + "/trace?url=https%3A//example.com/a%3Fb%3D1%26c%3D2",
        )
        self.check(self.client.crawl_cancel(JOB), "POST", path + "/cancel")
        self.check(self.client.crawl_webhooks(JOB), "GET", path + "/webhooks")
        self.check(self.client.crawl_download(JOB), "GET", path + "/download")

    def test_brand(self):
        self.check(self.client.brand(BrandDto(url="example.com")), "POST", "/brand")

    def test_typed_api_returns_created_job(self):
        """The API answers 201, which used to come back as None."""
        job = ApiToolApi(self.client._client).map_async_api(DiscoveryRequestDto(url="https://example.com"))
        self.assertEqual(job.id, JOB)


class TestErrors(unittest.TestCase):
    def call(self, response):
        client = GeekflareClient(api_key="test-key")
        with mock.patch.object(client._client.rest_client.pool_manager, "request", return_value=response):
            return client.crawl_status(JOB)

    def test_errors_are_raised(self):
        cases = [
            (401, UnauthorizedException, {"message": "Unauthorized"}),
            (404, NotFoundException, {"apiCode": 404, "message": "Not found"}),
            (402, ApiException, {"apiCode": 402, "message": "No credits"}),
            (429, ApiException, {"apiCode": 429, "message": "Rate limit exceeded"}),
        ]
        for status, exception, payload in cases:
            with self.subTest(status=status), self.assertRaises(exception) as caught:
                self.call(FakeResponse(status, payload))
            self.assertEqual(caught.exception.status, status)
            self.assertEqual(caught.exception.data, payload)
            self.assertIn(payload["message"], str(caught.exception))

    def test_error_that_is_not_json(self):
        response = FakeResponse(502, None)
        response.data = b"<h1>Bad gateway</h1>"
        with self.assertRaises(ApiException) as caught:
            self.call(response)
        self.assertEqual(caught.exception.status, 502)
        self.assertIsNone(caught.exception.data)
        self.assertEqual(caught.exception.body, "<h1>Bad gateway</h1>")

    def test_accepted_is_not_an_error(self):
        self.assertEqual(self.call(FakeResponse(202, {"status": "building"})), {"status": "building"})


class TestPlainValues(unittest.TestCase):
    """Nested options can be plain Python values. They used to be dropped without an error."""

    URL = "https://example.com"

    def test_ai_prompt(self):
        prompts = [
            {"type": "prompt", "query": "What is it?"},
            {"type": "schema", "schema": {"type": "object"}},
            {"type": "listing", "itemSchema": {"type": "object"}, "maxItems": 20},
            {"type": "summary", "style": "bullets", "focus": "pricing"},
            {"type": "sentiment", "aspects": ["price"]},
            {"type": "keywords", "maxKeywords": 5, "includeEntities": True},
        ]
        for prompt in prompts:
            for body in (
                WebScrapeDto(url=self.URL, ai_prompt=prompt),
                WebScrapeDto.from_dict({"url": self.URL, "aiPrompt": prompt}),
            ):
                with self.subTest(type=prompt["type"]):
                    sent = body.to_dict()["aiPrompt"]
                    self.assertEqual({k: sent.get(k) for k in prompt}, prompt)

    def test_model_and_wrapper_still_work(self):
        prompt = PromptAiPromptDto(type="prompt", query="Hi")
        for value in (prompt, WebScrapeDtoAiPrompt(prompt)):
            self.assertEqual(
                WebScrapeDto(url=self.URL, ai_prompt=value).to_dict()["aiPrompt"], {"type": "prompt", "query": "Hi"}
            )

    def test_invalid_prompt_fails(self):
        for prompt in ({"query": "no type"}, {"type": "prompt"}, {"type": "other", "query": "x"}):
            with self.subTest(prompt=prompt), self.assertRaises(ValueError):
                WebScrapeDto(url=self.URL, ai_prompt=prompt)

    def test_extraction_fields(self):
        selector = {"name": "title", "selector": "h1", "type": "text"}
        static = {"title": "Category", "value": "Electronics"}
        for field, fields in (
            (selector, [selector, SelectorExtractionFieldDto(**selector)]),
            (static, [static, DefaultExtractionFieldDto(**static)]),
        ):
            schema = ExtractionSchemaDto(name="Test", fields=fields)
            self.assertEqual(schema.to_dict()["fields"], [field, field])
            body = WebScrapeDto(url=self.URL, extraction_schema={"name": "Test", "fields": fields[:1]})
            self.assertEqual(body.to_dict()["extractionSchema"]["fields"], [field])

    def test_proxy_mode(self):
        for value in ("auto", "true", "false", True, False):
            for mode in (value, WebScrapeDtoProxyMode(value)):
                self.assertEqual(WebScrapeDto(url=self.URL, proxy_mode=mode).to_dict()["proxyMode"], value)


if __name__ == "__main__":
    unittest.main()
