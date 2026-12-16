# DiscoveredUrlDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**status** | **object** |  | 
**depth** | **float** |  | 
**source** | **str** | How the URL was found: listed in a sitemap, found by following links, or both. \&quot;sitemap\&quot; alone marks a page nothing links to (an orphan page). The start URL counts as \&quot;link\&quot;. | [optional] 

## Example

```python
from geekflare_api.models.discovered_url_dto import DiscoveredUrlDto

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveredUrlDto from a JSON string
discovered_url_dto_instance = DiscoveredUrlDto.from_json(json)
# print the JSON string representation of the object
print(DiscoveredUrlDto.to_json())

# convert the object into a dict
discovered_url_dto_dict = discovered_url_dto_instance.to_dict()
# create an instance of DiscoveredUrlDto from a dict
discovered_url_dto_from_dict = DiscoveredUrlDto.from_dict(discovered_url_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


