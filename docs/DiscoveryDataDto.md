# DiscoveryDataDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**urls** | [**List[DiscoveredUrlDto]**](DiscoveredUrlDto.md) |  | 
**count** | **float** |  | 
**failed_count** | **float** | URLs that could not be reached or returned a server error (&#x60;5xx&#x60;). A &#x60;4xx&#x60; such as &#x60;404&#x60; is not counted, so check each URL&#39;s &#x60;status&#x60; to find broken pages. | 
**elapsed_seconds** | **float** |  | 
**partial** | **bool** |  | [default to False]
**partial_reasons** | **List[str]** | Why partial is true. max_pages: more pages were found than maxPages allows. timeout: the time budget ran out. sitemap_incomplete: the sitemap was only partly read (time, file count, URL count or nesting limit). error: the crawl failed part-way. Empty when partial is false. | [optional] 
**discovery_complete** | **bool** | Whether discovery finished naturally (queue drained) or was cut off by maxPages/timeout. Governs how much to trust estimatedCredits and count | [optional] [default to True]
**confidence** | **str** | \&quot;high\&quot; once discoveryComplete is true; \&quot;low\&quot; while the count may still be a moving target | [optional] [default to 'high']
**estimated_credits** | **float** | Estimated minimum credits a crawl of these URLs would cost. Counts only pages a crawl would scrape (status below 400) at the base per-page rate. Proxy surcharges are added at scrape time and are not included. | [optional] 
**error** | **str** |  | [optional] 

## Example

```python
from geekflare_api.models.discovery_data_dto import DiscoveryDataDto

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryDataDto from a JSON string
discovery_data_dto_instance = DiscoveryDataDto.from_json(json)
# print the JSON string representation of the object
print(DiscoveryDataDto.to_json())

# convert the object into a dict
discovery_data_dto_dict = discovery_data_dto_instance.to_dict()
# create an instance of DiscoveryDataDto from a dict
discovery_data_dto_from_dict = DiscoveryDataDto.from_dict(discovery_data_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


