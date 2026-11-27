# CrawlTraceResponseDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**url** | **str** |  | 
**found** | **bool** | False if the URL is not part of this crawl | 
**complete** | **bool** | False if the chain back to the seed could not be fully reconstructed, for example for crawls started before tracing existed | 
**path** | [**List[CrawlTraceStepDto]**](CrawlTraceStepDto.md) | Seed first, requested URL last. Shows the first link that led to each page, not every link. | 
**page** | [**CrawlPageDto**](CrawlPageDto.md) |  | [optional] 

## Example

```python
from geekflare_api.models.crawl_trace_response_dto import CrawlTraceResponseDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlTraceResponseDto from a JSON string
crawl_trace_response_dto_instance = CrawlTraceResponseDto.from_json(json)
# print the JSON string representation of the object
print(CrawlTraceResponseDto.to_json())

# convert the object into a dict
crawl_trace_response_dto_dict = crawl_trace_response_dto_instance.to_dict()
# create an instance of CrawlTraceResponseDto from a dict
crawl_trace_response_dto_from_dict = CrawlTraceResponseDto.from_dict(crawl_trace_response_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


