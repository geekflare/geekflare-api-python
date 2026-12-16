import json
from typing import Optional

import geekflare_api
from geekflare_api.api.api_tool_api import ApiToolApi
from geekflare_api.exceptions import ApiException
from geekflare_api.models import (
    BrandDto,
    BrokenLinkDto,
    CrawlStartRequestDto,
    DiscoveryRequestDto,
    DnsRecordDto,
    DnsSecDto,
    LighthouseDto,
    LoadTimeDto,
    MetaScrapeDto,
    MixedContentDto,
    MtrDto,
    OpenPortDto,
    PingDto,
    RedirectCheckDto,
    ScreenshotDto,
    SearchRequestDto,
    SiteStatusDto,
    TlsScanDto,
    Url2PdfDto,
    WebScrapeAsyncRequestDto,
    WebScrapeDto,
)
from geekflare_api.rest import RESTResponse


class GeekflareClient:
    def __init__(self, api_key: str, base_url: str = "https://api.geekflare.com"):
        configuration = geekflare_api.Configuration(host=base_url)
        configuration.api_key["x-api-key"] = api_key
        self._client = geekflare_api.ApiClient(configuration)
        self._api = ApiToolApi(self._client)

    def _call(self, method, **kwargs):
        response = method(**kwargs)
        if not 200 <= response.status <= 299:
            raise self._error(response)
        return json.loads(response.data)

    @staticmethod
    def _error(response) -> ApiException:
        """Build the exception for a failed request. `data` holds the parsed error, if it is JSON."""
        body = response.data.decode("utf-8", errors="replace")
        try:
            data = json.loads(body)
        except ValueError:
            data = None
        try:
            ApiException.from_response(http_resp=RESTResponse(response), body=body, data=data)
        except ApiException as error:
            return error

    def meta_scrape(self, body: MetaScrapeDto):
        return self._call(self._api.meta_scrape_without_preload_content, meta_scrape_dto=body)

    def web_scrape(self, body: WebScrapeDto):
        return self._call(self._api.web_scrape_without_preload_content, web_scrape_dto=body)

    def dns_record(self, body: DnsRecordDto):
        return self._call(self._api.dns_record_without_preload_content, dns_record_dto=body)

    def screenshot(self, body: ScreenshotDto):
        return self._call(self._api.screenshot_without_preload_content, screenshot_dto=body)

    def site_status(self, body: SiteStatusDto):
        return self._call(self._api.site_status_without_preload_content, site_status_dto=body)

    def redirect_check(self, body: RedirectCheckDto):
        return self._call(self._api.redirect_check_without_preload_content, redirect_check_dto=body)

    def broken_link(self, body: BrokenLinkDto):
        return self._call(self._api.broken_link_without_preload_content, broken_link_dto=body)

    def url2_pdf(self, body: Url2PdfDto):
        return self._call(self._api.url2_pdf_without_preload_content, url2_pdf_dto=body)

    def open_ports(self, body: OpenPortDto):
        return self._call(self._api.open_ports_without_preload_content, open_port_dto=body)

    def tls_scan(self, body: TlsScanDto):
        return self._call(self._api.tls_scan_without_preload_content, tls_scan_dto=body)

    def load_time(self, body: LoadTimeDto):
        return self._call(self._api.load_time_without_preload_content, load_time_dto=body)

    def mixed_content(self, body: MixedContentDto):
        return self._call(self._api.mixed_content_without_preload_content, mixed_content_dto=body)

    def dns_sec(self, body: DnsSecDto):
        return self._call(self._api.dns_sec_without_preload_content, dns_sec_dto=body)

    def mtr(self, body: MtrDto):
        return self._call(self._api.mtr_without_preload_content, mtr_dto=body)

    def ping(self, body: PingDto):
        return self._call(self._api.ping_without_preload_content, ping_dto=body)

    def lighthouse(self, body: LighthouseDto):
        return self._call(self._api.lighthouse_without_preload_content, lighthouse_dto=body)

    def search(self, body: SearchRequestDto):
        return self._call(self._api.search_without_preload_content, search_request_dto=body)

    # Brand

    def brand(self, body: BrandDto):
        return self._call(self._api.brand_without_preload_content, brand_dto=body)

    # Async web scraping

    def web_scrape_async(self, body: WebScrapeAsyncRequestDto, idempotency_key: Optional[str] = None):
        """Start a job that scrapes up to 10,000 URLs. Returns the job with its id."""
        return self._call(
            self._api.web_scrape_async_start_api_without_preload_content,
            web_scrape_async_request_dto=body,
            idempotency_key=idempotency_key,
        )

    def web_scrape_async_status(self, id: str, offset: Optional[int] = None, limit: Optional[int] = None):
        """Get the progress and results of a job. Each result links to its content in contentUrl."""
        return self._call(self._api.web_scrape_async_status_api_without_preload_content, id=id, offset=offset, limit=limit)

    def web_scrape_async_cancel(self, id: str):
        return self._call(self._api.web_scrape_async_cancel_api_without_preload_content, id=id)

    def web_scrape_async_download(self, id: str, retry: Optional[bool] = None):
        """Get a ZIP of all results. Call again while the status is building."""
        return self._call(self._api.web_scrape_async_download_api_without_preload_content, id=id, retry=retry)

    # Map

    def map(self, body: DiscoveryRequestDto):
        return self._call(self._api.map_api_without_preload_content, discovery_request_dto=body)

    def map_async(self, body: DiscoveryRequestDto):
        return self._call(self._api.map_async_api_without_preload_content, discovery_request_dto=body)

    def map_async_status(self, id: str):
        return self._call(self._api.map_async_status_api_without_preload_content, id=id)

    # Crawl

    def crawl_sync(self, body: CrawlStartRequestDto):
        """Crawl a small site and return the page content in the same response."""
        return self._call(self._api.crawl_sync_api_without_preload_content, crawl_start_request_dto=body)

    def crawl_start(self, body: CrawlStartRequestDto):
        """Start a crawl in the background. Returns the crawl with its id."""
        return self._call(self._api.crawl_start_api_without_preload_content, crawl_start_request_dto=body)

    def crawl_list(self, offset: Optional[int] = None, limit: Optional[int] = None, status: Optional[str] = None):
        return self._call(self._api.crawl_list_api_without_preload_content, offset=offset, limit=limit, status=status)

    def crawl_status(self, id: str, offset: Optional[int] = None, limit: Optional[int] = None):
        return self._call(self._api.crawl_status_api_without_preload_content, id=id, offset=offset, limit=limit)

    def crawl_errors(
        self,
        id: str,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        error_type: Optional[str] = None,
    ):
        return self._call(
            self._api.crawl_errors_api_without_preload_content, id=id, offset=offset, limit=limit, error_type=error_type
        )

    def crawl_trace(self, id: str, url: str):
        """Show how the crawl reached a URL."""
        return self._call(self._api.crawl_trace_api_without_preload_content, id=id, url=url)

    def crawl_cancel(self, id: str):
        return self._call(self._api.crawl_cancel_api_without_preload_content, id=id)

    def crawl_webhooks(self, id: str, offset: Optional[int] = None, limit: Optional[int] = None):
        return self._call(self._api.crawl_webhooks_api_without_preload_content, id=id, offset=offset, limit=limit)

    def crawl_download(self, id: str, retry: Optional[bool] = None):
        """Get a ZIP of the crawled pages. Call again while the status is building."""
        return self._call(self._api.crawl_download_api_without_preload_content, id=id, retry=retry)

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self._client.rest_client.pool_manager.clear()
