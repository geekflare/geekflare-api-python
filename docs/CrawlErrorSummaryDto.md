# CrawlErrorSummaryDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error_type** | **str** |  | 
**count** | **float** |  | 

## Example

```python
from geekflare_api.models.crawl_error_summary_dto import CrawlErrorSummaryDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlErrorSummaryDto from a JSON string
crawl_error_summary_dto_instance = CrawlErrorSummaryDto.from_json(json)
# print the JSON string representation of the object
print(CrawlErrorSummaryDto.to_json())

# convert the object into a dict
crawl_error_summary_dto_dict = crawl_error_summary_dto_instance.to_dict()
# create an instance of CrawlErrorSummaryDto from a dict
crawl_error_summary_dto_from_dict = CrawlErrorSummaryDto.from_dict(crawl_error_summary_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


