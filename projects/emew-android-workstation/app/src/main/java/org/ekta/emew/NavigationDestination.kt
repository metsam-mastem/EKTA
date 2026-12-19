package org.ekta.emew

import androidx.annotation.StringRes

enum class NavigationDestination(@StringRes val labelRes: Int, val glyph: String) {
    HOME(R.string.home, "⌂"),
    TERMINAL(R.string.terminal, ">_"),
    WORKSPACES(R.string.workspaces, "▤"),
    INTELLIGENCE(R.string.intelligence, "◇"),
    LIBRARY(R.string.library, "▦")
}
