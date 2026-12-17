# WebScrapeRedirectHopDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | URL that responded with a redirect | 
**status_code** | **float** | HTTP status code of the redirect response | 
**location** | **str** | Location header of the redirect response | [optional] 

## Example

```python
from geekflare_api.models.web_scrape_redirect_hop_dto import WebScrapeRedirectHopDto

# TODO update the JSON string below
json = "{}"
# create an instance of WebScrapeRedirectHopDto from a JSON string
web_scrape_redirect_hop_dto_instance = WebScrapeRedirectHopDto.from_json(json)
# print the JSON string representation of the object
print(WebScrapeRedirectHopDto.to_json())

# convert the object into a dict
web_scrape_redirect_hop_dto_dict = web_scrape_redirect_hop_dto_instance.to_dict()
# create an instance of WebScrapeRedirectHopDto from a dict
web_scrape_redirect_hop_dto_from_dict = WebScrapeRedirectHopDto.from_dict(web_scrape_redirect_hop_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


