# WebScrapeAsyncInvalidUrlDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**reason** | **str** | Why the URL was skipped. | 

## Example

```python
from geekflare_api.models.web_scrape_async_invalid_url_dto import WebScrapeAsyncInvalidUrlDto

# TODO update the JSON string below
json = "{}"
# create an instance of WebScrapeAsyncInvalidUrlDto from a JSON string
web_scrape_async_invalid_url_dto_instance = WebScrapeAsyncInvalidUrlDto.from_json(json)
# print the JSON string representation of the object
print(WebScrapeAsyncInvalidUrlDto.to_json())

# convert the object into a dict
web_scrape_async_invalid_url_dto_dict = web_scrape_async_invalid_url_dto_instance.to_dict()
# create an instance of WebScrapeAsyncInvalidUrlDto from a dict
web_scrape_async_invalid_url_dto_from_dict = WebScrapeAsyncInvalidUrlDto.from_dict(web_scrape_async_invalid_url_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


