package org.ekta.emew.ui.theme

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color

private val LightColors = lightColorScheme(
    primary = Color(0xFF17635D),
    onPrimary = Color.White,
    primaryContainer = Color(0xFFD5E8E1),
    onPrimaryContainer = Color(0xFF20252B),
    secondary = Color(0xFF9A702D),
    background = Color(0xFFE9E1D2),
    onBackground = Color(0xFF20252B),
    surface = Color(0xFFF6F1E8),
    onSurface = Color(0xFF20252B),
    surfaceVariant = Color(0xFFFFFDF8),
    onSurfaceVariant = Color(0xFF535A5C),
    outline = Color(0xFFB8B1A5),
    error = Color(0xFF8E3B35)
)

private val DarkColors = darkColorScheme(
    primary = Color(0xFF55C1B3),
    onPrimary = Color(0xFF062D2A),
    primaryContainer = Color(0xFF244B4B),
    onPrimaryContainer = Color(0xFFE9E1D2),
    secondary = Color(0xFFE0B96E),
    background = Color(0xFF142B35),
    onBackground = Color(0xFFE9E1D2),
    surface = Color(0xFF20252B),
    onSurface = Color(0xFFE9E1D2),
    surfaceVariant = Color(0xFF29343A),
    onSurfaceVariant = Color(0xFFB9C4C2),
    outline = Color(0xFF52646A),
    error = Color(0xFFF08B7E)
)

@Composable
fun EmewTheme(darkTheme: Boolean, content: @Composable () -> Unit) {
    MaterialTheme(
        colorScheme = if (darkTheme) DarkColors else LightColors,
        content = content
    )
}
