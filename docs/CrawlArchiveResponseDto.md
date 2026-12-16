# CrawlArchiveResponseDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**status** | **str** |  | 
**download_url** | **object** |  | [optional] 
**link_expires_at** | **object** |  | [optional] 
**available_until** | **object** |  | [optional] 
**size_bytes** | **object** |  | [optional] 
**error** | **object** |  | [optional] 

## Example

```python
from geekflare_api.models.crawl_archive_response_dto import CrawlArchiveResponseDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlArchiveResponseDto from a JSON string
crawl_archive_response_dto_instance = CrawlArchiveResponseDto.from_json(json)
# print the JSON string representation of the object
print(CrawlArchiveResponseDto.to_json())

# convert the object into a dict
crawl_archive_response_dto_dict = crawl_archive_response_dto_instance.to_dict()
# create an instance of CrawlArchiveResponseDto from a dict
crawl_archive_response_dto_from_dict = CrawlArchiveResponseDto.from_dict(crawl_archive_response_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


