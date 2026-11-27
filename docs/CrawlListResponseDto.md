# CrawlListResponseDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[CrawlJobResponseDto]**](CrawlJobResponseDto.md) |  | 
**pagination** | [**CrawlPaginationDto**](CrawlPaginationDto.md) |  | 

## Example

```python
from geekflare_api.models.crawl_list_response_dto import CrawlListResponseDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlListResponseDto from a JSON string
crawl_list_response_dto_instance = CrawlListResponseDto.from_json(json)
# print the JSON string representation of the object
print(CrawlListResponseDto.to_json())

# convert the object into a dict
crawl_list_response_dto_dict = crawl_list_response_dto_instance.to_dict()
# create an instance of CrawlListResponseDto from a dict
crawl_list_response_dto_from_dict = CrawlListResponseDto.from_dict(crawl_list_response_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


