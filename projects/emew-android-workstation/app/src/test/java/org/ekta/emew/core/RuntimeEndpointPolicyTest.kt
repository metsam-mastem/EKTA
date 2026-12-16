package org.ekta.emew.core

import org.junit.Assert.assertEquals
import org.junit.Assert.assertThrows
import org.junit.Test

class RuntimeEndpointPolicyTest {
    @Test
    fun acceptsLocalHttpEndpoint() {
        assertEquals("http://localhost:8000", RuntimeEndpointPolicy.normalize("http://localhost:8000/"))
        assertEquals("http://127.0.0.1:8080", RuntimeEndpointPolicy.normalize("http://127.0.0.1:8080"))
    }

    @Test
    fun acceptsHttpsEndpoint() {
        assertEquals("https://runtime.example.test", RuntimeEndpointPolicy.normalize("https://runtime.example.test"))
    }

    @Test
    fun rejectsRemoteCleartextEndpoint() {
        assertThrows(IllegalArgumentException::class.java) {
            RuntimeEndpointPolicy.normalize("http://runtime.example.test:8000")
        }
    }

    @Test
    fun rejectsCredentialsQueryAndFragment() {
        listOf(
            "https://user:secret@runtime.example.test",
            "https://runtime.example.test?token=secret",
            "https://runtime.example.test#fragment"
        ).forEach { endpoint ->
            assertThrows(IllegalArgumentException::class.java) {
                RuntimeEndpointPolicy.normalize(endpoint)
            }
        }
    }

    @Test
    fun rejectsApiPathAndMissingHost() {
        assertThrows(IllegalArgumentException::class.java) {
            RuntimeEndpointPolicy.normalize("https://runtime.example.test/api")
        }
        assertThrows(IllegalArgumentException::class.java) {
            RuntimeEndpointPolicy.normalize("not-a-url")
        }
    }
}
