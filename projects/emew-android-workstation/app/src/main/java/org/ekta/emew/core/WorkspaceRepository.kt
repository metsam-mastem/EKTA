package org.ekta.emew.core

import android.content.Context
import java.io.File
import java.io.IOException

data class WorkspaceInfo(val name: String, val lastModified: Long)

object WorkspaceNamePolicy {
    private val allowedName = Regex("^[A-Za-z0-9][A-Za-z0-9._ -]{0,47}$")

    fun normalize(raw: String): String {
        val value = raw.trim()
        require(value.isNotEmpty()) { "Workspace name is required." }
        require(value.length <= 48) { "Workspace name must be 48 characters or fewer." }
        require(value != "." && value != "..") { "Relative path names are not allowed." }
        require(!value.endsWith(".")) { "Workspace names cannot end with a dot." }
        require(allowedName.matches(value)) {
            "Use letters, numbers, spaces, dots, underscores or hyphens only."
        }
        return value
    }
}

class WorkspaceRepository(context: Context) {
    private val root = File(context.filesDir, "workspaces")
    val rootPath: String get() = root.absolutePath

    init {
        if (!root.exists() && !root.mkdirs()) {
            throw IOException("Could not initialize the private workspace directory.")
        }
        if (!root.isDirectory) throw IOException("The workspace path is not a directory.")
    }

    fun list(): List<WorkspaceInfo> =
        root.listFiles().orEmpty()
            .filter { it.isDirectory }
            .sortedBy { it.name.lowercase() }
            .map { WorkspaceInfo(it.name, it.lastModified()) }

    fun create(rawName: String): WorkspaceInfo {
        val name = WorkspaceNamePolicy.normalize(rawName)
        val canonicalRoot = root.canonicalFile
        val target = File(root, name).canonicalFile
        require(target.parentFile == canonicalRoot) { "Workspace path escaped its storage boundary." }
        if (!target.mkdir()) throw IOException("Workspace already exists or could not be created.")
        try {
            File(target, ".emew-workspace").writeText("format=1\nname=$name\n", Charsets.UTF_8)
        } catch (error: Exception) {
            target.deleteRecursively()
            throw error
        }
        return WorkspaceInfo(name, target.lastModified())
    }
}
