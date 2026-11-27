# WebhookPaginationDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**limit** | **float** |  | 
**offset** | **float** |  | 
**total** | **float** |  | 

## Example

```python
from geekflare_api.models.webhook_pagination_dto import WebhookPaginationDto

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookPaginationDto from a JSON string
webhook_pagination_dto_instance = WebhookPaginationDto.from_json(json)
# print the JSON string representation of the object
print(WebhookPaginationDto.to_json())

# convert the object into a dict
webhook_pagination_dto_dict = webhook_pagination_dto_instance.to_dict()
# create an instance of WebhookPaginationDto from a dict
webhook_pagination_dto_from_dict = WebhookPaginationDto.from_dict(webhook_pagination_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


