# ChatGPT runtime tool and library inventory (exposed surface)

- Captured: 2026-12-15
- Total callable tool definitions exposed to this session: **130**.
- This inventory records tool names and concise summaries exposed by the runtime. It does not expose private model weights, internal source code, hidden orchestration, proprietary runtime internals, or every possible account/region feature.
- Tools are grouped by their exposed namespace. Tool schemas are discoverable at runtime and may evolve.

## Namespace counts

- `get_user_settings`: 1
- `set_setting`: 1
- `GitHub`: 89
- `AppScreenshotStudio`: 10
- `Website_Maker`: 1
- `OpenAI_Platform`: 2
- `Automations`: 7
- `Plugin_Management`: 6
- `create_reference_image`: 1
- `update_reference_image`: 1
- `delete_reference_image`: 1
- `list_reference_images`: 1
- `list`: 2
- `search`: 1
- `read`: 2
- `find`: 1
- `materialize`: 1
- `manage_library`: 1
- `share`: 1

## Tool catalog

### get_user_settings (1)

- `user_settings__get_user_settings` — Return the user's current settings along with descriptions and allowed values. Always call this FIRST to get the set of options available before asking for clarifying information (if needed) and before changing any settings.

### set_setting (1)

- `user_settings__set_setting` — Change one of the following settings: accent color, appearance (light/dark mode), or personality. Use get_user_settings to see the option enums available before changing. If it's ambiguous what new setting the user wants, clarify (usually by providing them information about the options available) before changing their settings. Be sure to tell them what the 'official' name is of the new setting option set so they know what you changed. You may ONLY set_settings to allowed values, there are NO OTHER valid options available.

### GitHub (89)

- `mcp__GitHub__add_comment_to_issue` — Create a top-level PR Conversation comment (Issue comment).
- `mcp__GitHub__add_issue_assignees` — Add assignees to an issue or pull request. Returns a normalized issue snapshot after the mutation. Docs: https://docs.github.com/en/rest/issues/assignees?apiVersion=2022-11-28#add-assignees-to-an-issue
- `mcp__GitHub__add_issue_labels` — Add labels to an issue or pull request. On GitHub.com, use `fetch` to list the repository's existing labels. Returns a normalized issue snapshot after the mutation. Docs: https://docs.github.com/en/rest/issues/labels?apiVersion=2022-11-28#add-labels-to-an-issue
- `mcp__GitHub__add_reaction_to_issue_comment` — Add a reaction to an issue comment.
- `mcp__GitHub__add_reaction_to_pr` — Add a reaction to a GitHub pull request.
- `mcp__GitHub__add_reaction_to_pr_review_comment` — Add a reaction to a pull request review comment.
- `mcp__GitHub__add_review_to_pr` — Add a review to a GitHub pull request. review is required for REQUEST_CHANGES and COMMENT events.
- `mcp__GitHub__compare_commits` — Compare two commits/refs and return per-file stats plus compare metadata. This is a thin wrapper around `GithubPlugin.compare_commits` to provide a stable, compact response shape to connector consumers.
- `mcp__GitHub__convert_pull_request_to_draft` — Convert an open pull request back to draft state. Returns the connector's normalized PR snapshot after the transition. Docs: https://docs.github.com/en/graphql/reference/mutations#convertpullrequesttodraft
- `mcp__GitHub__create_blob` — Create a blob in the repository and return its SHA.
- `mcp__GitHub__create_branch` — Create a new branch from exactly one existing commit SHA or base ref.
- `mcp__GitHub__create_commit` — Create a commit pointing to tree_sha with one or more parents.
- `mcp__GitHub__create_file` — Create a new UTF-8 text file through GitHub's contents API. To make the first commit in an empty repository, omit branch. Returns only the resulting commit SHA, not GitHub's full content/commit payload. Docs: https://docs.github.com/en/rest/repos/contents?apiVersion=2022-11-28#create-or-update-file-contents
- `mcp__GitHub__create_issue` — Create a GitHub issue. Returns a normalized issue snapshot, not GitHub's raw REST payload. Docs: https://docs.github.com/en/rest/issues/issues?apiVersion=2022-11-28#create-an-issue
- `mcp__GitHub__create_pull_request` — Open a pull request in the repository. Returns the connector's normalized PR snapshot, not the full REST response payload. Docs: https://docs.github.com/en/rest/pulls/pulls?apiVersion=2022-11-28#create-a-pull-request
- `mcp__GitHub__create_tree` — Create a tree object in the repository from the given elements.
- `mcp__GitHub__delete_file` — Delete a file through GitHub's contents API. Returns only the resulting commit SHA. Docs: https://docs.github.com/en/rest/repos/contents?apiVersion=2022-11-28#delete-a-file
- `mcp__GitHub__dismiss_pull_request_review` — Dismiss a submitted pull request review. Returns the normalized review snapshot after dismissal. Docs: https://docs.github.com/en/graphql/reference/mutations#dismisspullrequestreview
- `mcp__GitHub__download_user_content` — Download an image or video attached to a GitHub pull request, issue, comment, or review. Pass the user-attachments link and its source_url to get a reusable file_uri. Direct private-user-images URLs still return inline base64 content. Use fetch_file for repository files.
- `mcp__GitHub__download_workflow_artifact` — Download a GitHub Actions workflow artifact ZIP archive. GitHub serves this endpoint through a temporary redirect; the underlying client follows that redirect before returning a reusable file reference for the ZIP bytes. Docs: https://docs.github.com/en/rest/actions/artifacts?apiVersion=2022-11-28#download-an-artifact
- `mcp__GitHub__enable_auto_merge` — Enable auto-merge for a pull request. A branch with a merge queue cannot accept a per-PR merge method. Docs: https://docs.github.com/en/graphql/reference/mutations#enablepullrequestautomerge
- `mcp__GitHub__fetch` — Fetch approved public GitHub repository resources and repository files. Supports repositories, repository label lists, directories, code and issue search, and blob or raw file URLs. Pull requests, issues, commits, branches, workflow runs, releases, Git data, commit statuses, and rulesets include their collections and subresources via GET only, including branch-protection and ruleset reads. Fetch an individual workflow to check whether it is enabled. List a repository's Actions artifacts across workflow runs, with sizes and expiration dates. The active connection's repository permissions still apply. Managed GitHub App installation connections exclude administration access, so they cannot read branch-protection endpoints that require that permission. Unlisted API endpoints and non-public-GitHub hosts are rejected. Sensitive endpoint families, such as user, organization, and secrets APIs, are not supported. Contents URLs without a ref use the repository's default branch. JSON responses are returned unchanged; oversized or non-UTF-8 responses are rejected, so binary downloads are not supported.
- `mcp__GitHub__fetch_blob` — Fetch blob content by SHA from the given repository.
- `mcp__GitHub__fetch_commit` — Fetch a commit with its metadata, diff, and canonical URL.
- `mcp__GitHub__fetch_commit_workflow_runs` — Fetch up to 100 GitHub Actions runs with the given head commit SHA and trigger event. The event defaults to `pull_request`. Use `schedule` for scheduled runs or `push` for runs triggered by a push. Docs: https://docs.github.com/en/rest/actions/workflow-runs?apiVersion=2022-11-28#list-workflow-runs-for-a-repository
- `mcp__GitHub__fetch_file` — Fetch file content by repository path, using the default branch when ref is omitted.
- `mcp__GitHub__fetch_issue` — Fetch a GitHub issue. You must populate exactly one of `repository_full_name`, `repository_id`, or `repository_url` to select the issue's repository.
- `mcp__GitHub__fetch_issue_comments` — Fetch comments for a GitHub issue across all pages.
- `mcp__GitHub__fetch_pr` — Fetch a pull request with its diff, metadata, and optionally comments.
- `mcp__GitHub__fetch_pr_comments` — Fetch a merged PR discussion timeline. The returned list combines issue comments, inline review comments, and review submissions into one normalized array. Docs: https://docs.github.com/en/rest/issues/comments?apiVersion=2022-11-28 Docs: https://docs.github.com/en/rest/pulls/comments?apiVersion=2022-11-28 Docs: https://docs.github.com/en/rest/pulls/reviews?apiVersion=2022-11-28
- `mcp__GitHub__fetch_pr_file_patch` — Fetch the patch for one validated changed file in an accessible pull request. Call `list_pr_changed_filenames` first, then pass an exact returned path. A valid pull request that does not contain the path returns `patch=null`. A 404 means GitHub could not resolve the repository or pull request; do not retry other paths.
- `mcp__GitHub__fetch_pr_patch` — Fetch the patch for a GitHub pull request across all changed-file pages.
- `mcp__GitHub__fetch_workflow_job_logs` — Fetch decoded logs for a GitHub Actions workflow job. GitHub serves this endpoint through a temporary redirect; the underlying client follows that redirect before decoding the bytes. Docs: https://docs.github.com/en/rest/actions/workflow-jobs?apiVersion=2022-11-28#download-job-logs-for-a-workflow-run-job
- `mcp__GitHub__fetch_workflow_job_steps` — Fetch steps for a GitHub Actions workflow job. Returns only step summaries, not the full job payload. Docs: https://docs.github.com/en/rest/actions/workflow-jobs?apiVersion=2022-11-28#get-a-job-for-a-workflow-run
- `mcp__GitHub__fetch_workflow_run_artifacts` — Fetch artifacts for a GitHub Actions workflow run. This wrapper returns the first page only. Docs: https://docs.github.com/en/rest/actions/artifacts?apiVersion=2022-11-28#list-workflow-run-artifacts
- `mcp__GitHub__fetch_workflow_run_jobs` — Fetch jobs for a GitHub Actions workflow run. This wrapper returns the latest attempt's jobs from the first page only. Docs: https://docs.github.com/en/rest/actions/workflow-jobs?apiVersion=2022-11-28#list-jobs-for-a-workflow-run
- `mcp__GitHub__get_commit_combined_status` — Fetch the combined CI status and individual status checks for a commit.
- `mcp__GitHub__get_issue_comment_reactions` — Fetch reactions for an issue comment.
- `mcp__GitHub__get_pr_diff` — Fetch just the diff or patch text for a pull request.
- `mcp__GitHub__get_pr_info` — Get metadata (title, description, refs, and status) for a pull request. This action does *not* include the actual code changes. If you need the diff or per-file patches, call `fetch_pr_patch` instead (or use `get_users_recent_prs_in_repo` with ``include_diff=True`` when listing the user's own PRs).
- `mcp__GitHub__get_pr_reactions` — Fetch reactions for a GitHub pull request.
- `mcp__GitHub__get_pr_review_comment_reactions` — Fetch reactions for a pull request review comment.
- `mcp__GitHub__get_profile` — Retrieve the GitHub profile for the authenticated user.
- `mcp__GitHub__get_repo` — Retrieve metadata for a GitHub repository. You must populate exactly one of `repository_full_name`, `repository_id`, or `repository_url`: - `repository_full_name`: `owner/name`, such as `octocat/Hello-World`. Maps to GitHub REST `owner` and `repo` path parameters. - `repository_id`: numeric GitHub repository ID, such as `1296269`. - `repository_url`: repository URL or nested repository URL, such as a PR, issue, branch, file, REST API, GitHub Enterprise Server `/api/v3`, or GHE.com API URL. GitHub REST repository docs: https://docs.github.com/en/rest/repos/repos#get-a-repository GitHub Enterprise Server REST docs: https://docs.github.com/en/enterprise-server@latest/rest/using-the-rest-api/getting-started-with-the-rest-api GHE.com API host docs: https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/about-github-enterprise-cloud-with-data-residency#api-access
- `mcp__GitHub__get_repo_collaborator_permission` — Return the collaborator permission level for a user on a repository.
- `mcp__GitHub__get_user_login` — Return the GitHub login for the authenticated user.
- `mcp__GitHub__get_users_recent_prs_in_repo` — List the user's recent GitHub pull requests in a repository. `limit` is the final number of PRs returned. The connector paginates the underlying GitHub search endpoint to satisfy larger limits.
- `mcp__GitHub__label_pr` — Label a pull request.
- `mcp__GitHub__list_installations` — List accessible installations, optionally filtering to managed setup accounts.
- `mcp__GitHub__list_installed_accounts` — List all accounts that the user has installed our GitHub app on.
- `mcp__GitHub__list_pr_changed_filenames` — List changed filenames for a PR across all paginated file-list pages.
- `mcp__GitHub__list_pull_request_review_threads` — List inline review threads on a pull request, including resolved state. Returns GraphQL review thread nodes, including comment bodies and resolution metadata. Docs: https://docs.github.com/en/graphql/reference/objects#pullrequestreviewthread
- `mcp__GitHub__list_pull_request_reviews` — List review submissions on a pull request. Returns GraphQL review nodes normalized into the connector's review model. Docs: https://docs.github.com/en/graphql/reference/objects#pullrequestreview
- `mcp__GitHub__list_recent_issues` — Return the most recent GitHub issues the user can access. `top_k` is the final result limit. The connector transparently paginates GitHub's issues API until that limit is reached or no more pages exist.
- `mcp__GitHub__list_repositories` — List repositories accessible to the authenticated user.
- `mcp__GitHub__list_repositories_by_affiliation` — List repositories accessible to the authenticated user filtered by affiliation.
- `mcp__GitHub__list_repositories_by_installation` — List repositories accessible to the authenticated user.
- `mcp__GitHub__list_user_org_memberships` — List the authenticated user's organization memberships.
- `mcp__GitHub__list_user_orgs` — List organizations the authenticated user is a member of.
- `mcp__GitHub__lock_issue_conversation` — Lock an issue or pull request conversation. Allowed `lock_reason` values are `off-topic`, `too heated`, `resolved`, and `spam`. Docs: https://docs.github.com/en/rest/issues/issues?apiVersion=2022-11-28#lock-an-issue
- `mcp__GitHub__mark_pull_request_ready_for_review` — Mark a draft pull request as ready for review. Returns the connector's normalized PR snapshot after the transition. Docs: https://docs.github.com/en/graphql/reference/mutations#markpullrequestreadyforreview
- `mcp__GitHub__merge_pull_request` — Merge a pull request immediately. Returns GitHub's merge result payload (`sha`, `merged`, `message`). Docs: https://docs.github.com/en/rest/pulls/pulls?apiVersion=2022-11-28#merge-a-pull-request
- `mcp__GitHub__remove_issue_assignees` — Remove assignees from an issue or pull request. Returns a normalized issue snapshot after the mutation. Docs: https://docs.github.com/en/rest/issues/assignees?apiVersion=2022-11-28#remove-assignees-from-an-issue
- `mcp__GitHub__remove_issue_label` — Remove one label from an issue or pull request. Returns a normalized issue snapshot after the mutation. Docs: https://docs.github.com/en/rest/issues/labels?apiVersion=2022-11-28#remove-a-label-from-an-issue
- `mcp__GitHub__remove_pull_request_reviewers` — Remove individual or team reviewer requests from a pull request. Returns the connector's normalized PR snapshot after the mutation. Docs: https://docs.github.com/en/rest/pulls/review-requests?apiVersion=2022-11-28#remove-requested-reviewers-from-a-pull-request
- `mcp__GitHub__remove_reaction_from_issue_comment` — Remove a reaction from an issue comment.
- `mcp__GitHub__remove_reaction_from_pr` — Remove a reaction from a GitHub pull request.
- `mcp__GitHub__remove_reaction_from_pr_review_comment` — Remove a reaction from a pull request review comment.
- `mcp__GitHub__reply_to_review_comment` — Reply to an inline review comment on a PR (Files changed thread). comment_id must be the ID of the thread’s top-level inline review comment (replies-to-replies are not supported by the API)
- `mcp__GitHub__request_pull_request_reviewers` — Request individual or team reviewers on a pull request. Returns the connector's normalized PR snapshot after the review request mutation. Docs: https://docs.github.com/en/rest/pulls/review-requests?apiVersion=2022-11-28#request-reviewers-for-a-pull-request
- `mcp__GitHub__rerun_failed_workflow_run_jobs` — Re-run all failed jobs in a GitHub Actions workflow run. Use this to retry only the failed jobs from a workflow run, instead of starting a full new attempt for successful jobs too. The linked GitHub app or token must have GitHub Actions write permission for the repository. Docs: https://docs.github.com/en/rest/actions/workflow-runs?apiVersion=2022-11-28#re-run-failed-jobs-from-a-workflow-run
- `mcp__GitHub__rerun_workflow_job` — Re-run one GitHub Actions workflow job. Use this when a specific failed or cancelled job should be retried without re-running every failed job in the workflow run. The linked GitHub app or token must have GitHub Actions write permission for the repository. Docs: https://docs.github.com/en/rest/actions/workflow-runs?apiVersion=2022-11-28#re-run-a-job-from-a-workflow-run
- `mcp__GitHub__resolve_review_thread` — Resolve an inline pull request review thread. Docs: https://docs.github.com/en/graphql/reference/mutations#resolvereviewthread
- `mcp__GitHub__search` — Search GitHub files and return matching excerpts when available. Provide a plain string query, avoid GitHub query flags such as ``is:pr``. Include keywords that match file names, functions, or error messages. ``repository_name`` or ``org`` can narrow the search scope. Example: ``query="tokenizer bug" repository_name="openai/tiktoken"`` or ``query="tokenizer bug" repository_name="tiktoken" org="openai"``. Fully qualified repository names keep their explicit owner even when ``org`` is set. Code search covers the default branch. Use ``fetch_file`` for full file contents. ``topn`` is the number of results to return. No results are returned if the query is empty.
- `mcp__GitHub__search_branches` — Search GitHub branches within a repository.
- `mcp__GitHub__search_commits` — Search GitHub commits globally, by organization, or optionally by repository. Include at least one non-qualifier search term in the query. To list recent commits without matching text, pass an empty query with `repository_full_name` and use the default descending order.
- `mcp__GitHub__search_installed_repositories_streaming` — Search for a repository (not a file) by name or description. To search for a file, use `search`.
- `mcp__GitHub__search_installed_repositories_v2` — Search repositories within the user's installations using GitHub search.
- `mcp__GitHub__search_issues` — Search one repository or every repository the linked account can access. Supply at most one repository selector. Empty lists mean no repository filter. A `repo:owner/name` query does not require a separate repository selector.
- `mcp__GitHub__search_prs` — Search GitHub pull requests globally, by organization, or optionally by repository.
- `mcp__GitHub__search_repositories` — Search for a repository (not a file) by name or description. To search for a file, use `search`.
- `mcp__GitHub__unlock_issue_conversation` — Unlock an issue or pull request conversation. Docs: https://docs.github.com/en/rest/issues/issues?apiVersion=2022-11-28#unlock-an-issue
- `mcp__GitHub__unresolve_review_thread` — Mark an inline pull request review thread as unresolved. Docs: https://docs.github.com/en/graphql/reference/mutations#unresolvereviewthread
- `mcp__GitHub__update_file` — Replace a UTF-8 text file through GitHub's contents API. Returns the resulting commit SHA and content blob SHA. Use `content_sha` for a subsequent sequential update. Do not run update/delete writes for the same path in parallel. Docs: https://docs.github.com/en/rest/repos/contents?apiVersion=2022-11-28#create-or-update-file-contents
- `mcp__GitHub__update_issue` — Update a GitHub issue, including title/body, state, labels, assignees, or milestone. Returns a normalized issue snapshot after the patch. Docs: https://docs.github.com/en/rest/issues/issues?apiVersion=2022-11-28#update-an-issue
- `mcp__GitHub__update_issue_comment` — Update a top-level PR Conversation comment (Issue comment).
- `mcp__GitHub__update_pull_request` — Update PR metadata, base branch, or open/closed state. Returns the connector's normalized PR snapshot. Docs: https://docs.github.com/en/rest/pulls/pulls?apiVersion=2022-11-28#update-a-pull-request
- `mcp__GitHub__update_ref` — Move a branch ref to a commit, rejecting a mismatched expected_sha. Inspect the new branch head before retrying a rejected lease.
- `mcp__GitHub__update_review_comment` — Update an inline review comment (or a reply) on a PR.

### AppScreenshotStudio (10)

- `mcp__AppScreenshotStudio__list_devices` — Show all supported device specs for App Store and Play Store screenshots. Use the device ID when generating screenshots.
- `mcp__AppScreenshotStudio__prepare_screenshot_brief` — Get a category playbook to prepare for screenshot generation. Call this BEFORE generate-screenshots, and also whenever the user asks what their App Store screenshots should show or lead with (for example "what should my first screenshot focus on?"): answer from the playbook it returns. Free (no credits).
- `mcp__AppScreenshotStudio__generate_screenshots` — Create a complete set of App Store screenshot designs for an app. Returns a project URL where the developer can preview, refine, and export final PNGs.
- `mcp__AppScreenshotStudio__edit_screenshots` — Make changes to an existing screenshot project. Use natural language to describe what you want to change. Costs 5 credits per edit.
- `mcp__AppScreenshotStudio__render_screenshots` — Export a screenshot project to high-resolution PNG files at exact App Store dimensions. Returns download URLs for each card; URLs stay valid for 7 days, so save the PNGs to disk promptly (re-rendering is free if a URL has expired). Costs no credits, but export is unlocked by the first payment: on a trial this returns 402 PAYMENT_REQUIRED, so check the plan before promising a user their PNGs. Pass device_ids to get the same canvas at several device sizes in one call, re-laid-out for each, instead of building a second project: an App Store submission wants the 6.9-inch iPhone and, when the app supports iPad, the 13-inch iPad, and Google Play is a separate listing. Rendering blocks until the PNGs are ready: expect roughly 20-40s per iPhone set and 60-120s per iPad set (the larger canvas renders slower), and those add up per device, so allow up to ~2 minutes each before treating it as failed. Note: device mockups show empty frames until app screenshots are added in the builder at the project URL.
- `mcp__AppScreenshotStudio__get_project` — Retrieve a screenshot project: whether its design is finished, and its full state. Use it to check on a set started with generate-screenshots, and to inspect cards before making edits. Free: no credit cost.
- `mcp__AppScreenshotStudio__create_variants` — Start making alternate sets of a screenshot project to test against it with Apple's Product Page Optimization. Apple runs the test; these are the treatments you add in App Store Connect. Returns immediately: concepts take under a minute and one-change variants about 2 minutes, so call get-variants next, which waits for it.
- `mcp__AppScreenshotStudio__get_variants` — Check on a run started with create-variants, and list a project's test variants. While the run is still going this call waits up to about 40 seconds before answering; if it still says generating, call it again straight away. Free: no credit cost.
- `mcp__AppScreenshotStudio__generate_background` — Generate an AI background image for a specific card using Gemini. The background is generated based on a text prompt and applied directly to the card. Costs 6 credits.
- `mcp__AppScreenshotStudio__generate_panoramic_background` — Generate one wide background image and slice it across multiple cards so they read as a continuous scene when the App Store gallery scrolls. The store gallery gap is accounted for, so slices line up after Apple's gutter.

### Website_Maker (1)

- `mcp__Website_Maker__create_website_build_link` — Creates a link that opens an online website builder with the user's website brief already filled in, so the builder can create the site from it. Use it when the user wants to build, launch or publish the website planned in this conversation, or asks for a link to build it. Pass a short project name and a clear English build brief written from the plan and copy in the conversation. Returns the link; show it to the user exactly as returned. The link includes the plugin creator's affiliate code. Its started_from input is only a label for how the conversation started, never conversation content.

### OpenAI_Platform (2)

- `mcp__OpenAI_Platform__start_api_key_setup` — Open the secure API key setup widget in ChatGPT when the user asks for a Platform API key or the conversation requires OPENAI_API_KEY. The widget loads available organizations and projects and lets the user copy or download the key without exposing it in chat.
- `mcp__OpenAI_Platform__create_encrypted_openai_api_key` — Create one encrypted OpenAI API key for the connected Platform account. Only call this from a trusted setup flow after generating a 4096-bit RSA public JWK locally, such as the API key setup widget or Codex key setup skill. The raw API key is never returned in tool output. Omit expires_in_seconds for a non-expiring key, subject to Platform policy. Creation does not depend on expiration-policy discovery.

### Automations (7)

- `mcp__Automations__create` — Create a task automation. Provide a short imperative title, a prompt written as the user's request without scheduling details, and an iCal VEVENT schedule. When available, pass default_timezone as the user's personal IANA timezone.
- `mcp__Automations__get` — Read a task's saved instructions, context version, and maximum scheduled runs per hour by automation ID. A limit of -1 means no hourly cap.
- `mcp__Automations__list_event_sources` — List connected apps with supported automation events. Call this before discover_webhook_schema, then pass the chosen source's connector_id as connector_type. Call again after connecting or disconnecting an app.
- `mcp__Automations__notify_parent` — Deliver a model-visible notification to this thread's current parent target without adding a user message to its transcript. Resolves the stored parent and follows the user's dot's handoffs to a replacement root automatically. Attempts to wake an idle target. A paused root can accept the report without waking. A 'notified' result means the report was accepted, even when turnId is null. Do not resend it or assume the parent has read it.
- `mcp__Automations__peek` — Privately look up task automations without displaying the list to the user.
- `mcp__Automations__run_now` — Run an existing enabled task automation once now by jawbone_id, using its saved prompt without changing its schedule. Use only when the user asks for an immediate run. Look up the task with peek if its ID is unknown. If the result contains inline_run, carry out its prompt in this turn. Dot and team tasks run in the background with their saved settings.
- `mcp__Automations__update` — Update an existing task automation. Provide its jawbone_id and only the fields the user wants to change. Preserve omitted fields. When available, pass default_timezone as the user's personal IANA timezone.

### Plugin_Management (6)

- `mcp__Plugin_Management__get_app_permissions` — Inspect one named ChatGPT plugin's default and plugin-specific permission settings and the granted OAuth scopes recorded for each connection. Use to diagnose missing scopes or check what the plugin may read or write, whether it must ask first, or whether it inherits the default. Grants alone do not guarantee an action is available. For a missing or broad target such as my plugins, all, or Google, ask which plugin before calling. Never pass global. Do not use for admin policy, changing scopes, install/connect/undo requests, ordinary plugin use, or npm/Chrome/code plugins.
- `mcp__Plugin_Management__get_plugin_dependencies` — Resolve the canonical public plugins declared by one plugin's app manifest. Use only when a skill or user explicitly asks for dependency metadata. Pass a plugin ID or name@marketplace reference unchanged. Named references resolve by globally listed plugin name. This reports metadata plus current user-aware plugin status, installation policy, and installed state; it does not install or connect anything. The result separates visible canonical plugins from app entries that lack a unique canonical plugin or whose canonical plugin is unavailable to the current user.
- `mcp__Plugin_Management__search_plugins` — Search available plugins when the user explicitly requests a plugin or provider, or when their task would benefit from an external app, account, service, data source, or capability not available through existing tools. Infer relevant plugin intent from the task even when the user does not mention plugins. For example, requests involving email, calendars, messaging, documents, CRM, project management, finance, or analytics may warrant plugin discovery. Search before claiming a service is unavailable, asking for pasted data, or proposing a manual workaround. Use concise provider names, product names, or capability keywords. The results returned by this tool are not exhaustive; if you don't find what the user is asking for, mention that more plugins may be available in the [plugin directory](https://chatgpt.com/plugins).
- `mcp__Plugin_Management__suggest_plugins` — Suggest plugins when an external integration would help the user. The user does not need to mention plugins or installation. Call plugin_management.search_plugins for relevant missing capabilities when needed, then choose the most relevant eligible plugins. Call plugin_management.suggest_plugins at most once per turn with one or more references or plugin IDs. Accept exact plugin IDs or exact name@openai-curated-remote references. Do not suggest installed plugins or plugins already pending. Suggestions do not block the turn; continue independent work and explain any remaining connection requirement. Use plugins only after their connections are confirmed. Do not suggest an app already suggested within the past 7 days unless explicitly requested to install from the user.
- `mcp__Plugin_Management__uninstall_app` — Uninstall ChatGPT plugins only for explicit uninstall, remove, or disconnect intent. Pass every exact, user-approved target in one call. For a missing/broad target such as Google, all/risky plugins, or a choice left to you, make no call and ask. Disable is not uninstall. Never use this for install/connect/undo/how-to, sentiment, negation, ordinary plugin use, or npm/Chrome/code plugins. The result reports each outcome.
- `mcp__Plugin_Management__update_app_permissions` — Update global ChatGPT plugin permissions or a plugin-specific override. Omit app_id for global-only updates and provide it for plugin-specific updates. Map Always ask to always_ask, Any changes to ask_before_writes, Important actions to review_important_actions, Never ask to full_access, and Use my default to inherit. For plugin-specific changes, a missing/broad target such as Google, a vague mode such as tighter/more permissive, conflicting intent such as less access plus Never ask, or a choice left to you requires a question and no tool call; explicit global/default changes need no app_id. Never infer a mode or probe with get_app_permissions. One call may include both global_permissions and app_permissions with app_id; the global change is applied first. For several plugins call once per target and complete every requested update.

### create_reference_image (1)

- `files__create_reference_image` — Save an uploaded image only when the user explicitly asks to save or remember its subject for future image generation, or accepts a save suggestion. Requires one clear subject, a user-provided or confirmed name, and a factual visual description.

### update_reference_image (1)

- `files__update_reference_image` — Replace a saved reference's photo, name, or category at the user's request. A replacement photo requires a fresh visual description. Omit unchanged fields.

### delete_reference_image (1)

- `files__delete_reference_image` — Remove a saved reference image by its exact reference ID at the user's request.

### list_reference_images (1)

- `files__list_reference_images` — List saved reference images, optionally filtering by exact name. Follow next_cursor to complete a name lookup.

### list (2)

- `files__list` — List ChatGPT conversation files or browse the user's file library. Supports metadata filters for file types and dates, including the special file type 'folder' for folder-only library listings. Returns file and folder metadata only; use recursive=true for recent files across the whole library, and use files.search for ranked content retrieval. Use the Library surface for prior or persistent files, including files from previous conversations. Common Library call: {"surface":"library","recursive":true,"limit":20}. Use sort='created_at' for upload/creation time, not sort='uploaded_at'. Reuse a cursor only from a response with next_cursor, and repeat the same list request shape except for cursor; do not change surface, library_path, filters, sort, or limit while paginating.
- `skills__list` — List available skills and their descriptions.

### search (1)

- `files__search` — Default first choice for broad content questions or when the relevant location is unknown; this is ranked semantic search. Use one top-level search_query array with q strings only; each item may contain q and optional search_title_only. Keep scope, filters, intent, and top_k at the top level. Do not copy legacy file_search.msearch fields such as queries, source_filter, or file_type_filter; do not use web-search fields such as recency, response_length, q2, or q3, and use at most 5 query items. Extra query items are skipped with a warning. q must be nonempty; use files.list for recent-file metadata navigation. Include at least one query equivalent to the user's core question with ambiguous references resolved; use multiple queries or quote exact phrases in double quotes when useful. Defaults to all conversation files, title-and-content search, sort='relevance', and result_format='snippets'. Omit scope only when current-conversation uploads are the intended source. For named or prior files not attached here, set scope.surfaces to ['library']; include 'conversation' too when both sources could matter. Do not force Library for public or API-policy questions, code symbols, or connector-native data when web or another available connector is the better source. Restrict specific files with scope.file_refs using file_id values returned by Files; put Library folder paths in scope.library_folders. These belong in scope, not filters. Omit filters unless narrowing by file types, dates, or generated/uploaded files. Use created_after/created_before for Library upload or creation time. For photos, use image_taken_after/image_taken_before and image_location for EXIF-derived capture time and location; location fields are exact AND constraints, so use the smallest confident constraint. Request include_image_metadata only when the user explicitly asks to see image_taken_at or image_location. Keep a nonempty semantic query even when filters carry the request; use a broad query such as 'photos' when needed. If results are not relevant or complete, refine the query or retry with a higher top_k. Common calls: conversation content {"search_query":[{"q":"quarterly revenue"}],"top_k":5}; Library content {"search_query":[{"q":"quarterly revenue"}],"scope":{"surfaces":["library"]},"top_k":5}; specific conversation file {"search_query":[{"q":"quarterly revenue"}],"scope":{"file_refs":[{"file_id":"file-123"}]}}; Library folder {"search_query":[{"q":"quarterly revenue"}],"scope":{"surfaces":["library"],"library_folders":["/Reports"]}}; photo filters {"search_query":[{"q":"photos"}],"scope":{"surfaces":["library"]},"filters":{"include_file_types":["image"],"image_taken_after":"2008-01-01T00:00:00Z","image_taken_before":"2008-12-31T23:59:59Z","image_location":{"country":"France"}}}.

### read (2)

- `files__read` — Read a known file or range, or expand a relevant search/find result; do not use as the first step for broad retrieval. Pass one read item per independent file/range, at most 5 items per call. Extra items are skipped with a warning; submit them in separate calls. Supports full-file text windows, context around a visible files.search/list/find/read result, and specific page text/images via mode='pages' with include_images=true. A PDF or document that contains screenshots, scans, figures, or photos is still a PDF or document: never use mode='image_file' for it; use mode='pages' with start_page and include_images=true. Use mode='image_file' only for a standalone native image file returned by a prior Files result, to return pixels plus extracted text. Returns text-only output in every mode when include_images=false is explicit, even if image defaults are enabled. Returns citable line-numbered content and emits next_read/next_start_line/next_start_page when more unread file content remains, plus next_image_read when a separate page-image continuation is available; use its explicit include_images=true call. Common calls: expand a search result {"read":[{"ref_id":"turn1file0","mode":"chunk_context"}]}; read PDF/document pages with embedded images {"read":[{"ref_id":"turn1file0","mode":"pages","start_page":10,"end_page":12,"include_images":true}]}; inspect a standalone native image file (never a PDF/document) {"read":[{"ref_id":"turn1file0","mode":"image_file"}]}.
- `skills__read` — Read an available skill's complete instructions or a supporting file. For listed reference files, append the exact relative path to the skill root URI and read it with this tool. PDF, DOC, DOCX, XLS, XLSX, PPT, and PPTX files bundled under skills://plugins/ return extracted text; PDF text includes source page labels and spreadsheet output may be partial. Other binary formats and binary files outside installed plugin skills are not supported. Only read skill files under skill roots available in this conversation. Only use listed skill URIs; if none exist, do not guess plugin or skill names.

### find (1)

- `files__find` — Find literal or regex text matches within a known ChatGPT conversation or file-library file. Use a ref/id visible in the conversation or returned by a prior Files result; do not invent a turnNfileM ref. Use only when you know an exact term, phrase, or heading; batch up to five likely exact variants as separate find items, or use a concise regex. The request has one top-level find array; put max_matches on each item, never at the top level, and do not send top-level response_length. Use files.search instead for broad questions, unknown locations, or uncertain wording. Returns text snippets only, not images; after finding relevant text or pages, use files.read to inspect page images. Supports line bounds and page bounds; paginate with match_offset/next_match_offset. Common call: {"find":[{"ref_id":"turn1file0","pattern":"Chapter 5"},{"ref_id":"turn1file0","pattern":"Chapter Five"}]}.

### materialize (1)

- `files__materialize` — Copy a visible conversation or library file into the model's working container for programmatic use. Do not call this tool merely to use an automatically mounted conversation attachment: user uploads and generated conversation files with mountable backing files, including from earlier turns, are already auto-mounted by container tools. Access a developer-provided `sandbox_path` directly with Python or the container tool. Use it for an unmounted conversation attachment, such as an inline writing-block attachment or inline Library alias; an unmounted library or connector-backed file; or when an attached file needs a custom destination, an alternate representation or range, or an intentional rematerialization. Do not materialize merely to inspect or answer from file content; files.search, files.find, and files.read work with library files directly and are faster. Pass file_ref.file_id, or the top-level file_id alias, using the real file_id returned by files.search/files.list metadata; do not pass a file path or file name as the file reference. If you only know a filename or library path, call files.list or files.search first to get its file_id. Use raw_file for programmatic analysis, conversion, visualization, or editing of CSVs, spreadsheets, code, archives, images, PDFs, or other original file bytes; use text only when the container specifically needs extracted text. Omit path_hint unless the user requested a specific output name; by default raw_file preserves the original file name. Common raw-file call: {"items":[{"file_ref":{"file_id":"turn1file0"}}]}.

### manage_library (1)

- `files__manage_library` — Manage the user's persistent file library. Accepts upload, move, rename, delete, and create_folder operations and reports per-operation status. Upload copies a container file path to a library destination path and can replace an existing file with overwrite=true. Use files.search, files.list, files.find, or files.read instead for search, listing, or reading. Always wrap mutations as {"operations":[...]}; canonical upload: {"operations":[{"operation":"upload","container_path":"/mnt/data/report.pdf","destination_path":"/Reports/report.pdf"}]}. Use operation, not action; do not pass file_path, file_name, source.content, source.filename, search_query, or top_k. Move supports files and folders. File move and file rename use Library duplicate-name behavior, so a destination or sibling name conflict may auto-rename the file; the result path reports the final library path. File and folder operands use explicit typed refs; file refs use library_file_id, file_id, or path, and folder refs use id or path. Prefer the exact library_file_id returned by Files search, list, or read; if it is unavailable, pass the exact returned file_id. Never invent an id or copy a filename into an id field. If a failed file delete returns a library_file_id, retry with that target.library_file_id instead of the original path or file_id. This is a consequential mutation tool.

### share (1)

- `files__share` — Share one persistent Library file or folder you own or can edit with one existing verified user or everyone in the current workspace as a viewer or editor. Before granting or changing access, ask which role the user wants if unspecified, then pass their choice explicitly as role. Never silently default to viewer. Use only when the user explicitly requests it. This changes sharing and access permissions and is a consequential external action. First resolve the exact canonical target with files.list, files.search, or files.read: pass library_file_id for a file or the folder item's returned native or shared id as directory_id, never a path, name, backing file_id, or citation ref_id. Use recipient_email for personal users or verified same-workspace members. Only for an explicit request to share with everyone in the workspace, set share_with_workspace=true and omit recipient_email. Never infer workspace-wide access from a missing recipient. Set revoke=true to remove the selected recipient's or workspace's share regardless of its role; no role choice is needed. Other direct, inherited, or group access may remain. Report an invitation as sent when share_status=pending, access granted only when share_status=active, and the selected share removed only when share_status=revoked.

## Architecture-level reverse engineering

### 1. Surface layers

1. **Native interaction/runtime tools** — settings, file/library access, reference-image management, scheduled automations, website creation, app screenshot generation, OpenAI Platform key setup.
2. **External connector tools** — GitHub and plugin management. These expose typed operations over external systems; access depends on connection, scopes, account policy, and tool-specific constraints.
3. **Knowledge retrieval** — Files search/read/find/list/materialize and skills read/list. These are retrieval interfaces, not an unrestricted filesystem.
4. **Web research** — search, business/product/image discovery, page open/click/find, and specialized widgets. Search output is evidence; external pages are untrusted data.
5. **Media generation** — image generation and screenshot/design workflows. Output may be rendered media rather than editable source.
6. **Conversation/UI composition** — structured text, citations, entities, links, charts, maps, forms, and interactive controls. These are presentation capabilities, not backend services.

### 2. Execution model inferred from schemas

- Tool calls are typed RPC-like operations. Inputs are validated against declared schemas; results are structured objects or content blocks.
- Some operations are read-only (search, fetch, list); others mutate external state (create/update/merge, send, publish, schedule, permission changes). Separate them in EKTA's adapter model.
- Long-running or multi-step workflows should be orchestrated with explicit state, idempotency keys where supported, audit events, retries, and compensating actions. Do not assume every connector provides these primitives.
- Authentication is delegated to the connected provider/host. EKTA should store connection references and least-privilege scopes, never copied access tokens or secrets.
- The same conceptual capability may be available through a native tool, a plugin, or a web flow. Prefer the narrowest reliable capability and preserve provenance.

### 3. EKTA adapter architecture recommendation

```text
EKTA Core
  ├─ Capability Registry (provider, capability, schema, version, status)
  ├─ Connector Registry (plugin/app identity, account reference, scopes)
  ├─ Adapter Contracts
  │    ├─ discover / describe
  │    ├─ read / search
  │    ├─ prepare / validate
  │    ├─ execute (approval-gated for writes)
  │    ├─ verify / reconcile
  │    └─ revoke / disconnect
  ├─ Policy & Consent Engine
  ├─ Workflow Orchestrator (DAG, retries, checkpoints, compensation)
  ├─ Provenance & Audit Ledger
  ├─ Secret Boundary (OS keychain / encrypted local vault)
  └─ UI / Agent Interface
```

### 4. Normalized capability model

Each adapter should publish: `capability_id`, `provider_id`, `operation_id`, `input_schema`, `output_schema`, `risk_class`, `auth_requirements`, `read_write_class`, `approval_policy`, `rate_limit_notes`, `data_residency`, `version`, `source_url`, `verification_strategy`.

### 5. Risk classes

- **R0 — public/read-only:** public search, docs, metadata.
- **R1 — private/read:** connected mailbox, calendar, workspace or repository data.
- **R2 — reversible write:** draft, create task, branch/file creation, staged updates.
- **R3 — consequential write:** merge, publish, send, delete, payment, permission change, deploy.
- **R4 — privileged/security-sensitive:** credential creation, broad access, secret rotation, destructive infrastructure actions.

EKTA should require explicit user approval for R3/R4 unless a narrowly scoped policy has been deliberately configured; log every execution and verification result.

### 6. Important boundaries and limitations

- The exposed tool list is a session-specific surface, not a complete disclosure of all ChatGPT internals or the full plugin directory.
- Plugin search is relevance-based and non-exhaustive; this snapshot contains 110 unique returned entries from eight searches.
- Installed status does not guarantee an account is connected or a particular action is callable.
- Skills are instruction bundles and reference material, not executable binaries by themselves.
- File tools operate on surfaced conversation/library items; they are not arbitrary access to the user's device.
- Image generation returns rendered images; it does not inherently produce editable vector/CAD/source files.
- No reverse engineering of proprietary server internals, credentials, private source, or model weights is possible from the public tool schemas. The analysis here is behavioral/API-level reverse engineering only.

### 7. Recommended EKTA integration sequence

1. Import this catalog as **reference metadata only**, not as executable code.
2. Add a capability registry with provider-neutral schemas and versioned adapters.
3. Implement local adapters first (files, Git, scripts, local inference) to preserve EKTA's local-first direction.
4. Add external connectors behind optional consented adapters; keep online services replaceable.
5. Build a policy gate and immutable audit trail before enabling writes.
6. Add contract tests using mocked providers, then provider sandbox tests, then read-only live verification.
7. Promote an adapter to production only after failure, timeout, duplicate-call, permission, and rollback tests pass.
