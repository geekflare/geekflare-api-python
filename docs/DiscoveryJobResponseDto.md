# DiscoveryJobResponseDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**status** | **str** |  | 
**count** | **float** |  | [optional] 
**failed_count** | **float** | URLs that could not be reached or returned a server error (&#x60;5xx&#x60;). A &#x60;4xx&#x60; such as &#x60;404&#x60; is not counted, so check each URL&#39;s &#x60;status&#x60; to find broken pages. | [optional] 
**partial** | **bool** |  | [optional] 
**urls** | [**List[DiscoveredUrlDto]**](DiscoveredUrlDto.md) |  | [optional] 
**estimated_credits** | **float** | Estimated minimum credits a crawl of the discovered URLs would cost. Present once the job is completed. Proxy surcharges are not included. | [optional] 
**error** | **object** |  | [optional] 
**credits** | **float** | Credits charged for this discovery job | [optional] 
**started_at** | **datetime** |  | [optional] 
**completed_at** | **datetime** |  | [optional] 
**webhook_secret** | **str** | Signing secret. Returned once, when the job is created. | [optional] 

## Example

```python
from geekflare_api.models.discovery_job_response_dto import DiscoveryJobResponseDto

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryJobResponseDto from a JSON string
discovery_job_response_dto_instance = DiscoveryJobResponseDto.from_json(json)
# print the JSON string representation of the object
print(DiscoveryJobResponseDto.to_json())

# convert the object into a dict
discovery_job_response_dto_dict = discovery_job_response_dto_instance.to_dict()
# create an instance of DiscoveryJobResponseDto from a dict
discovery_job_response_dto_from_dict = DiscoveryJobResponseDto.from_dict(discovery_job_response_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


