# CrawlErrorsResponseDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**status** | **str** |  | 
**crawl_error** | **object** | Crawl-level error, for example credits exhausted or no pages discovered | [optional] 
**total_failed** | **float** |  | 
**summary** | [**List[CrawlErrorSummaryDto]**](CrawlErrorSummaryDto.md) |  | 
**errors** | [**List[CrawlErrorDto]**](CrawlErrorDto.md) |  | 
**pagination** | [**CrawlPaginationDto**](CrawlPaginationDto.md) |  | 

## Example

```python
from geekflare_api.models.crawl_errors_response_dto import CrawlErrorsResponseDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlErrorsResponseDto from a JSON string
crawl_errors_response_dto_instance = CrawlErrorsResponseDto.from_json(json)
# print the JSON string representation of the object
print(CrawlErrorsResponseDto.to_json())

# convert the object into a dict
crawl_errors_response_dto_dict = crawl_errors_response_dto_instance.to_dict()
# create an instance of CrawlErrorsResponseDto from a dict
crawl_errors_response_dto_from_dict = CrawlErrorsResponseDto.from_dict(crawl_errors_response_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


