package org.ekta.emew.core

import android.content.Context
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URI
import java.net.URL

data class RuntimeHealth(val status: String, val runtime: String, val version: String)
data class RuntimeGraphSummary(
    val nodeCount: Int,
    val edgeCount: Int,
    val resolvedEdgeCount: Int,
    val unresolvedEdgeCount: Int
)
data class RuntimeRepositoryActivity(
    val repository: String,
    val branch: String,
    val head: String,
    val trackedFileCount: Int,
    val workingTreeChangeCount: Int,
    val commitCount3d: Int,
    val commitCount30d: Int
)
data class RuntimeDocument(val title: String, val path: String)
data class RuntimeCatalogEntry(val id: String, val title: String, val status: String, val description: String, val details: String)
data class RuntimeSearchResult(val id: String, val title: String, val kind: String, val snippet: String, val sourceFile: String, val score: Int)
data class RuntimeDocumentIndex(val count: Int, val items: List<RuntimeDocument>)

class RuntimeApiException(message: String) : Exception(message)

object RuntimeEndpointPolicy {
    fun isLoopback(raw: String): Boolean = try {
        URI(raw).host?.lowercase() == "localhost" && URI(raw).scheme.equals("http", true)
    } catch (_: Exception) {
        false
    }

    fun normalize(raw: String): String {
        val value = raw.trim().trimEnd('/')
        require(value.isNotEmpty()) { "Runtime endpoint is required." }
        val uri = try {
            URI(value)
        } catch (_: Exception) {
            throw IllegalArgumentException("Runtime endpoint is not a valid URL.")
        }
        require(uri.userInfo == null && uri.query == null && uri.fragment == null) {
            "Credentials, query strings and fragments are not allowed in the endpoint."
        }
        val host = uri.host?.lowercase() ?: throw IllegalArgumentException("Runtime endpoint must include a host.")
        val secure = uri.scheme.equals("https", ignoreCase = true)
        val local = uri.scheme.equals("http", ignoreCase = true) &&
            host == "localhost"
        require(secure || local) {
            "Use HTTPS, or HTTP on localhost only. Remote cleartext endpoints are blocked."
        }
        val port = uri.port
        require(port == -1 || port in 1..65535) { "Runtime endpoint port is invalid." }
        require(uri.path.isNullOrEmpty() || uri.path == "/") {
            "Runtime endpoint must be the server root, without an API path."
        }
        return value
    }
}

class EktaRuntimeClient(context: Context, endpoint: String? = null) {
    private val preferences = context.getSharedPreferences("emew.runtime", Context.MODE_PRIVATE)
    val endpoint: String = RuntimeEndpointPolicy.normalize(
        endpoint ?: preferences.getString(KEY_ENDPOINT, DEFAULT_ENDPOINT) ?: DEFAULT_ENDPOINT
    )

    fun saveEndpoint(value: String) {
        val normalized = RuntimeEndpointPolicy.normalize(value)
        preferences.edit().putString(KEY_ENDPOINT, normalized).apply()
    }

    fun health(): RuntimeHealth {
        val json = get("/health")
        return RuntimeHealth(
            status = json.optString("status", "unknown"),
            runtime = json.optString("runtime", "unknown"),
            version = json.optString("version", "unknown")
        )
    }

    fun graphSummary(): RuntimeGraphSummary {
        val json = get("/api/v1/graph")
        val summary = json.optJSONObject("summary") ?: JSONObject()
        return RuntimeGraphSummary(
            nodeCount = summary.optInt("node_count"),
            edgeCount = summary.optInt("edge_count"),
            resolvedEdgeCount = summary.optInt("resolved_edge_count"),
            unresolvedEdgeCount = summary.optInt("unresolved_edge_count")
        )
    }

    fun repositoryActivity(relativePath: String = "."): RuntimeRepositoryActivity {
        require(relativePath.isNotBlank() && relativePath.length <= 500) {
            "Repository path must contain 1–500 characters."
        }
        val encoded = java.net.URLEncoder.encode(relativePath, Charsets.UTF_8.name())
        val json = get("/api/v1/source-tools/repo-activity?relative_path=$encoded")
        return RuntimeRepositoryActivity(
            repository = json.optString("repository", ""),
            branch = json.optString("branch", ""),
            head = json.optString("head", ""),
            trackedFileCount = json.optInt("tracked_file_count"),
            workingTreeChangeCount = json.optInt("working_tree_change_count"),
            commitCount3d = json.optInt("commit_count_3d"),
            commitCount30d = json.optInt("commit_count_30d")
        )
    }

    fun searchKnowledge(query: String, limit: Int = 30): List<RuntimeSearchResult> {
        require(query.isNotBlank() && query.length <= 500) { "Search query must contain 1–500 characters." }
        require(limit in 1..100) { "Search limit must be between 1 and 100." }
        val encoded = java.net.URLEncoder.encode(query, Charsets.UTF_8.name())
        val results = get("/api/v1/search?q=$encoded&limit=$limit").optJSONArray("results") ?: return emptyList()
        return buildList {
            for (index in 0 until results.length()) {
                val item = results.optJSONObject(index) ?: continue
                add(RuntimeSearchResult(
                    id = item.optString("id"),
                    title = item.optString("title", item.optString("id")),
                    kind = item.optString("kind"),
                    snippet = item.optString("snippet", item.optString("summary")),
                    sourceFile = item.optString("source_file"),
                    score = item.optInt("score")
                ))
            }
        }
    }
    fun pluginCatalog(): List<RuntimeCatalogEntry> = catalog("/api/v1/orchestration/plugins", "plugin_id")
    fun agentCatalog(): List<RuntimeCatalogEntry> = catalog("/api/v1/orchestration/agents", "agent_id")
    fun capabilityCatalog(): List<RuntimeCatalogEntry> = catalog("/api/v1/ueil/capabilities", "capability_id")

    private fun catalog(path: String, idField: String): List<RuntimeCatalogEntry> {
        val items = get(path).optJSONArray("items") ?: return emptyList()
        return buildList {
            for (index in 0 until items.length()) {
                val item = items.optJSONObject(index) ?: continue
                val id = item.optString(idField)
                if (id.isBlank()) continue
                val capabilities = item.optJSONArray("capabilities")
                val capabilityText = capabilities?.let { array ->
                    (0 until array.length()).joinToString(", ") { array.optString(it) }
                }.orEmpty()
                val license = item.optString("license")
                val autonomy = item.optString("autonomy_mode")
                add(RuntimeCatalogEntry(
                    id = id,
                    title = item.optString("name", item.optString("title", id)),
                    status = item.optString("status", item.optString("implementation_status", "unknown")),
                    description = item.optString("description", item.optString("purpose", item.optString("implementation_status"))),
                    details = listOf(capabilityText, autonomy, item.optString("domain"), item.optString("risk_class"), item.optString("execution_mode"), license).filter { it.isNotBlank() }.joinToString(" · ")
                ))
            }
        }
    }
    fun documentContent(path: String): String {\n        require(path.startsWith("docs/") && path.endsWith(".md") && !path.contains("..")) {\n            "Only indexed Markdown documents under docs/ can be opened."\n        }\n        val encoded = path.split("/").joinToString("/") { java.net.URLEncoder.encode(it, Charsets.UTF_8.name()).replace("+", "%20") }\n        return get("/api/v1/workspace/docs/$encoded").optString("content")\n    }\n\n    fun documentationIndex(): RuntimeDocumentIndex {
        val json = get("/api/v1/workspace/docs")
        val items = json.optJSONArray("items")
        val documents = buildList {
            if (items != null) {
                for (index in 0 until items.length()) {
                    val item = items.optJSONObject(index) ?: continue
                    val path = item.optString("path")
                    val title = item.optString("title")
                    if (path.startsWith("docs/") && path.endsWith(".md") && title.isNotBlank()) {
                        add(RuntimeDocument(title, path))
                    }
                }
            }
        }
        return RuntimeDocumentIndex(json.optInt("count", documents.size), documents)
    }

    private fun get(path: String): JSONObject {
        val connection = (URL(endpoint + path).openConnection() as HttpURLConnection).apply {
            requestMethod = "GET"
            connectTimeout = CONNECT_TIMEOUT_MS
            readTimeout = READ_TIMEOUT_MS
            instanceFollowRedirects = false
            setRequestProperty("Accept", "application/json")
            setRequestProperty("Cache-Control", "no-store")
        }
        try {
            val status = connection.responseCode
            if (status !in 200..299) {
                throw RuntimeApiException("EKTA Runtime returned HTTP $status.")
            }
            val contentType = connection.contentType.orEmpty()
            if (!contentType.lowercase().contains("application/json")) {
                throw RuntimeApiException("EKTA Runtime returned a non-JSON response.")
            }
            val bytes = connection.inputStream.use { input ->
                val output = java.io.ByteArrayOutputStream()
                val buffer = ByteArray(8192)
                var total = 0
                while (true) {
                    val count = input.read(buffer)
                    if (count < 0) break
                    total += count
                    if (total > MAX_RESPONSE_BYTES) {
                        throw RuntimeApiException("EKTA Runtime response exceeds the 1 MiB limit.")
                    }
                    output.write(buffer, 0, count)
                }
                output.toByteArray()
            }
            return JSONObject(bytes.toString(Charsets.UTF_8))
        } catch (error: RuntimeApiException) {
            throw error
        } catch (error: Exception) {
            throw RuntimeApiException(error.message ?: "Could not connect to EKTA Runtime.")
        } finally {
            connection.disconnect()
        }
    }

    companion object {
        const val DEFAULT_ENDPOINT = "http://localhost:8000"
        private const val KEY_ENDPOINT = "endpoint"
        private const val CONNECT_TIMEOUT_MS = 3_000
        private const val READ_TIMEOUT_MS = 5_000
        private const val MAX_RESPONSE_BYTES = 1_048_576
    }
}
