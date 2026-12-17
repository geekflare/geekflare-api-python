# WebScrapeAsyncResultDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**status** | **str** |  | 
**content_url** | **str** | Temporary signed link to the JSON result of this URL ({ url, meta, data, aiResult, responseInfo }). Call GET /webscraping/async/{id} again for a fresh link. Null once the content has expired. | [optional] 
**duration_ms** | **float** |  | [optional] 
**error** | **str** |  | [optional] 
**proxy_used** | **bool** | Whether a proxy was needed for this URL | [optional] 
**credits** | **float** | Credits charged for this URL. Failed URLs are free. | [optional] 

## Example

```python
from geekflare_api.models.web_scrape_async_result_dto import WebScrapeAsyncResultDto

# TODO update the JSON string below
json = "{}"
# create an instance of WebScrapeAsyncResultDto from a JSON string
web_scrape_async_result_dto_instance = WebScrapeAsyncResultDto.from_json(json)
# print the JSON string representation of the object
print(WebScrapeAsyncResultDto.to_json())

# convert the object into a dict
web_scrape_async_result_dto_dict = web_scrape_async_result_dto_instance.to_dict()
# create an instance of WebScrapeAsyncResultDto from a dict
web_scrape_async_result_dto_from_dict = WebScrapeAsyncResultDto.from_dict(web_scrape_async_result_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


