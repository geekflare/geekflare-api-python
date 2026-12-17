# CrawlJobResponseDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**status** | **str** | on_hold means the crawl is paused: credits ran out or billing is unavailable (it continues by itself when credits are added and fails if holdExpiresAt passes first), or it is paused for maintenance and continues by itself afterwards (holdReason maintenance, no holdExpiresAt). The pages scraped so far stay available. | 
**url** | **str** |  | 
**total_pages** | **float** |  | 
**completed_pages** | **float** |  | 
**failed_pages** | **float** | Always present and never subtracted from totalPages | 
**discovery_complete** | **bool** | True once discovery has finished and totalPages is final | 
**discovery_partial** | **bool** | True if discovery was cut off by maxPages or its time budget | 
**timing** | [**CrawlTimingDto**](CrawlTimingDto.md) |  | [optional] 
**credits** | [**CrawlCreditsDto**](CrawlCreditsDto.md) |  | 
**pages** | [**List[CrawlPageDto]**](CrawlPageDto.md) |  | [optional] 
**pagination** | [**CrawlPaginationDto**](CrawlPaginationDto.md) |  | [optional] 
**hold_reason** | **str** | Why the crawl is on hold. Null otherwise. | [optional] 
**hold_expires_at** | **datetime** | While on hold: when the crawl fails if credits have not been added. Null otherwise. | [optional] 
**expires_at** | **datetime** | When the pages and the ZIP of the crawl are deleted. Set once the crawl has finished. The job record is kept. | [optional] 
**content_status** | **str** | expired once the pages and the ZIP have been deleted: contentUrl is then null and the ZIP can no longer be built. | 
**link_expires_at** | **datetime** | When the contentUrl links in this response stop working. Never later than expiresAt. | [optional] 
**webhook** | [**CrawlWebhookInfoDto**](CrawlWebhookInfoDto.md) | Present when the crawl has a webhookUrl. | [optional] 
**error** | **str** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**completed_at** | **datetime** |  | [optional] 
**webhook_secret** | **str** | Signing secret. Returned once, when the job is created. | [optional] 

## Example

```python
from geekflare_api.models.crawl_job_response_dto import CrawlJobResponseDto

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlJobResponseDto from a JSON string
crawl_job_response_dto_instance = CrawlJobResponseDto.from_json(json)
# print the JSON string representation of the object
print(CrawlJobResponseDto.to_json())

# convert the object into a dict
crawl_job_response_dto_dict = crawl_job_response_dto_instance.to_dict()
# create an instance of CrawlJobResponseDto from a dict
crawl_job_response_dto_from_dict = CrawlJobResponseDto.from_dict(crawl_job_response_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


