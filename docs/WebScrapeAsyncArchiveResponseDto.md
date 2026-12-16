# WebScrapeAsyncArchiveResponseDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**status** | **str** |  | 
**download_url** | **object** |  | [optional] 
**link_expires_at** | **datetime** | When downloadUrl stops working. Call the endpoint again for a fresh link. | [optional] 
**available_until** | **datetime** | When the ZIP is deleted: the end of the retention period. After it the endpoint answers 410. | [optional] 
**size_bytes** | **object** |  | [optional] 
**error** | **object** |  | [optional] 

## Example

```python
from geekflare_api.models.web_scrape_async_archive_response_dto import WebScrapeAsyncArchiveResponseDto

# TODO update the JSON string below
json = "{}"
# create an instance of WebScrapeAsyncArchiveResponseDto from a JSON string
web_scrape_async_archive_response_dto_instance = WebScrapeAsyncArchiveResponseDto.from_json(json)
# print the JSON string representation of the object
print(WebScrapeAsyncArchiveResponseDto.to_json())

# convert the object into a dict
web_scrape_async_archive_response_dto_dict = web_scrape_async_archive_response_dto_instance.to_dict()
# create an instance of WebScrapeAsyncArchiveResponseDto from a dict
web_scrape_async_archive_response_dto_from_dict = WebScrapeAsyncArchiveResponseDto.from_dict(web_scrape_async_archive_response_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


