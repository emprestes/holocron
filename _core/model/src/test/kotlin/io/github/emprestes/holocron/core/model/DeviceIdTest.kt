package io.github.emprestes.holocron.core.model

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith

class DeviceIdTest {
    @Test
    fun `retains a valid identifier`() {
        assertEquals("workstation", DeviceId("workstation").value)
    }

    @Test
    fun `rejects a blank identifier`() {
        assertFailsWith<IllegalArgumentException> { DeviceId(" ") }
    }
}
