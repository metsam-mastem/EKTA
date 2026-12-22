package org.ekta.emew

import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.junit4.v2.createAndroidComposeRule
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performTextInput
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class EmewNavigationTest {
    @get:Rule
    val composeRule = createAndroidComposeRule<MainActivity>()

    @Test
    fun terminalRunsAllowlistedReadOnlyCommand() {
        composeRule.onNodeWithText("Terminal").performClick()
        composeRule.onNodeWithText("Run command").performClick()
        composeRule.waitUntil(8_000) {
            composeRule.onAllNodesWithText("EXIT 0").fetchSemanticsNodes().isNotEmpty()
        }
        composeRule.onNodeWithText("EXIT 0").assertIsDisplayed()
    }

    @Test
    fun workspaceScreenCreatesPrivateWorkspace() {
        composeRule.onNodeWithText("Workspaces").performClick()
        composeRule.onNodeWithText("Workspace name").performTextInput("instrumented-workspace")
        composeRule.onNodeWithText("Create workspace").performClick()
        composeRule.onNodeWithText("instrumented-workspace").assertIsDisplayed()
    }
}
