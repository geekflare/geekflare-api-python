# WebScrapeAsyncJobResponseDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**status** | **str** | on_hold means the job is paused because credits ran out or billing is unavailable. It continues by itself when credits are added and fails if holdExpiresAt passes first. Results so far stay available. | 
**total_urls** | **float** | Unique valid URLs accepted into the job | 
**completed_urls** | **float** |  | 
**failed_urls** | **float** | Always present and never subtracted from totalUrls | 
**duplicate_urls** | **float** | Duplicate URLs that were removed and are not charged | 
**invalid_urls** | [**List[WebScrapeAsyncInvalidUrlDto]**](WebScrapeAsyncInvalidUrlDto.md) | URLs that were skipped, with the reason | 
**credits** | [**WebScrapeAsyncCreditsDto**](WebScrapeAsyncCreditsDto.md) |  | 
**results** | [**List[WebScrapeAsyncResultDto]**](WebScrapeAsyncResultDto.md) |  | [optional] 
**pagination** | [**CrawlPaginationDto**](CrawlPaginationDto.md) |  | [optional] 
**hold_reason** | **str** |  | [optional] 
**hold_expires_at** | **datetime** | While on hold: when the job fails if credits have not been added. | [optional] 
**expires_at** | **datetime** | When the results of the job are deleted. Set once the job has finished. | [optional] 
**content_status** | **str** |  | 
**link_expires_at** | **datetime** | When the contentUrl links in this response stop working. Never later than expiresAt. | [optional] 
**webhook** | [**CrawlWebhookInfoDto**](CrawlWebhookInfoDto.md) | Present when the job has a webhookUrl. | [optional] 
**error** | **object** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**started_at** | **datetime** |  | [optional] 
**completed_at** | **datetime** |  | [optional] 
**webhook_secret** | **str** | Signing secret. Returned once, when the job is created. | [optional] 

## Example

```python
from geekflare_api.models.web_scrape_async_job_response_dto import WebScrapeAsyncJobResponseDto

# TODO update the JSON string below
json = "{}"
# create an instance of WebScrapeAsyncJobResponseDto from a JSON string
web_scrape_async_job_response_dto_instance = WebScrapeAsyncJobResponseDto.from_json(json)
# print the JSON string representation of the object
print(WebScrapeAsyncJobResponseDto.to_json())

# convert the object into a dict
web_scrape_async_job_response_dto_dict = web_scrape_async_job_response_dto_instance.to_dict()
# create an instance of WebScrapeAsyncJobResponseDto from a dict
web_scrape_async_job_response_dto_from_dict = WebScrapeAsyncJobResponseDto.from_dict(web_scrape_async_job_response_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


