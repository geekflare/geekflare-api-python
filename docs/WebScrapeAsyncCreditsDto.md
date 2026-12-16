# WebScrapeAsyncCreditsDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**estimated** | **float** | Cost of all accepted URLs at the base per-URL rate of /webscraping. Proxy surcharges are added as URLs complete. | 
**consumed** | **float** | Credits actually charged so far, including proxy surcharges | 

## Example

```python
from geekflare_api.models.web_scrape_async_credits_dto import WebScrapeAsyncCreditsDto

# TODO update the JSON string below
json = "{}"
# create an instance of WebScrapeAsyncCreditsDto from a JSON string
web_scrape_async_credits_dto_instance = WebScrapeAsyncCreditsDto.from_json(json)
# print the JSON string representation of the object
print(WebScrapeAsyncCreditsDto.to_json())

# convert the object into a dict
web_scrape_async_credits_dto_dict = web_scrape_async_credits_dto_instance.to_dict()
# create an instance of WebScrapeAsyncCreditsDto from a dict
web_scrape_async_credits_dto_from_dict = WebScrapeAsyncCreditsDto.from_dict(web_scrape_async_credits_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


