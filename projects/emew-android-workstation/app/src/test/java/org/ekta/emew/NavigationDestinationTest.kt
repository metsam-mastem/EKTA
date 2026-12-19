package org.ekta.emew

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class NavigationDestinationTest {
    @Test
    fun primaryNavigationContainsExactlyFiveStableDestinations() {
        assertEquals(5, NavigationDestination.entries.size)
        assertEquals(
            listOf("HOME", "TERMINAL", "WORKSPACES", "INTELLIGENCE", "LIBRARY"),
            NavigationDestination.entries.map { it.name }
        )
    }

    @Test
    fun everyDestinationHasAResourceLabelAndGlyph() {
        NavigationDestination.entries.forEach { destination ->
            assertTrue(destination.labelRes > 0)
            assertTrue(destination.glyph.isNotBlank())
        }
    }
}
