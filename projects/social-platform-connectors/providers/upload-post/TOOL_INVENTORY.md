# Upload-Post ChatGPT Tool Inventory

Snapshot date: 2026-12-23  
Inventory source: connected Upload-Post tool contracts exposed in this ChatGPT session.  
Count: 144 tools. Names are exact tool operation identifiers; the presence of a tool does not prove that the current account has the required plan, permission, platform connection or entitlement.

## 1. Publishing and media transfer

- `upload_video`
- `upload_photos`
- `upload_text`
- `upload_document`
- `open_upload_studio`
- `list_media_uploads`

## 2. Publishing lifecycle, scheduling and queue

- `get_status`
- `get_job_status`
- `get_history`
- `get_media`
- `list_scheduled`
- `get_scheduled_post`
- `cancel_scheduled`
- `edit_scheduled`
- `retry_post`
- `unpublish_post`
- `edit_post`
- `repost_post`
- `post_action`
- `get_queue_settings`
- `update_queue_settings`
- `preview_queue`
- `mark_queue_slot`
- `get_publishing_limits`

## 3. Analytics and optimization

- `get_analytics`
- `get_total_impressions`
- `get_post_analytics`
- `get_cached_post_analytics`
- `get_platform_metrics`
- `get_audience`
- `get_suggestions`
- `get_best_times`

## 4. Account, profile and connection lifecycle

- `get_account_info`
- `list_users`
- `get_connect_link`
- `create_user`
- `delete_user`
- `generate_jwt`
- `validate_jwt`
- `open_social_accounts`
- `manage_profile`
- `get_team_info`

## 5. Comments and community moderation

- `get_post_comments`
- `reply_to_comment`
- `public_reply_to_comment`
- `create_comment`
- `delete_comment`
- `comment_action`
- `hide_comment`
- `like_comment`
- `pin_comment`
- `edit_comment`
- `hold_comment`
- `approve_comment`
- `ignore_comment`
- `set_post_comments`

## 6. Direct messages and automated responses

- `send_dm`
- `list_dm_conversations`
- `manage_autodms`
- `start_autodm`
- `list_autodms`
- `get_autodm_logs`
- `pause_autodm`
- `resume_autodm`
- `stop_autodm`
- `delete_autodm`
- `create_autodm_rule`
- `list_autodm_rules`
- `pause_autodm_rule`
- `resume_autodm_rule`
- `delete_autodm_rule`
- `manage_instagram_messaging_profile`

## 7. Media processing and usage

- `submit_ffmpeg_job`
- `get_ffmpeg_job`
- `download_ffmpeg_result`
- `get_ffmpeg_consumption`

## 8. Webhook delivery and subscriptions

- `list_webhook_deliveries`
- `get_webhook_delivery`
- `redeliver_webhook`
- `list_webhook_subscriptions`
- `create_webhook_subscription`
- `delete_webhook_subscription`
- `test_webhook_subscription`
- `manage_webhook_settings`

## 9. Approval and team workflow

- `list_pending_approvals`
- `approve_post`
- `reject_post`
- `edit_pending_post`
- `withdraw_pending_post`

## 10. Platform-specific reads and management

- `get_facebook_pages`
- `get_linkedin_pages`
- `resolve_linkedin_organization`
- `get_pinterest_boards`
- `tiktok_music_trending`
- `tiktok_music_search`
- `tiktok_location_search`
- `tiktok_publishing_settings`
- `get_google_business_locations`
- `get_google_business_reviews`
- `reply_to_google_business_review`
- `get_reddit_detailed_posts`
- `manage_telegram_chat`
- `manage_telegram_bot`
- `manage_telegram_payments`
- `manage_telegram_business`
- `bluesky_read`
- `manage_bluesky_account`
- `google_business_read`
- `update_google_business_location`
- `manage_google_business`
- `youtube_read`
- `manage_youtube_playlists`
- `manage_youtube_comments`
- `manage_youtube_channel`
- `manage_youtube_videos`
- `manage_youtube_live`
- `manage_pinterest_boards`
- `save_post`
- `facebook_page_read`
- `manage_facebook_video_captions`
- `pinterest_api_read`
- `manage_pinterest_api`
- `instagram_account_read`
- `threads_read`
- `x_read`
- `manage_x_lists`

## 11. Advertising and campaign operations

- `chatgpt_ads_read`
- `manage_chatgpt_ads`
- `tiktok_ads_read`
- `manage_tiktok_ads`
- `pinterest_ads_read`
- `manage_pinterest_ads`

## 12. WhatsApp Business and phone operations

- `manage_whatsapp_templates`
- `manage_whatsapp_business`
- `manage_whatsapp_number`
- `manage_whatsapp_flows`
- `phone_numbers_read`
- `purchase_phone_number`
- `send_sms`
- `manage_phone_number`
- `release_phone_number`
- `fix_phone_number_kyc`
- `manage_phone_kyc_links`

## 13. Utility and feedback

- `send_feedback`

## 14. Tool-level governance mapping

| Operation class | Default EKTA execution mode | Approval |
|---|---|---|
| Read-only metadata/media/analytics | READ | No write approval; still permission- and privacy-bound |
| Publish/schedule/edit/repost | WRITE | Exact payload approval |
| Comment/like/reply/moderation | ENGAGE | Per-action and target approval |
| DM / AutoDM / WhatsApp / SMS | COMMUNICATE | Recipient, content and timing approval |
| Ads and campaign management | COMMERCIAL_WRITE | Budget, account, audience and change approval |
| Account connect/reconnect | AUTHORIZATION | Human OAuth action |
| Delete/release/cancel | DESTRUCTIVE_WRITE | Explicit confirmation of exact target |
| Webhook subscription/settings | INTEGRATION_WRITE | Endpoint ownership and signature validation |
| FFmpeg processing | MEDIA_COMPUTE | Bounded inputs, storage and compute quotas |

## 15. Important interpretation

This inventory is a tool-surface snapshot, not an exhaustive guarantee of every Upload-Post REST endpoint. The exact tool schemas remain the operational contract for each action. Tool names can be present while account-level capability is absent. Always check the account/profile/network and capability before acting.
