# CrawlPaginationDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**limit** | **float** |  | 
**offset** | **float** |  | 
**total** | **float** |  | 

## Example

```python
from geekflare_api.models.crawl_pagination_dto import CrawlPaginationDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlPaginationDto from a JSON string
crawl_pagination_dto_instance = CrawlPaginationDto.from_json(json)
# print the JSON string representation of the object
print(CrawlPaginationDto.to_json())

# convert the object into a dict
crawl_pagination_dto_dict = crawl_pagination_dto_instance.to_dict()
# create an instance of CrawlPaginationDto from a dict
crawl_pagination_dto_from_dict = CrawlPaginationDto.from_dict(crawl_pagination_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


