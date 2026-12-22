package org.ekta.emew.core

import android.content.Context
import android.content.Intent
import android.net.Uri
import android.provider.DocumentsContract
import java.io.ByteArrayOutputStream
import java.io.IOException

data class SafEntry(
    val documentId: String,
    val displayName: String,
    val mimeType: String,
    val isDirectory: Boolean
)

object SafNamePolicy {
    private val allowed = Regex("^[A-Za-z0-9][A-Za-z0-9._ -]{0,79}$")

    fun normalize(raw: String): String {
        val name = raw.trim()
        require(name.isNotEmpty() && name.length <= 80 && name !in setOf(".", "..")) {
            "A file or folder name of 1–80 characters is required."
        }
        require(!name.endsWith(".") && allowed.matches(name)) {
            "Use letters, numbers, spaces, dots, underscores or hyphens only."
        }
        return name
    }
}

class SafTreeRepository(context: Context) {
    private val resolver = context.contentResolver
    private val preferences = context.getSharedPreferences("emew.saf", Context.MODE_PRIVATE)

    fun selectedTreeUri(): Uri? =
        preferences.getString(KEY_TREE_URI, null)?.let(Uri::parse)

    fun persistTree(uri: Uri) {
        resolver.takePersistableUriPermission(
            uri,
            Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_GRANT_WRITE_URI_PERMISSION
        )
        preferences.edit().putString(KEY_TREE_URI, uri.toString()).apply()
    }

    fun listChildren(parentDocumentId: String? = null): List<SafEntry> {
        val treeUri = selectedTreeUri() ?: return emptyList()
        return try {
            val rootDocumentId = parentDocumentId ?: DocumentsContract.getTreeDocumentId(treeUri)
            val childrenUri = DocumentsContract.buildChildDocumentsUriUsingTree(treeUri, rootDocumentId)
            val projection = arrayOf(
                DocumentsContract.Document.COLUMN_DOCUMENT_ID,
                DocumentsContract.Document.COLUMN_DISPLAY_NAME,
                DocumentsContract.Document.COLUMN_MIME_TYPE
            )
            resolver.query(
                childrenUri, projection, null, null,
                "${DocumentsContract.Document.COLUMN_DISPLAY_NAME} ASC"
            )?.use { cursor ->
                val idColumn = cursor.getColumnIndexOrThrow(DocumentsContract.Document.COLUMN_DOCUMENT_ID)
                val nameColumn = cursor.getColumnIndexOrThrow(DocumentsContract.Document.COLUMN_DISPLAY_NAME)
                val mimeColumn = cursor.getColumnIndexOrThrow(DocumentsContract.Document.COLUMN_MIME_TYPE)
                buildList {
                    while (cursor.moveToNext()) {
                        val mime = cursor.getString(mimeColumn).orEmpty()
                        add(SafEntry(
                            cursor.getString(idColumn),
                            cursor.getString(nameColumn) ?: "(unnamed)",
                            mime,
                            mime == DocumentsContract.Document.MIME_TYPE_DIR
                        ))
                    }
                }
            }.orEmpty()
        } catch (_: SecurityException) {
            emptyList()
        } catch (_: IllegalArgumentException) {
            emptyList()
        }
    }

    fun createDirectory(rawName: String, parentDocumentId: String? = null): SafEntry {
        val name = SafNamePolicy.normalize(rawName)
        val parent = parentDocumentId?.let { documentUri(it) } ?: rootDocumentUri()
        val created = DocumentsContract.createDocument(
            resolver, parent, DocumentsContract.Document.MIME_TYPE_DIR, name
        ) ?: throw IOException("The document provider could not create the folder.")
        return SafEntry(
            DocumentsContract.getDocumentId(created), name,
            DocumentsContract.Document.MIME_TYPE_DIR, true
        )
    }

    fun createTextFile(rawName: String, content: String = "", parentDocumentId: String? = null): SafEntry {
        val name = SafNamePolicy.normalize(rawName)
        require(listOf(".txt", ".md", ".json", ".yaml", ".yml").any { name.endsWith(it, true) }) {
            "Supported text files: .txt, .md, .json, .yaml and .yml."
        }
        val parent = parentDocumentId?.let { documentUri(it) } ?: rootDocumentUri()
        val created = DocumentsContract.createDocument(resolver, parent, "text/plain", name)
            ?: throw IOException("The document provider could not create the file.")
        val id = DocumentsContract.getDocumentId(created)
        try {
            writeText(id, content)
        } catch (error: Exception) {
            runCatching { DocumentsContract.deleteDocument(resolver, created) }
            throw error
        }
        return SafEntry(id, name, "text/plain", false)
    }

    fun readText(documentId: String): String {
        val uri = documentUri(documentId)
        require(isSupportedTextMime(queryMime(uri))) {
            "Only text documents can be opened in the editor."
        }
        val bytes = resolver.openInputStream(uri)?.use { input ->
            val output = ByteArrayOutputStream()
            val buffer = ByteArray(8192)
            var total = 0
            while (true) {
                val count = input.read(buffer)
                if (count < 0) break
                total += count
                require(total <= MAX_TEXT_BYTES) { "Text document exceeds the 1 MiB editor limit." }
                output.write(buffer, 0, count)
            }
            output.toByteArray()
        } ?: throw IOException("The document provider could not open this file.")
        return bytes.toString(Charsets.UTF_8)
    }

    fun writeText(documentId: String, content: String) {
        require(content.toByteArray(Charsets.UTF_8).size <= MAX_TEXT_BYTES) {
            "Text document exceeds the 1 MiB editor limit."
        }
        val uri = documentUri(documentId)
        require(isSupportedTextMime(queryMime(uri))) { "Only text documents can be edited." }
        resolver.openOutputStream(uri, "wt")?.bufferedWriter(Charsets.UTF_8)?.use {
            it.write(content)
        } ?: throw IOException("The document provider could not write this file.")
    }

    fun rename(documentId: String, rawName: String): String {
        val name = SafNamePolicy.normalize(rawName)
        val renamed = DocumentsContract.renameDocument(resolver, documentUri(documentId), name)
            ?: throw IOException("The document provider could not rename this item.")
        return queryDisplayName(renamed) ?: name
    }

    fun delete(documentId: String) {
        val rootId = DocumentsContract.getTreeDocumentId(
            selectedTreeUri() ?: throw IOException("Choose a folder first.")
        )
        require(documentId != rootId) { "Deleting the selected root folder is not allowed." }
        if (!DocumentsContract.deleteDocument(resolver, documentUri(documentId))) {
            throw IOException("The document provider could not delete this item.")
        }
    }

    private fun rootDocumentUri(): Uri {
        val tree = selectedTreeUri() ?: throw IOException("Choose a folder first.")
        return DocumentsContract.buildDocumentUriUsingTree(tree, DocumentsContract.getTreeDocumentId(tree))
    }

    private fun documentUri(documentId: String): Uri {
        require(documentId.isNotBlank() && documentId.length <= 1024) { "Invalid document identifier." }
        val tree = selectedTreeUri() ?: throw IOException("Choose a folder first.")
        return DocumentsContract.buildDocumentUriUsingTree(tree, documentId)
    }

    private fun queryMime(uri: Uri): String =
        resolver.query(uri, arrayOf(DocumentsContract.Document.COLUMN_MIME_TYPE), null, null, null)?.use {
            if (it.moveToFirst()) it.getString(0).orEmpty() else ""
        } ?: throw IOException("The selected document is unavailable.")

    private fun queryDisplayName(uri: Uri): String? =
        resolver.query(uri, arrayOf(DocumentsContract.Document.COLUMN_DISPLAY_NAME), null, null, null)?.use {
            if (it.moveToFirst()) it.getString(0) else null
        }

    private fun isSupportedTextMime(mime: String): Boolean =
        mime == "text/plain" || mime == "text/markdown" ||
            mime == "application/json" || mime == "application/yaml" || mime == "text/yaml"

    companion object {
        private const val MAX_TEXT_BYTES = 1_048_576
        private const val KEY_TREE_URI = "tree_uri"
    }
}
