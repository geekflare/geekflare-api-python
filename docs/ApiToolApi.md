# geekflare_api.ApiToolApi

All URIs are relative to *https://api.geekflare.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**brand**](ApiToolApi.md#brand) | **POST** /brand | Get brand data for a domain
[**broken_link**](ApiToolApi.md#broken_link) | **POST** /brokenlink | Check if a webpage contains broken links
[**crawl_cancel_api**](ApiToolApi.md#crawl_cancel_api) | **POST** /crawl/{id}/cancel | Cancel a running crawl
[**crawl_download_api**](ApiToolApi.md#crawl_download_api) | **GET** /crawl/{id}/download | Get a ZIP of the crawled pages
[**crawl_errors_api**](ApiToolApi.md#crawl_errors_api) | **GET** /crawl/{id}/errors | List failed pages of a crawl with error details
[**crawl_list_api**](ApiToolApi.md#crawl_list_api) | **GET** /crawl | List crawls
[**crawl_start_api**](ApiToolApi.md#crawl_start_api) | **POST** /crawl | Start an asynchronous crawl
[**crawl_status_api**](ApiToolApi.md#crawl_status_api) | **GET** /crawl/{id} | Get crawl status, progress, timing and pages
[**crawl_sync_api**](ApiToolApi.md#crawl_sync_api) | **POST** /crawl/sync | Crawl a small site and return page content in the same response
[**crawl_trace_api**](ApiToolApi.md#crawl_trace_api) | **GET** /crawl/{id}/trace | Show how a URL was reached from the seed
[**crawl_webhooks_api**](ApiToolApi.md#crawl_webhooks_api) | **GET** /crawl/{id}/webhooks | List webhook deliveries for a crawl
[**dns_record**](ApiToolApi.md#dns_record) | **POST** /dnsrecord | Retrieve DNS records for a given domain
[**dns_sec**](ApiToolApi.md#dns_sec) | **POST** /dnssec | Check if DNSSEC is enabled for a domain
[**lighthouse**](ApiToolApi.md#lighthouse) | **POST** /lighthouse | Run Lighthouse audit on a website
[**load_time**](ApiToolApi.md#load_time) | **POST** /loadtime | Measure the page load time for a given URL
[**map_api**](ApiToolApi.md#map_api) | **POST** /map | Map the URLs of a website
[**map_async_api**](ApiToolApi.md#map_async_api) | **POST** /map/async | Start a map as a background job
[**map_async_status_api**](ApiToolApi.md#map_async_status_api) | **GET** /map/async/{id} | Get map job status/result
[**meta_scrape**](ApiToolApi.md#meta_scrape) | **POST** /metascraping | Scrape a webpage meta with custom options
[**mixed_content**](ApiToolApi.md#mixed_content) | **POST** /mixedcontent | Check for mixed content on a site
[**mtr**](ApiToolApi.md#mtr) | **POST** /mtr | Perform MTR (My Traceroute) network diagnostic test
[**open_ports**](ApiToolApi.md#open_ports) | **POST** /openport | Scan a website for open ports
[**ping**](ApiToolApi.md#ping) | **POST** /ping | Perform ICMP Ping test on a given URL or IP
[**redirect_check**](ApiToolApi.md#redirect_check) | **POST** /redirectcheck | Check the redirection chain of a given URL
[**screenshot**](ApiToolApi.md#screenshot) | **POST** /screenshot | Capture a full-page screenshot of a website
[**search**](ApiToolApi.md#search) | **POST** /search | Search API for AI Agents &amp; LLMs
[**site_status**](ApiToolApi.md#site_status) | **POST** /up | Check if a site is up or down
[**tls_scan**](ApiToolApi.md#tls_scan) | **POST** /tlsscan | Perform TLS scan for a given domain
[**url2_pdf**](ApiToolApi.md#url2_pdf) | **POST** /url2pdf | Capture a full-page Url2Pdf of a website
[**web_scrape**](ApiToolApi.md#web_scrape) | **POST** /webscraping | Scrape a webpage with custom options
[**web_scrape_async_cancel_api**](ApiToolApi.md#web_scrape_async_cancel_api) | **POST** /webscraping/async/{id}/cancel | Cancel an async scrape job
[**web_scrape_async_download_api**](ApiToolApi.md#web_scrape_async_download_api) | **GET** /webscraping/async/{id}/download | Get a ZIP of the scraped results
[**web_scrape_async_start_api**](ApiToolApi.md#web_scrape_async_start_api) | **POST** /webscraping/async | Scrape a list of URLs in the background
[**web_scrape_async_status_api**](ApiToolApi.md#web_scrape_async_status_api) | **GET** /webscraping/async/{id} | Get the status and per-URL results of an async scrape job


# **brand**
> BrandResponseDto brand(brand_dto)

Get brand data for a domain

Retrieve structured brand information for a website domain, including key brand details useful for identifying and understanding a website or company. Coverage varies by site — not every domain publishes every data point (logos, social profiles, company details, etc.), so fields may be omitted or null when unavailable.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.brand_dto import BrandDto
from geekflare_api.models.brand_response_dto import BrandResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    brand_dto = {"url":"https://databox.com"} # BrandDto | 

    try:
        # Get brand data for a domain
        api_response = api_instance.brand(brand_dto)
        print("The response of ApiToolApi->brand:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->brand: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **brand_dto** | [**BrandDto**](BrandDto.md)|  | 

### Return type

[**BrandResponseDto**](BrandResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully retrieved brand data |  -  |
**400** | Invalid URL. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **broken_link**
> BrokenLinkResponseDto broken_link(broken_link_dto)

Check if a webpage contains broken links

Scan a webpage for broken links and report which URLs return errors, so you can fix dead links before they hurt SEO or user experience.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.broken_link_dto import BrokenLinkDto
from geekflare_api.models.broken_link_response_dto import BrokenLinkResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    broken_link_dto = geekflare_api.BrokenLinkDto() # BrokenLinkDto | 

    try:
        # Check if a webpage contains broken links
        api_response = api_instance.broken_link(broken_link_dto)
        print("The response of ApiToolApi->broken_link:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->broken_link: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **broken_link_dto** | [**BrokenLinkDto**](BrokenLinkDto.md)|  | 

### Return type

[**BrokenLinkResponseDto**](BrokenLinkResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully checked for broken links |  -  |
**400** | Invalid URL. |  -  |
**422** | Unable to connect to the target website. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **crawl_cancel_api**
> CrawlJobResponseDto crawl_cancel_api(id)

Cancel a running crawl

Cancel a crawl that has not finished. Pages scraped so far stay available. Returns the crawl with the status `cancelled`.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.crawl_job_response_dto import CrawlJobResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    id = 'id_example' # str | The crawl `id` returned by `POST /crawl`.

    try:
        # Cancel a running crawl
        api_response = api_instance.crawl_cancel_api(id)
        print("The response of ApiToolApi->crawl_cancel_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->crawl_cancel_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The crawl &#x60;id&#x60; returned by &#x60;POST /crawl&#x60;. | 

### Return type

[**CrawlJobResponseDto**](CrawlJobResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The cancelled crawl. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **crawl_download_api**
> CrawlArchiveResponseDto crawl_download_api(id, retry=retry)

Get a ZIP of the crawled pages

Get a temporary link to a ZIP of the crawled pages. The ZIP is built the first time you ask: the response is `202` with the status `building`, so call again shortly. When the status is `ready`, download the file from `downloadUrl` before `linkExpiresAt`; call this endpoint again for a fresh link. After the crawl's retention period (`availableUntil`) the ZIP is deleted and the endpoint answers `410`.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.crawl_archive_response_dto import CrawlArchiveResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    id = 'id_example' # str | The crawl `id` returned by `POST /crawl`.
    retry = True # bool | Set to `true` to rebuild the ZIP after a failed build. (optional)

    try:
        # Get a ZIP of the crawled pages
        api_response = api_instance.crawl_download_api(id, retry=retry)
        print("The response of ApiToolApi->crawl_download_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->crawl_download_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The crawl &#x60;id&#x60; returned by &#x60;POST /crawl&#x60;. | 
 **retry** | **bool**| Set to &#x60;true&#x60; to rebuild the ZIP after a failed build. | [optional] 

### Return type

[**CrawlArchiveResponseDto**](CrawlArchiveResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The ZIP is ready. |  -  |
**202** | The ZIP is being built. Call again shortly. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **crawl_errors_api**
> CrawlErrorsResponseDto crawl_errors_api(id, offset=offset, limit=limit, error_type=error_type)

List failed pages of a crawl with error details

List the pages of a crawl that failed, with the error type, message, HTTP status and how many retries were used. `summary` counts failures by `errorType`. `crawlError` is set when the whole crawl failed, for example when credits ran out or no pages were found.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.crawl_errors_response_dto import CrawlErrorsResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    id = 'id_example' # str | The crawl `id` returned by `POST /crawl`.
    offset = 56 # int | Number of items to skip. Use it with `limit` to page through the results. (optional)
    limit = 56 # int | Number of items to return. Defaults to 50. (optional)
    error_type = 'error_type_example' # str | Only list errors of this type. Use a value from `summary[].errorType`. (optional)

    try:
        # List failed pages of a crawl with error details
        api_response = api_instance.crawl_errors_api(id, offset=offset, limit=limit, error_type=error_type)
        print("The response of ApiToolApi->crawl_errors_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->crawl_errors_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The crawl &#x60;id&#x60; returned by &#x60;POST /crawl&#x60;. | 
 **offset** | **int**| Number of items to skip. Use it with &#x60;limit&#x60; to page through the results. | [optional] 
 **limit** | **int**| Number of items to return. Defaults to 50. | [optional] 
 **error_type** | **str**| Only list errors of this type. Use a value from &#x60;summary[].errorType&#x60;. | [optional] 

### Return type

[**CrawlErrorsResponseDto**](CrawlErrorsResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Failed pages. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **crawl_list_api**
> CrawlListResponseDto crawl_list_api(offset=offset, limit=limit, status=status)

List crawls

List the crawls started with your account. Filter by `status` and page through the results with `offset` and `limit`.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.crawl_list_response_dto import CrawlListResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    offset = 56 # int | Number of items to skip. Use it with `limit` to page through the results. (optional)
    limit = 56 # int | Number of items to return. Defaults to 50. Maximum 100. (optional)
    status = 'status_example' # str | Only list crawls with this status. (optional)

    try:
        # List crawls
        api_response = api_instance.crawl_list_api(offset=offset, limit=limit, status=status)
        print("The response of ApiToolApi->crawl_list_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->crawl_list_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **offset** | **int**| Number of items to skip. Use it with &#x60;limit&#x60; to page through the results. | [optional] 
 **limit** | **int**| Number of items to return. Defaults to 50. Maximum 100. | [optional] 
 **status** | **str**| Only list crawls with this status. | [optional] 

### Return type

[**CrawlListResponseDto**](CrawlListResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A page of crawls. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **crawl_start_api**
> CrawlJobResponseDto crawl_start_api(crawl_start_request_dto)

Start an asynchronous crawl

Start a crawl as a background job and get a job `id` right away. Use it for large sites, up to 10,000 pages. Track the job with `GET /crawl/{id}`, or pass `webhookUrl` to be notified as it runs. If you pass `webhookUrl`, the response includes `webhookSecret` once, so store it. When the crawl finishes, read the pages from `GET /crawl/{id}` or download them as a ZIP with `GET /crawl/{id}/download`. The pages and the ZIP are deleted at `expiresAt`. Each page costs 0.25 credits without a browser or 1 credit with `renderJS`, plus more when a proxy is needed.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.crawl_job_response_dto import CrawlJobResponseDto
from geekflare_api.models.crawl_start_request_dto import CrawlStartRequestDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    crawl_start_request_dto = {"url":"https://example.com","maxPages":1000} # CrawlStartRequestDto | 

    try:
        # Start an asynchronous crawl
        api_response = api_instance.crawl_start_api(crawl_start_request_dto)
        print("The response of ApiToolApi->crawl_start_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->crawl_start_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **crawl_start_request_dto** | [**CrawlStartRequestDto**](CrawlStartRequestDto.md)|  | 

### Return type

[**CrawlJobResponseDto**](CrawlJobResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Crawl queued. Track it with &#x60;GET /crawl/{id}&#x60;. |  -  |
**400** | Invalid URL. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **crawl_status_api**
> CrawlJobResponseDto crawl_status_api(id, offset=offset, limit=limit)

Get crawl status, progress, timing and pages

Get the status of a crawl: progress, timing, credits and its pages. While the crawl is `queued` or `running`, `totalPages` can still grow until `discoveryComplete` is `true`. Each page has a `contentUrl`, a temporary signed link to its content. The links stop working at `linkExpiresAt`; call this endpoint again for fresh ones. The pages are paged with `offset` and `limit`. `failedPages` counts pages that could not be scraped. Use `GET /crawl/{id}/errors` to see why.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.crawl_job_response_dto import CrawlJobResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    id = 'id_example' # str | The crawl `id` returned by `POST /crawl`.
    offset = 56 # int | Number of items to skip. Use it with `limit` to page through the results. (optional)
    limit = 56 # int | Number of items to return. Defaults to 50. (optional)

    try:
        # Get crawl status, progress, timing and pages
        api_response = api_instance.crawl_status_api(id, offset=offset, limit=limit)
        print("The response of ApiToolApi->crawl_status_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->crawl_status_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The crawl &#x60;id&#x60; returned by &#x60;POST /crawl&#x60;. | 
 **offset** | **int**| Number of items to skip. Use it with &#x60;limit&#x60; to page through the results. | [optional] 
 **limit** | **int**| Number of items to return. Defaults to 50. | [optional] 

### Return type

[**CrawlJobResponseDto**](CrawlJobResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Crawl status and pages. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **crawl_sync_api**
> CrawlSyncResponseDto crawl_sync_api(crawl_start_request_dto)

Crawl a small site and return page content in the same response

Crawl a website from a start URL and return every page as Markdown or HTML in the same response. Geekflare follows links and sitemaps from the start URL, fetches each page once, and handles JavaScript rendering, retries and proxies. It waits for the crawl to finish and returns up to 500 pages. If it runs out of time, you get the pages finished so far and `partial` is `true`. For larger sites use `POST /crawl`. Each page costs 0.25 credits without a browser or 1 credit with `renderJS`, plus more when a proxy is needed. Use [Map](/endpoint/map) first to see what a crawl would visit.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.crawl_start_request_dto import CrawlStartRequestDto
from geekflare_api.models.crawl_sync_response_dto import CrawlSyncResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    crawl_start_request_dto = {"url":"https://example.com","maxPages":20} # CrawlStartRequestDto | 

    try:
        # Crawl a small site and return page content in the same response
        api_response = api_instance.crawl_sync_api(crawl_start_request_dto)
        print("The response of ApiToolApi->crawl_sync_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->crawl_sync_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **crawl_start_request_dto** | [**CrawlStartRequestDto**](CrawlStartRequestDto.md)|  | 

### Return type

[**CrawlSyncResponseDto**](CrawlSyncResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Crawl result. &#x60;partial&#x60; is &#x60;true&#x60; when a limit cut the crawl short. |  -  |
**400** | Invalid URL. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **crawl_trace_api**
> CrawlTraceResponseDto crawl_trace_api(id, url)

Show how a URL was reached from the seed

Show how a URL was reached from the start URL: the chain of pages, seed first and the requested URL last. It shows the first link that led to each page, not every link. `found` is `false` if the URL is not part of the crawl.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.crawl_trace_response_dto import CrawlTraceResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    id = 'id_example' # str | The crawl `id` returned by `POST /crawl`.
    url = 'url_example' # str | The page URL to trace, URL-encoded. It must be one of the URLs in the crawl.

    try:
        # Show how a URL was reached from the seed
        api_response = api_instance.crawl_trace_api(id, url)
        print("The response of ApiToolApi->crawl_trace_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->crawl_trace_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The crawl &#x60;id&#x60; returned by &#x60;POST /crawl&#x60;. | 
 **url** | **str**| The page URL to trace, URL-encoded. It must be one of the URLs in the crawl. | 

### Return type

[**CrawlTraceResponseDto**](CrawlTraceResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | How the URL was reached. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **crawl_webhooks_api**
> WebhookDeliveriesResponseDto crawl_webhooks_api(id, offset=offset, limit=limit)

List webhook deliveries for a crawl

List every webhook delivery for a crawl: the event, whether it was delivered, how many attempts were made and the last error. Use it to debug a webhook endpoint. See the [Webhooks guide](/guides/webhooks) for the event types.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.webhook_deliveries_response_dto import WebhookDeliveriesResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    id = 'id_example' # str | The crawl `id` returned by `POST /crawl`.
    offset = 56 # int | Number of items to skip. Use it with `limit` to page through the results. (optional)
    limit = 56 # int | Number of items to return. Defaults to 50. (optional)

    try:
        # List webhook deliveries for a crawl
        api_response = api_instance.crawl_webhooks_api(id, offset=offset, limit=limit)
        print("The response of ApiToolApi->crawl_webhooks_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->crawl_webhooks_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The crawl &#x60;id&#x60; returned by &#x60;POST /crawl&#x60;. | 
 **offset** | **int**| Number of items to skip. Use it with &#x60;limit&#x60; to page through the results. | [optional] 
 **limit** | **int**| Number of items to return. Defaults to 50. | [optional] 

### Return type

[**WebhookDeliveriesResponseDto**](WebhookDeliveriesResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Webhook deliveries. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **dns_record**
> DnsRecordResponseDto dns_record(dns_record_dto)

Retrieve DNS records for a given domain

Look up A, AAAA, CNAME, MX, CAA, NS, SOA, SRV, and TXT records for any domain. Query every supported type in one call, or pass `types` to fetch only the ones you need.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.dns_record_dto import DnsRecordDto
from geekflare_api.models.dns_record_response_dto import DnsRecordResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    dns_record_dto = geekflare_api.DnsRecordDto() # DnsRecordDto | 

    try:
        # Retrieve DNS records for a given domain
        api_response = api_instance.dns_record(dns_record_dto)
        print("The response of ApiToolApi->dns_record:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->dns_record: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **dns_record_dto** | [**DnsRecordDto**](DnsRecordDto.md)|  | 

### Return type

[**DnsRecordResponseDto**](DnsRecordResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully retrieved DNS records |  -  |
**400** | Invalid URL. |  -  |
**500** | DNS lookup failed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **dns_sec**
> DnsSecResponseDto dns_sec(dns_sec_dto)

Check if DNSSEC is enabled for a domain

Check whether DNSSEC is properly configured and validating for a domain, helping you confirm protection against DNS spoofing and cache poisoning attacks.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.dns_sec_dto import DnsSecDto
from geekflare_api.models.dns_sec_response_dto import DnsSecResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    dns_sec_dto = geekflare_api.DnsSecDto() # DnsSecDto | 

    try:
        # Check if DNSSEC is enabled for a domain
        api_response = api_instance.dns_sec(dns_sec_dto)
        print("The response of ApiToolApi->dns_sec:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->dns_sec: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **dns_sec_dto** | [**DnsSecDto**](DnsSecDto.md)|  | 

### Return type

[**DnsSecResponseDto**](DnsSecResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | DNSSEC test result retrieved successfully |  -  |
**400** | Invalid URL. |  -  |
**500** | DNSSEC check failed. |  -  |
**502** | DNSSEC query failed. |  -  |
**504** | DNS server timed out. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **lighthouse**
> LighthouseResponseDto lighthouse(lighthouse_dto)

Run Lighthouse audit on a website

Run a Google Lighthouse audit for performance, SEO, accessibility, and best practices, with support for advanced flags via the `parameters` array.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.lighthouse_dto import LighthouseDto
from geekflare_api.models.lighthouse_response_dto import LighthouseResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    lighthouse_dto = geekflare_api.LighthouseDto() # LighthouseDto | 

    try:
        # Run Lighthouse audit on a website
        api_response = api_instance.lighthouse(lighthouse_dto)
        print("The response of ApiToolApi->lighthouse:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->lighthouse: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **lighthouse_dto** | [**LighthouseDto**](LighthouseDto.md)|  | 

### Return type

[**LighthouseResponseDto**](LighthouseResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully ran Lighthouse audit |  -  |
**400** | Invalid URL. |  -  |
**422** | Unable to connect to the target website. |  -  |
**500** | Lighthouse audit failed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **load_time**
> LoadTime200Response load_time(load_time_dto)

Measure the page load time for a given URL

Measure how long a webpage takes to fully load from a real browser. Pass `targetCountries` (up to 3 ISO country codes) to also test reachability from those locations via proxy alongside the default US server test, and compare results side by side.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.load_time200_response import LoadTime200Response
from geekflare_api.models.load_time_dto import LoadTimeDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    load_time_dto = {url=https://example.com} # LoadTimeDto | 

    try:
        # Measure the page load time for a given URL
        api_response = api_instance.load_time(load_time_dto)
        print("The response of ApiToolApi->load_time:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->load_time: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **load_time_dto** | [**LoadTimeDto**](LoadTimeDto.md)|  | 

### Return type

[**LoadTime200Response**](LoadTime200Response.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Load time retrieved successfully. Returns a single-location result by default, or a per-location breakdown when &#x60;targetCountries&#x60; is set. |  -  |
**400** | Invalid URL. |  -  |
**422** | Unable to connect to the target website. |  -  |
**500** | Failed to measure page load time. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **map_api**
> DiscoveryResponseDto map_api(discovery_request_dto)

Map the URLs of a website

List every URL on a website, with its HTTP status code and link depth, without fetching page content. URLs are found from links and sitemaps. The response includes `estimatedCredits`, the minimum cost of crawling the pages that load. Use it to see a site before you crawl it, find broken pages, or build a URL inventory. Waits for the map to finish and returns it in the same response. For large sites use `POST /map/async`. Costs 1 credit per 1,000 URLs.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.discovery_request_dto import DiscoveryRequestDto
from geekflare_api.models.discovery_response_dto import DiscoveryResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    discovery_request_dto = {"url":"https://example.com"} # DiscoveryRequestDto | 

    try:
        # Map the URLs of a website
        api_response = api_instance.map_api(discovery_request_dto)
        print("The response of ApiToolApi->map_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->map_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **discovery_request_dto** | [**DiscoveryRequestDto**](DiscoveryRequestDto.md)|  | 

### Return type

[**DiscoveryResponseDto**](DiscoveryResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Map completed successfully |  -  |
**400** | Invalid URL. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **map_async_api**
> DiscoveryJobResponseDto map_async_api(discovery_request_dto)

Start a map as a background job

Start a map as a background job and get a job `id` right away. Poll `GET /map/async/{id}` for the status and URLs, or pass `webhookUrl` to be notified when it finishes (see the Webhooks guide). The response includes a `webhookSecret`, shown once, when you pass a `webhookUrl`. Takes the same request body as `POST /map`.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.discovery_job_response_dto import DiscoveryJobResponseDto
from geekflare_api.models.discovery_request_dto import DiscoveryRequestDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    discovery_request_dto = {url=https://example.com} # DiscoveryRequestDto | 

    try:
        # Start a map as a background job
        api_response = api_instance.map_async_api(discovery_request_dto)
        print("The response of ApiToolApi->map_async_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->map_async_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **discovery_request_dto** | [**DiscoveryRequestDto**](DiscoveryRequestDto.md)|  | 

### Return type

[**DiscoveryJobResponseDto**](DiscoveryJobResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Map job queued |  -  |
**400** | Invalid URL. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **map_async_status_api**
> DiscoveryJobResponseDto map_async_status_api(id)

Get map job status/result

Get the status of a map job started with `POST /map/async`. While the job is `queued` or `running` the response has no URLs. Once it is `completed`, it lists the discovered URLs, `estimatedCredits`, and the `credits` charged.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.discovery_job_response_dto import DiscoveryJobResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    id = 'id_example' # str | The job `id` returned by `POST /map/async`.

    try:
        # Get map job status/result
        api_response = api_instance.map_async_status_api(id)
        print("The response of ApiToolApi->map_async_status_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->map_async_status_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The job &#x60;id&#x60; returned by &#x60;POST /map/async&#x60;. | 

### Return type

[**DiscoveryJobResponseDto**](DiscoveryJobResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Job status/result |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **meta_scrape**
> MetaScrapeResponseDto meta_scrape(meta_scrape_dto)

Scrape a webpage meta with custom options

Extract a page's meta tags, Open Graph, and Twitter Card data like title, description, canonical URL, images, and more without scraping the full page body.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.meta_scrape_dto import MetaScrapeDto
from geekflare_api.models.meta_scrape_response_dto import MetaScrapeResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    meta_scrape_dto = geekflare_api.MetaScrapeDto() # MetaScrapeDto | 

    try:
        # Scrape a webpage meta with custom options
        api_response = api_instance.meta_scrape(meta_scrape_dto)
        print("The response of ApiToolApi->meta_scrape:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->meta_scrape: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **meta_scrape_dto** | [**MetaScrapeDto**](MetaScrapeDto.md)|  | 

### Return type

[**MetaScrapeResponseDto**](MetaScrapeResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully scraped webpage meta |  -  |
**400** | Invalid URL. |  -  |
**422** | No metadata found. |  -  |
**500** | Crawling failed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **mixed_content**
> MixedContentResponseDto mixed_content(mixed_content_dto)

Check for mixed content on a site

Scan an HTTPS page for insecure HTTP resources like images, scripts, or stylesheets that trigger browser security warnings and break the padlock icon.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.mixed_content_dto import MixedContentDto
from geekflare_api.models.mixed_content_response_dto import MixedContentResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    mixed_content_dto = geekflare_api.MixedContentDto() # MixedContentDto | 

    try:
        # Check for mixed content on a site
        api_response = api_instance.mixed_content(mixed_content_dto)
        print("The response of ApiToolApi->mixed_content:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->mixed_content: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **mixed_content_dto** | [**MixedContentDto**](MixedContentDto.md)|  | 

### Return type

[**MixedContentResponseDto**](MixedContentResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Site status retrieved successfully |  -  |
**400** | Invalid URL. |  -  |
**422** | Unable to connect to the target website. |  -  |
**500** | Failed to check for mixed content. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **mtr**
> MtrResponseDto mtr(mtr_dto)

Perform MTR (My Traceroute) network diagnostic test

Run a My Traceroute (MTR) diagnostic between Geekflare and a target host, combining traceroute and ping to show packet loss and latency at each network hop.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.mtr_dto import MtrDto
from geekflare_api.models.mtr_response_dto import MtrResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    mtr_dto = geekflare_api.MtrDto() # MtrDto | 

    try:
        # Perform MTR (My Traceroute) network diagnostic test
        api_response = api_instance.mtr(mtr_dto)
        print("The response of ApiToolApi->mtr:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->mtr: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **mtr_dto** | [**MtrDto**](MtrDto.md)|  | 

### Return type

[**MtrResponseDto**](MtrResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | MTR test completed successfully |  -  |
**400** | Invalid URL. |  -  |
**500** | MTR is not installed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **open_ports**
> OpenPortResponseDto open_ports(open_port_dto)

Scan a website for open ports

Scan a domain or IP for open TCP ports, either across the top N most common ports or a custom range you specify, with optional service/version detection on the ports found open. Useful for surface-level network security audits and exposure checks.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.open_port_dto import OpenPortDto
from geekflare_api.models.open_port_response_dto import OpenPortResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    open_port_dto = {url=https://example.com} # OpenPortDto | 

    try:
        # Scan a website for open ports
        api_response = api_instance.open_ports(open_port_dto)
        print("The response of ApiToolApi->open_ports:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->open_ports: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **open_port_dto** | [**OpenPortDto**](OpenPortDto.md)|  | 

### Return type

[**OpenPortResponseDto**](OpenPortResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Open ports retrieved successfully |  -  |
**400** | Invalid URL. |  -  |
**408** | Port scan timed out. |  -  |
**500** | Port scan failed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **ping**
> PingResponseDto ping(ping_dto)

Perform ICMP Ping test on a given URL or IP

Send ICMP ping requests to a URL or IP and return latency, packet loss, and round-trip time statistics — useful for quick reachability and network health checks.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.ping_dto import PingDto
from geekflare_api.models.ping_response_dto import PingResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    ping_dto = geekflare_api.PingDto() # PingDto | 

    try:
        # Perform ICMP Ping test on a given URL or IP
        api_response = api_instance.ping(ping_dto)
        print("The response of ApiToolApi->ping:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->ping: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **ping_dto** | [**PingDto**](PingDto.md)|  | 

### Return type

[**PingResponseDto**](PingResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Ping test completed successfully |  -  |
**400** | Invalid URL. |  -  |
**504** | Host is unreachable. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **redirect_check**
> RedirectCheckResponseDto redirect_check(redirect_check_dto)

Check the redirection chain of a given URL

Trace the full redirect chain of a URL, including every intermediate hop, status code, and the final destination. Useful for auditing SEO redirects and link rot.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.redirect_check_dto import RedirectCheckDto
from geekflare_api.models.redirect_check_response_dto import RedirectCheckResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    redirect_check_dto = geekflare_api.RedirectCheckDto() # RedirectCheckDto | 

    try:
        # Check the redirection chain of a given URL
        api_response = api_instance.redirect_check(redirect_check_dto)
        print("The response of ApiToolApi->redirect_check:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->redirect_check: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **redirect_check_dto** | [**RedirectCheckDto**](RedirectCheckDto.md)|  | 

### Return type

[**RedirectCheckResponseDto**](RedirectCheckResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully retrieved redirect chain |  -  |
**400** | Invalid URL. |  -  |
**429** | Too many redirects. |  -  |
**500** | Redirect check failed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **screenshot**
> ScreenshotResponseDto screenshot(screenshot_dto)

Capture a full-page screenshot of a website

Capture a pixel-perfect screenshot of any URL as PNG, JPEG, or WebP. Supports full-page capture, device emulation, custom viewports, and CAPTCHA/cookie-banner bypass.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.screenshot_dto import ScreenshotDto
from geekflare_api.models.screenshot_response_dto import ScreenshotResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    screenshot_dto = geekflare_api.ScreenshotDto() # ScreenshotDto | 

    try:
        # Capture a full-page screenshot of a website
        api_response = api_instance.screenshot(screenshot_dto)
        print("The response of ApiToolApi->screenshot:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->screenshot: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **screenshot_dto** | [**ScreenshotDto**](ScreenshotDto.md)|  | 

### Return type

[**ScreenshotResponseDto**](ScreenshotResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully captured screenshot |  -  |
**400** | Invalid URL. |  -  |
**422** | Unable to connect to the target website. |  -  |
**500** | Screenshot generation failed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search**
> Search200Response search(search_request_dto)

Search API for AI Agents & LLMs

Search the web, news, or images and get structured results with ads and HTML noise removed, as JSON, Markdown, or HTML.

Choose a mode:
- **Standard search** — web, news, or image results, with optional time, category, domain, city, and device filters.
- **Search with scrape** — set `scrape: true` to include the full content of the top result pages.
- **Grounded answer** — set `groundedAnswer: true` for an AI-synthesized answer with citations.
- **SERP** — set `serp: true` for the full Google results page (organic results, ads, related searches, People Also Ask).

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.search200_response import Search200Response
from geekflare_api.models.search_request_dto import SearchRequestDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    search_request_dto = {"query":"best running shoes"} # SearchRequestDto | 

    try:
        # Search API for AI Agents & LLMs
        api_response = api_instance.search(search_request_dto)
        print("The response of ApiToolApi->search:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->search: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_request_dto** | [**SearchRequestDto**](SearchRequestDto.md)|  | 

### Return type

[**Search200Response**](Search200Response.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Search results (format depends on request) |  -  |
**400** | Invalid URL. |  -  |
**422** | Unable to connect to the target website. |  -  |
**500** | Search failed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **site_status**
> SiteStatusResponseDto site_status(site_status_dto)

Check if a site is up or down

Check whether a website is reachable and returns a successful HTTP response. Ideal for uptime monitoring and pre-flight checks before running other tests.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.site_status_dto import SiteStatusDto
from geekflare_api.models.site_status_response_dto import SiteStatusResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    site_status_dto = geekflare_api.SiteStatusDto() # SiteStatusDto | 

    try:
        # Check if a site is up or down
        api_response = api_instance.site_status(site_status_dto)
        print("The response of ApiToolApi->site_status:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->site_status: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **site_status_dto** | [**SiteStatusDto**](SiteStatusDto.md)|  | 

### Return type

[**SiteStatusResponseDto**](SiteStatusResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Site status retrieved successfully |  -  |
**400** | Invalid URL. |  -  |
**429** | Too many redirects. |  -  |
**500** | Site status check failed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **tls_scan**
> TlsScanResponseDto tls_scan(tls_scan_dto)

Perform TLS scan for a given domain

Inspect a domain's TLS/SSL configuration, including which protocol versions are supported (from the deprecated and insecure SSLv2/SSLv3 through TLS 1.3) and certificate details, to catch expiring certificates and outdated, insecure configurations.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.tls_scan_dto import TlsScanDto
from geekflare_api.models.tls_scan_response_dto import TlsScanResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    tls_scan_dto = geekflare_api.TlsScanDto() # TlsScanDto | 

    try:
        # Perform TLS scan for a given domain
        api_response = api_instance.tls_scan(tls_scan_dto)
        print("The response of ApiToolApi->tls_scan:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->tls_scan: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tls_scan_dto** | [**TlsScanDto**](TlsScanDto.md)|  | 

### Return type

[**TlsScanResponseDto**](TlsScanResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully retrieved TLS scan information |  -  |
**400** | Invalid URL. |  -  |
**422** | TLS handshake failed. |  -  |
**500** | TLS scan failed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **url2_pdf**
> Url2PdfResponseDto url2_pdf(url2_pdf_dto)

Capture a full-page Url2Pdf of a website

Convert any URL into a downloadable PDF document, with control over page orientation, margins, and scale. Useful for archiving pages or generating reports.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.url2_pdf_dto import Url2PdfDto
from geekflare_api.models.url2_pdf_response_dto import Url2PdfResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    url2_pdf_dto = geekflare_api.Url2PdfDto() # Url2PdfDto | 

    try:
        # Capture a full-page Url2Pdf of a website
        api_response = api_instance.url2_pdf(url2_pdf_dto)
        print("The response of ApiToolApi->url2_pdf:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->url2_pdf: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **url2_pdf_dto** | [**Url2PdfDto**](Url2PdfDto.md)|  | 

### Return type

[**Url2PdfResponseDto**](Url2PdfResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully captured Url2Pdf |  -  |
**400** | Invalid URL. |  -  |
**422** | Unable to connect to the target website. |  -  |
**500** | PDF conversion failed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **web_scrape**
> WebScrapeResponseDto web_scrape(web_scrape_dto)

Scrape a webpage with custom options

Fetch a page and return content as Markdown, HTML, JSON, or plain text. Automatically detects whether JavaScript rendering is needed, with optional stealth mode, proxy routing (`proxyCountry`, with optional `proxyMode` control), CSS/XPath field extraction, and ready-made `product`/`contact` extraction templates.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.web_scrape_dto import WebScrapeDto
from geekflare_api.models.web_scrape_response_dto import WebScrapeResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    web_scrape_dto = {"url":"https://example.com"} # WebScrapeDto | 

    try:
        # Scrape a webpage with custom options
        api_response = api_instance.web_scrape(web_scrape_dto)
        print("The response of ApiToolApi->web_scrape:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->web_scrape: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **web_scrape_dto** | [**WebScrapeDto**](WebScrapeDto.md)|  | 

### Return type

[**WebScrapeResponseDto**](WebScrapeResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successfully scraped webpage |  -  |
**400** | Invalid URL. |  -  |
**422** | Unable to connect to the target website. |  -  |
**500** | Crawling failed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **web_scrape_async_cancel_api**
> WebScrapeAsyncJobResponseDto web_scrape_async_cancel_api(id)

Cancel an async scrape job

Cancel a job that has not finished. URLs that already finished stay available. Returns the job with the status `cancelled`.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.web_scrape_async_job_response_dto import WebScrapeAsyncJobResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    id = 'id_example' # str | The job `id` returned by `POST /webscraping/async`.

    try:
        # Cancel an async scrape job
        api_response = api_instance.web_scrape_async_cancel_api(id)
        print("The response of ApiToolApi->web_scrape_async_cancel_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->web_scrape_async_cancel_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The job &#x60;id&#x60; returned by &#x60;POST /webscraping/async&#x60;. | 

### Return type

[**WebScrapeAsyncJobResponseDto**](WebScrapeAsyncJobResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The cancelled job. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **web_scrape_async_download_api**
> WebScrapeAsyncArchiveResponseDto web_scrape_async_download_api(id, retry=retry)

Get a ZIP of the scraped results

Get a temporary link to a ZIP of the scraped results. The ZIP is built the first time you ask: the response is `202` with the status `building`, so call again shortly. When the status is `ready`, download the file from `downloadUrl` before `linkExpiresAt`; call this endpoint again for a fresh link. After the retention period (`availableUntil`) the ZIP is deleted and the endpoint answers `410`.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.web_scrape_async_archive_response_dto import WebScrapeAsyncArchiveResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    id = 'id_example' # str | The job `id` returned by `POST /webscraping/async`.
    retry = True # bool | Set to `true` to rebuild the ZIP after a failed build. (optional)

    try:
        # Get a ZIP of the scraped results
        api_response = api_instance.web_scrape_async_download_api(id, retry=retry)
        print("The response of ApiToolApi->web_scrape_async_download_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->web_scrape_async_download_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The job &#x60;id&#x60; returned by &#x60;POST /webscraping/async&#x60;. | 
 **retry** | **bool**| Set to &#x60;true&#x60; to rebuild the ZIP after a failed build. | [optional] 

### Return type

[**WebScrapeAsyncArchiveResponseDto**](WebScrapeAsyncArchiveResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The ZIP is ready. |  -  |
**202** | Archive is being built. Call again shortly. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **web_scrape_async_start_api**
> WebScrapeAsyncJobResponseDto web_scrape_async_start_api(web_scrape_async_request_dto, idempotency_key=idempotency_key)

Scrape a list of URLs in the background

Scrape a list of URLs in the background. It starts a job for up to 10,000 URLs and returns its `id` right away, so you don't wait for the pages. The scrape options (such as `format`, `renderJS`, the proxy settings, `extractionMode` and `aiPrompt`) apply to every URL. Duplicates are removed and not charged. Invalid URLs are skipped and listed in `invalidUrls`; the job is rejected only if no URL is valid. Each successful URL costs the same as one `POST /webscraping` call; failed URLs are free. Track the job with `GET /webscraping/async/{id}`, or pass `webhookUrl` to be notified as it runs. If you pass `webhookUrl`, the response includes `webhookSecret` once, so store it. Send an `Idempotency-Key` header so that retrying a request does not start, and charge, a second job.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.web_scrape_async_job_response_dto import WebScrapeAsyncJobResponseDto
from geekflare_api.models.web_scrape_async_request_dto import WebScrapeAsyncRequestDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    web_scrape_async_request_dto = {"urls":["https://example.com/products/1","https://example.com/products/2"],"format":["markdown"]} # WebScrapeAsyncRequestDto | 
    idempotency_key = 'idempotency_key_example' # str | A retried submit with the same key returns the first job instead of starting and charging a second one. (optional)

    try:
        # Scrape a list of URLs in the background
        api_response = api_instance.web_scrape_async_start_api(web_scrape_async_request_dto, idempotency_key=idempotency_key)
        print("The response of ApiToolApi->web_scrape_async_start_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->web_scrape_async_start_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **web_scrape_async_request_dto** | [**WebScrapeAsyncRequestDto**](WebScrapeAsyncRequestDto.md)|  | 
 **idempotency_key** | **str**| A retried submit with the same key returns the first job instead of starting and charging a second one. | [optional] 

### Return type

[**WebScrapeAsyncJobResponseDto**](WebScrapeAsyncJobResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Job queued. Track it with &#x60;GET /webscraping/async/{id}&#x60;. |  -  |
**400** | Invalid URL. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **web_scrape_async_status_api**
> WebScrapeAsyncJobResponseDto web_scrape_async_status_api(id, offset=offset, limit=limit)

Get the status and per-URL results of an async scrape job

Get the status of an async scrape job: the counts, the credits, `expiresAt`, and a page of per-URL results. Each result has a `contentUrl`, a temporary signed link to the JSON result of that URL (`url`, `meta`, `data`, `aiResult` and `responseInfo`). The links stop working at `linkExpiresAt`; call this endpoint again for fresh ones. The results are paged with `offset` and `limit`. `failedUrls` counts URLs that could not be scraped, and each of those has an `error`.

### Example

* Api Key Authentication (x-api-key):

```python
import geekflare_api
from geekflare_api.models.web_scrape_async_job_response_dto import WebScrapeAsyncJobResponseDto
from geekflare_api.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.geekflare.com
# See configuration.py for a list of all supported configuration parameters.
configuration = geekflare_api.Configuration(
    host = "https://api.geekflare.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: x-api-key
configuration.api_key['x-api-key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['x-api-key'] = 'Bearer'

# Enter a context with an instance of the API client
with geekflare_api.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = geekflare_api.ApiToolApi(api_client)
    id = 'id_example' # str | The job `id` returned by `POST /webscraping/async`.
    offset = 56 # int | Number of results to skip. Use it with `limit` to page through the results. (optional)
    limit = 56 # int | Number of items to return. Defaults to 50. (optional)

    try:
        # Get the status and per-URL results of an async scrape job
        api_response = api_instance.web_scrape_async_status_api(id, offset=offset, limit=limit)
        print("The response of ApiToolApi->web_scrape_async_status_api:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApiToolApi->web_scrape_async_status_api: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The job &#x60;id&#x60; returned by &#x60;POST /webscraping/async&#x60;. | 
 **offset** | **int**| Number of results to skip. Use it with &#x60;limit&#x60; to page through the results. | [optional] 
 **limit** | **int**| Number of items to return. Defaults to 50. | [optional] 

### Return type

[**WebScrapeAsyncJobResponseDto**](WebScrapeAsyncJobResponseDto.md)

### Authorization

[x-api-key](../README.md#x-api-key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Job status and results. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

