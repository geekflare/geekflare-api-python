# CrawlStartRequestDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | Target URL | 
**max_depth** | **float** | Max hops from the seed URL | [optional] [default to 3]
**max_pages** | **float** |  | [optional] [default to 500]
**include_external** | **bool** |  | [optional] [default to False]
**allow_patterns** | **List[str]** |  | [optional] 
**deny_patterns** | **List[str]** |  | [optional] 
**timeout** | **float** |  | [optional] [default to 99]
**webhook_url** | **str** | HTTPS URL that receives job events. Only used by async jobs. | [optional] 
**device** | **str** | Device type to emulate. Defaults to desktop. | [optional] [default to 'desktop']
**block_ads** | **bool** | Whether to block ads | [optional] [default to True]
**render_js** | **bool** | Whether to render JavaScript | [optional] [default to True]
**proxy_country** | **str** | Proxy country code to route the request | [optional] 
**format** | **str** |  | [optional] [default to 'markdown']
**max_retries** | **float** | Retries per page before it is counted as failed | [optional] [default to 1]
**proxy_mode** | **str** | Pages that succeed through a proxy cost extra credits | [optional] [default to 'false']
**webhook_events** | **List[str]** | Defaults to started, on_hold, resumed, completed, failed and cancelled. Add crawl.page for one call per page. | [optional] 

## Example

```python
from geekflare_api.models.crawl_start_request_dto import CrawlStartRequestDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlStartRequestDto from a JSON string
crawl_start_request_dto_instance = CrawlStartRequestDto.from_json(json)
# print the JSON string representation of the object
print(CrawlStartRequestDto.to_json())

# convert the object into a dict
crawl_start_request_dto_dict = crawl_start_request_dto_instance.to_dict()
# create an instance of CrawlStartRequestDto from a dict
crawl_start_request_dto_from_dict = CrawlStartRequestDto.from_dict(crawl_start_request_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


