# CrawlWebhookInfoDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**events** | **List[str]** |  | 
**deliveries** | [**List[WebhookDeliveryDto]**](WebhookDeliveryDto.md) | The most recent deliveries with their attempts and errors. Use GET /crawl/{id}/webhooks for the full history. | 

## Example

```python
from geekflare_api.models.crawl_webhook_info_dto import CrawlWebhookInfoDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlWebhookInfoDto from a JSON string
crawl_webhook_info_dto_instance = CrawlWebhookInfoDto.from_json(json)
# print the JSON string representation of the object
print(CrawlWebhookInfoDto.to_json())

# convert the object into a dict
crawl_webhook_info_dto_dict = crawl_webhook_info_dto_instance.to_dict()
# create an instance of CrawlWebhookInfoDto from a dict
crawl_webhook_info_dto_from_dict = CrawlWebhookInfoDto.from_dict(crawl_webhook_info_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


