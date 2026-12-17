# CrawlTimingDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**started_at** | **datetime** |  | [optional] 
**elapsed_ms** | **float** |  | 
**avg_ms_per_page** | **float** | Rolling average over the last 50 completed pages | [optional] 
**throughput_pages_per_sec** | **float** | Finished pages divided by the elapsed time of the job | [optional] 
**estimated_remaining_ms** | **float** |  | [optional] 
**estimated_completion_at** | **datetime** |  | [optional] 
**confidence** | **str** |  | 

## Example

```python
from geekflare_api.models.crawl_timing_dto import CrawlTimingDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlTimingDto from a JSON string
crawl_timing_dto_instance = CrawlTimingDto.from_json(json)
# print the JSON string representation of the object
print(CrawlTimingDto.to_json())

# convert the object into a dict
crawl_timing_dto_dict = crawl_timing_dto_instance.to_dict()
# create an instance of CrawlTimingDto from a dict
crawl_timing_dto_from_dict = CrawlTimingDto.from_dict(crawl_timing_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


