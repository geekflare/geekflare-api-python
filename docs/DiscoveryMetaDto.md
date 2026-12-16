# DiscoveryMetaDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**max_depth** | **float** |  | 
**max_pages** | **float** |  | 
**include_external** | **bool** |  | 
**test** | [**TestMetaDto**](TestMetaDto.md) | Test details object | 
**sitemap** | **str** |  | [optional] 

## Example

```python
from geekflare_api.models.discovery_meta_dto import DiscoveryMetaDto

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryMetaDto from a JSON string
discovery_meta_dto_instance = DiscoveryMetaDto.from_json(json)
# print the JSON string representation of the object
print(DiscoveryMetaDto.to_json())

# convert the object into a dict
discovery_meta_dto_dict = discovery_meta_dto_instance.to_dict()
# create an instance of DiscoveryMetaDto from a dict
discovery_meta_dto_from_dict = DiscoveryMetaDto.from_dict(discovery_meta_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


