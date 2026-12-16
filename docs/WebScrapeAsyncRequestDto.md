# WebScrapeAsyncRequestDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**device** | **str** | Device type to emulate. Defaults to desktop. | [optional] [default to 'desktop']
**block_ads** | **bool** | Whether to block ads | [optional] [default to True]
**render_js** | **bool** | Whether to render JavaScript. If omitted, rendering is automatic: the page is fetched without a browser first, and JavaScript is only rendered if the page needs it. Set explicitly to true or false to force rendering on or off. | [optional] 
**proxy_mode** | [**WebScrapeDtoProxyMode**](WebScrapeDtoProxyMode.md) |  | [optional] 
**proxy_country** | **str** | Country code (ISO alpha-2) to route the request through a proxy in. Can be used on its own — &#x60;proxyMode&#x60; is not required. Combine it with &#x60;proxyMode&#x60; if you want control over when the proxy is used. | [optional] 
**format** | **List[str]** | Format(s) of the scraped result. Comma-separated or array. Defaults to html-llm. markdown is recommended for most use cases. | [optional] [default to [html-llm]]
**file_output** | **bool** | Whether to get response in file format | [optional] [default to False]
**stealth** | **bool** | Enable stealth mode to bypass basic bot detection (removes webdriver signals, patches navigator properties) | [optional] [default to False]
**wait_time** | **float** | Seconds to wait after page load before capturing content. Helps bypass lazy-loaded content and bot checks. | [optional] [default to 0]
**include_response_info** | **bool** | Include the target site&#39;s status code, the response headers of the final URL, the redirect chain and the final URL in a &#x60;responseInfo&#x60; field of the response. The page is always fetched with a browser navigation so the real status code and headers can be captured. This is separate from &#x60;renderJS&#x60;, which only controls whether JavaScript is executed, so &#x60;meta.renderJS&#x60; can still be &#x60;false&#x60;. When the unblocker fallback is used, headers come from the unblocker and no redirect chain is available. | [optional] [default to False]
**extraction_mode** | **str** | Extraction mode. JSON output is used automatically when an extraction mode is requested — you don&#39;t need to set &#x60;format&#x60; to &#x60;json&#x60;. Set to &#x60;template&#x60; to use a ready-made extraction template instead of a custom schema — see the &#x60;template&#x60; field. | [optional] [default to 'default']
**template** | **str** | Extraction template to use when extractionMode is &#x60;template&#x60; (ignored otherwise, and has no effect unless extractionMode is set to &#x60;template&#x60;). Accepts &#x60;product&#x60; (extracts product info: title, brand, pricing, availability, images, ratings) or &#x60;contact&#x60; (extracts contact info: company, locations, emails, phones, social profiles). | [optional] 
**extraction_schema** | [**ExtractionSchemaDto**](ExtractionSchemaDto.md) | Extraction schema (optional in default mode, required in css/xpath) | [optional] 
**ai_prompt** | [**WebScrapeDtoAiPrompt**](WebScrapeDtoAiPrompt.md) |  | [optional] 
**urls** | **List[str]** | URLs to scrape. One URL is a list of one. Duplicates are removed and not charged. Invalid URLs are skipped and listed in &#x60;invalidUrls&#x60;; the job is rejected only if no URL is valid. Every other option applies to every URL. | 
**webhook_url** | **str** | HTTPS URL that receives signed job events. See the [Webhooks guide](/guides/webhooks). | [optional] 
**webhook_events** | **List[str]** | Which events to send to &#x60;webhookUrl&#x60;. Defaults to &#x60;webscraping.started&#x60;, &#x60;webscraping.on_hold&#x60;, &#x60;webscraping.resumed&#x60;, &#x60;webscraping.completed&#x60;, &#x60;webscraping.failed&#x60; and &#x60;webscraping.cancelled&#x60;. Add &#x60;webscraping.page&#x60; for one call per URL. | [optional] 

## Example

```python
from geekflare_api.models.web_scrape_async_request_dto import WebScrapeAsyncRequestDto

# TODO update the JSON string below
json = "{}"
# create an instance of WebScrapeAsyncRequestDto from a JSON string
web_scrape_async_request_dto_instance = WebScrapeAsyncRequestDto.from_json(json)
# print the JSON string representation of the object
print(WebScrapeAsyncRequestDto.to_json())

# convert the object into a dict
web_scrape_async_request_dto_dict = web_scrape_async_request_dto_instance.to_dict()
# create an instance of WebScrapeAsyncRequestDto from a dict
web_scrape_async_request_dto_from_dict = WebScrapeAsyncRequestDto.from_dict(web_scrape_async_request_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


