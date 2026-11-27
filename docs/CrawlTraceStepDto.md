# CrawlTraceStepDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**depth** | **float** |  | 
**discovered_via** | **str** | How this URL was first found: the seed, an HTML link, a sitemap entry or a link in a text/markdown file | [optional] 
**status** | **str** |  | 
**http_status_code** | **object** |  | [optional] 

## Example

```python
from geekflare_api.models.crawl_trace_step_dto import CrawlTraceStepDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlTraceStepDto from a JSON string
crawl_trace_step_dto_instance = CrawlTraceStepDto.from_json(json)
# print the JSON string representation of the object
print(CrawlTraceStepDto.to_json())

# convert the object into a dict
crawl_trace_step_dto_dict = crawl_trace_step_dto_instance.to_dict()
# create an instance of CrawlTraceStepDto from a dict
crawl_trace_step_dto_from_dict = CrawlTraceStepDto.from_dict(crawl_trace_step_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


