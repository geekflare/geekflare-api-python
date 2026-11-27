# CrawlCreditsDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**estimated** | **float** | Scraping cost of all discovered pages at the same per-page rate as /webscraping. Proxy surcharges are added as pages complete. A crawl is not charged for mapping the site. | 
**consumed** | **float** | Credits actually charged so far, including proxy surcharges | 

## Example

```python
from geekflare_api.models.crawl_credits_dto import CrawlCreditsDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlCreditsDto from a JSON string
crawl_credits_dto_instance = CrawlCreditsDto.from_json(json)
# print the JSON string representation of the object
print(CrawlCreditsDto.to_json())

# convert the object into a dict
crawl_credits_dto_dict = crawl_credits_dto_instance.to_dict()
# create an instance of CrawlCreditsDto from a dict
crawl_credits_dto_from_dict = CrawlCreditsDto.from_dict(crawl_credits_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


