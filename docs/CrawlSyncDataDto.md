# CrawlSyncDataDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pages** | [**List[CrawlSyncPageDto]**](CrawlSyncPageDto.md) |  | 
**total_discovered** | **float** |  | 
**completed_pages** | **float** |  | 
**failed_pages** | **float** |  | 
**elapsed_seconds** | **float** |  | 
**partial** | **bool** | True if the page cap, discovery budget, sync time budget or credit balance cut the crawl short | 
**estimated_credits** | **float** |  | 
**credits_consumed** | **float** | Credits charged for this crawl, including proxy surcharges | 

## Example

```python
from geekflare_api.models.crawl_sync_data_dto import CrawlSyncDataDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlSyncDataDto from a JSON string
crawl_sync_data_dto_instance = CrawlSyncDataDto.from_json(json)
# print the JSON string representation of the object
print(CrawlSyncDataDto.to_json())

# convert the object into a dict
crawl_sync_data_dto_dict = crawl_sync_data_dto_instance.to_dict()
# create an instance of CrawlSyncDataDto from a dict
crawl_sync_data_dto_from_dict = CrawlSyncDataDto.from_dict(crawl_sync_data_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


