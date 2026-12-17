# WebhookDeliveryDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Sent as the X-Geekflare-Delivery header and as the event id. Use it to de-duplicate. | 
**event** | **str** |  | 
**status** | **str** |  | 
**attempts** | **float** |  | 
**last_http_status** | **float** |  | [optional] 
**last_error** | **str** |  | [optional] 
**next_attempt_at** | **datetime** |  | [optional] 
**delivered_at** | **datetime** |  | [optional] 
**created_at** | **datetime** |  | 

## Example

```python
from geekflare_api.models.webhook_delivery_dto import WebhookDeliveryDto

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookDeliveryDto from a JSON string
webhook_delivery_dto_instance = WebhookDeliveryDto.from_json(json)
# print the JSON string representation of the object
print(WebhookDeliveryDto.to_json())

# convert the object into a dict
webhook_delivery_dto_dict = webhook_delivery_dto_instance.to_dict()
# create an instance of WebhookDeliveryDto from a dict
webhook_delivery_dto_from_dict = WebhookDeliveryDto.from_dict(webhook_delivery_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


