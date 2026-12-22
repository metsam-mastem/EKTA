package org.ekta.emew.core

import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class CommandPolicyTest {
    @Test
    fun acceptsReadOnlyDeviceCommands() {
        assertTrue(CommandPolicy.validate("pwd").allowed)
        assertTrue(CommandPolicy.validate("ls -la").allowed)
        assertTrue(CommandPolicy.validate("getprop ro.build.version.release").allowed)
    }

    @Test
    fun rejectsMutatingAndShellComposedCommands() {
        assertFalse(CommandPolicy.validate("rm -rf /").allowed)
        assertFalse(CommandPolicy.validate("pwd; id").allowed)
        assertFalse(CommandPolicy.validate("ls | cat").allowed)
        assertFalse(CommandPolicy.validate("$(id)").allowed)
        assertFalse(CommandPolicy.validate("echo \"unsafe\"").allowed)
    }

    @Test
    fun rejectsOversizedInput() {
        assertFalse(CommandPolicy.validate("pwd " + "x".repeat(300)).allowed)
    }
}
