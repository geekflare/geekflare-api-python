# DiscoveryResponseDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**timestamp** | **float** | Timestamp of the request in milliseconds | 
**api_status** | **str** | API status message | 
**api_code** | **float** | API status code | 
**message** | **str** |  | 
**meta** | [**DiscoveryMetaDto**](DiscoveryMetaDto.md) |  | 
**data** | [**DiscoveryDataDto**](DiscoveryDataDto.md) |  | 

## Example

```python
from geekflare_api.models.discovery_response_dto import DiscoveryResponseDto

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryResponseDto from a JSON string
discovery_response_dto_instance = DiscoveryResponseDto.from_json(json)
# print the JSON string representation of the object
print(DiscoveryResponseDto.to_json())

# convert the object into a dict
discovery_response_dto_dict = discovery_response_dto_instance.to_dict()
# create an instance of DiscoveryResponseDto from a dict
discovery_response_dto_from_dict = DiscoveryResponseDto.from_dict(discovery_response_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


