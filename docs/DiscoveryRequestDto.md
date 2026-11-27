# DiscoveryRequestDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | Target URL | 
**max_depth** | **float** | Max hops from the seed URL | [optional] [default to 3]
**max_pages** | **float** |  | [optional] [default to 500]
**include_external** | **bool** |  | [optional] [default to False]
**allow_patterns** | **List[str]** |  | [optional] 
**deny_patterns** | **List[str]** |  | [optional] 
**timeout** | **float** |  | [optional] [default to 99]
**webhook_url** | **str** | HTTPS URL that receives job events. Only used by async jobs. | [optional] 

## Example

```python
from geekflare_api.models.discovery_request_dto import DiscoveryRequestDto

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryRequestDto from a JSON string
discovery_request_dto_instance = DiscoveryRequestDto.from_json(json)
# print the JSON string representation of the object
print(DiscoveryRequestDto.to_json())

# convert the object into a dict
discovery_request_dto_dict = discovery_request_dto_instance.to_dict()
# create an instance of DiscoveryRequestDto from a dict
discovery_request_dto_from_dict = DiscoveryRequestDto.from_dict(discovery_request_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


