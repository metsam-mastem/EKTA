package org.ekta.emew.core

import org.junit.Assert.assertEquals
import org.junit.Assert.assertThrows
import org.junit.Test

class WorkspaceNamePolicyTest {
    @Test
    fun normalizesSafeNames() {
        assertEquals("demo-project 01", WorkspaceNamePolicy.normalize("  demo-project 01  "))
    }

    @Test
    fun rejectsPathTraversalAndSeparators() {
        assertThrows(IllegalArgumentException::class.java) { WorkspaceNamePolicy.normalize("..") }
        assertThrows(IllegalArgumentException::class.java) { WorkspaceNamePolicy.normalize("../escape") }
        assertThrows(IllegalArgumentException::class.java) { WorkspaceNamePolicy.normalize("a/b") }
    }

    @Test
    fun rejectsEmptyAndOverlongNames() {
        assertThrows(IllegalArgumentException::class.java) { WorkspaceNamePolicy.normalize("   ") }
        assertThrows(IllegalArgumentException::class.java) { WorkspaceNamePolicy.normalize("x".repeat(49)) }
    }
}
