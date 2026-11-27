# WebhookDeliveriesResponseDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Id of the crawl or map job these deliveries belong to | 
**items** | [**List[WebhookDeliveryDto]**](WebhookDeliveryDto.md) |  | 
**pagination** | [**WebhookPaginationDto**](WebhookPaginationDto.md) |  | 

## Example

```python
from geekflare_api.models.webhook_deliveries_response_dto import WebhookDeliveriesResponseDto

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookDeliveriesResponseDto from a JSON string
webhook_deliveries_response_dto_instance = WebhookDeliveriesResponseDto.from_json(json)
# print the JSON string representation of the object
print(WebhookDeliveriesResponseDto.to_json())

# convert the object into a dict
webhook_deliveries_response_dto_dict = webhook_deliveries_response_dto_instance.to_dict()
# create an instance of WebhookDeliveriesResponseDto from a dict
webhook_deliveries_response_dto_from_dict = WebhookDeliveriesResponseDto.from_dict(webhook_deliveries_response_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


