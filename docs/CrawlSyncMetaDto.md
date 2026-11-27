# CrawlSyncMetaDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**max_depth** | **float** |  | 
**max_pages** | **float** |  | 
**include_external** | **bool** |  | 
**format** | **str** |  | 
**test** | [**TestMetaDto**](TestMetaDto.md) | Test details object | 

## Example

```python
from geekflare_api.models.crawl_sync_meta_dto import CrawlSyncMetaDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlSyncMetaDto from a JSON string
crawl_sync_meta_dto_instance = CrawlSyncMetaDto.from_json(json)
# print the JSON string representation of the object
print(CrawlSyncMetaDto.to_json())

# convert the object into a dict
crawl_sync_meta_dto_dict = crawl_sync_meta_dto_instance.to_dict()
# create an instance of CrawlSyncMetaDto from a dict
crawl_sync_meta_dto_from_dict = CrawlSyncMetaDto.from_dict(crawl_sync_meta_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


