package org.ekta.emew.core

import android.content.Context
import android.content.Intent
import android.net.Uri
import android.provider.DocumentsContract

data class SafEntry(
    val documentId: String,
    val displayName: String,
    val mimeType: String,
    val isDirectory: Boolean
)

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

    fun listChildren(): List<SafEntry> {
        val treeUri = selectedTreeUri() ?: return emptyList()
        return try {
            val rootDocumentId = DocumentsContract.getTreeDocumentId(treeUri)
            val childrenUri = DocumentsContract.buildChildDocumentsUriUsingTree(treeUri, rootDocumentId)
            val projection = arrayOf(
                DocumentsContract.Document.COLUMN_DOCUMENT_ID,
                DocumentsContract.Document.COLUMN_DISPLAY_NAME,
                DocumentsContract.Document.COLUMN_MIME_TYPE
            )
            resolver.query(
                childrenUri,
                projection,
                null,
                null,
                "${DocumentsContract.Document.COLUMN_DISPLAY_NAME} ASC"
            )?.use { cursor ->
                val idColumn = cursor.getColumnIndexOrThrow(DocumentsContract.Document.COLUMN_DOCUMENT_ID)
                val nameColumn = cursor.getColumnIndexOrThrow(DocumentsContract.Document.COLUMN_DISPLAY_NAME)
                val mimeColumn = cursor.getColumnIndexOrThrow(DocumentsContract.Document.COLUMN_MIME_TYPE)
                buildList {
                    while (cursor.moveToNext()) {
                        val mime = cursor.getString(mimeColumn).orEmpty()
                        add(
                            SafEntry(
                                documentId = cursor.getString(idColumn),
                                displayName = cursor.getString(nameColumn) ?: "(unnamed)",
                                mimeType = mime,
                                isDirectory = mime == DocumentsContract.Document.MIME_TYPE_DIR
                            )
                        )
                    }
                }
            }.orEmpty()
        } catch (_: SecurityException) {
            emptyList()
        } catch (_: IllegalArgumentException) {
            emptyList()
        }
    }

    companion object {
        private const val KEY_TREE_URI = "tree_uri"
    }
}
