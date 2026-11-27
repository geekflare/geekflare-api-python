# CrawlSyncResponseDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**timestamp** | **float** | Timestamp of the request in milliseconds | 
**api_status** | **str** | API status message | 
**api_code** | **float** | API status code | 
**message** | **str** |  | 
**meta** | [**CrawlSyncMetaDto**](CrawlSyncMetaDto.md) |  | 
**data** | [**CrawlSyncDataDto**](CrawlSyncDataDto.md) |  | 

## Example

```python
from geekflare_api.models.crawl_sync_response_dto import CrawlSyncResponseDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlSyncResponseDto from a JSON string
crawl_sync_response_dto_instance = CrawlSyncResponseDto.from_json(json)
# print the JSON string representation of the object
print(CrawlSyncResponseDto.to_json())

# convert the object into a dict
crawl_sync_response_dto_dict = crawl_sync_response_dto_instance.to_dict()
# create an instance of CrawlSyncResponseDto from a dict
crawl_sync_response_dto_from_dict = CrawlSyncResponseDto.from_dict(crawl_sync_response_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


