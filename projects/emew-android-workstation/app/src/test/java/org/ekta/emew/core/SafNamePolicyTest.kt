package org.ekta.emew.core

import org.junit.Assert.assertEquals
import org.junit.Assert.assertThrows
import org.junit.Test

class SafNamePolicyTest {
    @Test
    fun acceptsPortableFileAndFolderNames() {
        assertEquals("Engineering Notes.md", SafNamePolicy.normalize(" Engineering Notes.md "))
        assertEquals("runtime_cache", SafNamePolicy.normalize("runtime_cache"))
    }

    @Test
    fun rejectsTraversalAndPathSeparators() {
        listOf("..", "../outside.txt", "folder/file.txt", "folder\\file.txt", "/absolute.txt")
            .forEach { value ->
                assertThrows(IllegalArgumentException::class.java) {
                    SafNamePolicy.normalize(value)
                }
            }
    }

    @Test
    fun rejectsTrailingDotAndOversizedNames() {
        assertThrows(IllegalArgumentException::class.java) { SafNamePolicy.normalize("name.") }
        assertThrows(IllegalArgumentException::class.java) { SafNamePolicy.normalize("x".repeat(81)) }
    }
}
