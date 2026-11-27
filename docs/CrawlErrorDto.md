# CrawlErrorDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**depth** | **float** |  | 
**error_type** | **object** |  | 
**error_message** | **object** |  | 
**http_status_code** | **object** |  | [optional] 
**retry_count** | **float** |  | 
**proxy_used** | **bool** |  | 
**duration_ms** | **object** |  | [optional] 
**failed_at** | **object** |  | [optional] 

## Example

```python
from geekflare_api.models.crawl_error_dto import CrawlErrorDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlErrorDto from a JSON string
crawl_error_dto_instance = CrawlErrorDto.from_json(json)
# print the JSON string representation of the object
print(CrawlErrorDto.to_json())

# convert the object into a dict
crawl_error_dto_dict = crawl_error_dto_instance.to_dict()
# create an instance of CrawlErrorDto from a dict
crawl_error_dto_from_dict = CrawlErrorDto.from_dict(crawl_error_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


