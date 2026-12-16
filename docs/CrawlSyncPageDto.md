# CrawlSyncPageDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**status** | **str** |  | 
**depth** | **float** |  | 
**http_status_code** | **object** |  | [optional] 
**content_url** | **object** |  | [optional] 
**duration_ms** | **object** |  | [optional] 
**error** | **object** |  | [optional] 
**proxy_used** | **bool** | Whether a proxy was needed to scrape this page | [optional] 
**credits** | **float** | Credits charged for this page | [optional] 
**content** | **object** |  | [optional] 

## Example

```python
from geekflare_api.models.crawl_sync_page_dto import CrawlSyncPageDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlSyncPageDto from a JSON string
crawl_sync_page_dto_instance = CrawlSyncPageDto.from_json(json)
# print the JSON string representation of the object
print(CrawlSyncPageDto.to_json())

# convert the object into a dict
crawl_sync_page_dto_dict = crawl_sync_page_dto_instance.to_dict()
# create an instance of CrawlSyncPageDto from a dict
crawl_sync_page_dto_from_dict = CrawlSyncPageDto.from_dict(crawl_sync_page_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


