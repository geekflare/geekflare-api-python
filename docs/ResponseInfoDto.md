# ResponseInfoDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status_code** | **float** | HTTP status code of the final response (the page whose content is returned) | 
**initial_status_code** | **float** | HTTP status code of the first response for the submitted URL (e.g. 301). Equals statusCode when there was no redirect. | 
**headers** | **object** | Response headers of the final URL (lowercase names) | 
**final_url** | **str** | URL after all redirects | 
**redirected** | **bool** | Whether the submitted URL redirected | 
**redirect_chain** | [**List[WebScrapeRedirectHopDto]**](WebScrapeRedirectHopDto.md) | Redirecting hops in order, excluding the final response. Empty when there was no redirect. | 

## Example

```python
from geekflare_api.models.response_info_dto import ResponseInfoDto

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseInfoDto from a JSON string
response_info_dto_instance = ResponseInfoDto.from_json(json)
# print the JSON string representation of the object
print(ResponseInfoDto.to_json())

# convert the object into a dict
response_info_dto_dict = response_info_dto_instance.to_dict()
# create an instance of ResponseInfoDto from a dict
response_info_dto_from_dict = ResponseInfoDto.from_dict(response_info_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


