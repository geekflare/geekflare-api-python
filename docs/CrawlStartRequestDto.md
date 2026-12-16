# CrawlStartRequestDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | Where the crawl starts. Any public URL, or a sitemap URL to crawl every page in it. | 
**max_depth** | **float** | How many links away from the start URL to follow. The start URL is depth 0, so &#x60;0&#x60; crawls only that page. | [optional] [default to 3]
**max_pages** | **float** | The most pages to crawl. Up to 500 for &#x60;POST /crawl/sync&#x60; and up to 10,000 for &#x60;POST /crawl&#x60;. Discovery stops once this many pages are found and the crawl is marked partial. | [optional] [default to 500]
**include_external** | **bool** | Follow links to other domains. | [optional] [default to False]
**allow_patterns** | **List[str]** | Only crawl URLs that match one of these patterns, for example &#x60;/docs/*&#x60;. | [optional] 
**deny_patterns** | **List[str]** | Skip URLs that match one of these patterns, for example &#x60;/tag/*&#x60; or &#x60;/login&#x60;. | [optional] 
**timeout** | **float** | Seconds to wait before returning the pages finished so far. The result is then marked &#x60;partial&#x60;. | [optional] [default to 99]
**webhook_url** | **str** | HTTPS URL that receives job events. Only used by &#x60;POST /crawl&#x60;. See the [Webhooks guide](/guides/webhooks). | [optional] 
**device** | **str** | Device type to emulate. Defaults to desktop. | [optional] [default to 'desktop']
**block_ads** | **bool** | Whether to block ads | [optional] [default to True]
**render_js** | **bool** | Render pages in a headless browser. Set to &#x60;false&#x60; for static sites: it is faster and costs less per page. | [optional] [default to True]
**proxy_country** | **str** | Country code (ISO alpha-2) to crawl through a proxy in, for example &#x60;us&#x60;. Pages that succeed through a proxy cost extra credits. | [optional] 
**format** | **str** | Output format of each page. | [optional] [default to 'markdown']
**max_retries** | **float** | Retries per page before it is counted as failed | [optional] [default to 1]
**proxy_mode** | **str** | &#x60;auto&#x60; uses a proxy only for pages that block the crawler. &#x60;true&#x60; always uses one. &#x60;false&#x60; never does. Pages that succeed through a proxy cost extra credits. | [optional] [default to 'false']
**webhook_events** | **List[str]** | Which events to send to &#x60;webhookUrl&#x60;. Defaults to &#x60;crawl.started&#x60;, &#x60;crawl.on_hold&#x60;, &#x60;crawl.resumed&#x60;, &#x60;crawl.completed&#x60;, &#x60;crawl.failed&#x60; and &#x60;crawl.cancelled&#x60;. Add &#x60;crawl.page&#x60; for one call per page. | [optional] 
**sitemap** | **str** | How sitemaps are used. \&quot;include\&quot; reads the sitemap (from robots.txt, else /sitemap.xml) and follows links, merging both. \&quot;skip\&quot; only follows links. \&quot;only\&quot; uses the sitemap and does not follow links. Needs maxDepth of 1 or more. | [optional] [default to 'include']

## Example

```python
from geekflare_api.models.crawl_start_request_dto import CrawlStartRequestDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlStartRequestDto from a JSON string
crawl_start_request_dto_instance = CrawlStartRequestDto.from_json(json)
# print the JSON string representation of the object
print(CrawlStartRequestDto.to_json())

# convert the object into a dict
crawl_start_request_dto_dict = crawl_start_request_dto_instance.to_dict()
# create an instance of CrawlStartRequestDto from a dict
crawl_start_request_dto_from_dict = CrawlStartRequestDto.from_dict(crawl_start_request_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


