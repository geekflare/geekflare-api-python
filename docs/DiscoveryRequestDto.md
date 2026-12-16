# DiscoveryRequestDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | Target URL | 
**max_depth** | **float** | Max hops from the seed URL, up to 10. The start URL is depth 0. | [optional] [default to 3]
**max_pages** | **float** | The most URLs to return, up to 10,000. Discovery stops once this many are found and the result is marked &#x60;partial&#x60;. | [optional] [default to 500]
**include_external** | **bool** | Follow links to other domains. | [optional] [default to False]
**allow_patterns** | **List[str]** | Only list URLs that match one of these patterns, for example &#x60;/blog/*&#x60;. | [optional] 
**deny_patterns** | **List[str]** | Skip URLs that match one of these patterns, for example &#x60;/tag/*&#x60; or &#x60;/login&#x60;. | [optional] 
**timeout** | **float** | Seconds to keep looking before returning what has been found so far. The result is then marked &#x60;partial&#x60;. | [optional] [default to 99]
**webhook_url** | **str** | HTTPS URL that receives job events. Only used by async jobs. See the [Webhooks guide](/guides/webhooks). | [optional] 
**sitemap** | **str** | How sitemaps are used. \&quot;include\&quot; reads the sitemap (from robots.txt, else /sitemap.xml) and follows links, merging both. \&quot;skip\&quot; only follows links. \&quot;only\&quot; uses the sitemap and does not follow links. Needs maxDepth of 1 or more. | [optional] [default to 'include']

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


