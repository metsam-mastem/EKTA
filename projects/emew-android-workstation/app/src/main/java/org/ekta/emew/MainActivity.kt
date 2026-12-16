package org.ekta.emew

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.NavigationRail
import androidx.compose.material3.NavigationRailItem
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.style.TextDirection
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import org.ekta.emew.ui.theme.EmewTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            EmewTheme(darkTheme = isSystemInDarkTheme()) {
                EmewApplication()
            }
        }
    }
}

@Composable
fun EmewApplication() {
    var selected by rememberSaveable { mutableStateOf(NavigationDestination.HOME.name) }
    val destination = NavigationDestination.valueOf(selected)

    Surface(Modifier.fillMaxSize(), color = MaterialTheme.colorScheme.background) {
        androidx.compose.foundation.layout.BoxWithConstraints(Modifier.fillMaxSize()) {
            val expanded = maxWidth >= 600.dp
            Scaffold(
                bottomBar = {
                    if (!expanded) {
                        NavigationBar {
                            NavigationDestination.entries.forEach { item ->
                                NavigationBarItem(
                                    selected = destination == item,
                                    onClick = { selected = item.name },
                                    icon = { Text(item.glyph, fontSize = 17.sp) },
                                    label = { Text(stringResource(item.labelRes), maxLines = 1) }
                                )
                            }
                        }
                    }
                }
            ) { innerPadding ->
                Row(Modifier.fillMaxSize().padding(innerPadding)) {
                    if (expanded) {
                        NavigationRail {
                            NavigationDestination.entries.forEach { item ->
                                NavigationRailItem(
                                    selected = destination == item,
                                    onClick = { selected = item.name },
                                    icon = { Text(item.glyph, fontSize = 17.sp) },
                                    label = { Text(stringResource(item.labelRes)) }
                                )
                            }
                        }
                    }
                    Column(Modifier.weight(1f).fillMaxSize()) {
                        AppHeader()
                        when (destination) {
                            NavigationDestination.HOME -> HomeScreen { selected = it.name }
                            NavigationDestination.TERMINAL -> StatusScreen(
                                title = stringResource(R.string.terminal_title),
                                message = stringResource(R.string.terminal_notice),
                                detail = stringResource(R.string.terminal_prompt),
                                status = stringResource(R.string.status_not_connected)
                            )
                            NavigationDestination.WORKSPACES -> StatusScreen(
                                title = stringResource(R.string.workspace_title),
                                message = stringResource(R.string.workspace_notice),
                                status = stringResource(R.string.status_proposed)
                            )
                            NavigationDestination.INTELLIGENCE -> StatusScreen(
                                title = stringResource(R.string.intelligence_title),
                                message = stringResource(R.string.intelligence_notice),
                                status = stringResource(R.string.status_not_connected)
                            )
                            NavigationDestination.LIBRARY -> StatusScreen(
                                title = stringResource(R.string.library_title),
                                message = stringResource(R.string.library_notice),
                                status = stringResource(R.string.status_proposed)
                            )
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun AppHeader() {
    Row(
        Modifier.fillMaxWidth().padding(horizontal = 20.dp, vertical = 14.dp),
        horizontalArrangement = Arrangement.SpaceBetween,
        verticalAlignment = Alignment.CenterVertically
    ) {
        Column {
            Text("EMEW", style = MaterialTheme.typography.titleLarge)
            Text(
                "ANDROID ENGINEERING WORKSTATION",
                style = MaterialTheme.typography.labelSmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
                letterSpacing = 1.1.sp
            )
        }
        Surface(shape = RoundedCornerShape(50), color = MaterialTheme.colorScheme.primaryContainer) {
            Text(
                "V0.1 · FOUNDATION",
                Modifier.padding(horizontal = 12.dp, vertical = 7.dp),
                style = MaterialTheme.typography.labelSmall,
                color = MaterialTheme.colorScheme.onPrimaryContainer
            )
        }
    }
}

@Composable
private fun HomeScreen(onNavigate: (NavigationDestination) -> Unit) {
    LazyColumn(
        Modifier.fillMaxSize(),
        contentPadding = PaddingValues(horizontal = 20.dp, vertical = 12.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        item {
            Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                Text(stringResource(R.string.dashboard_title), style = MaterialTheme.typography.headlineMedium)
                Text(
                    stringResource(R.string.dashboard_subtitle),
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
            }
        }
        item {
            SectionTitle(stringResource(R.string.quick_actions))
            Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                ActionCard(">_", stringResource(R.string.new_terminal)) { onNavigate(NavigationDestination.TERMINAL) }
                ActionCard("▤", stringResource(R.string.open_workspace)) { onNavigate(NavigationDestination.WORKSPACES) }
                ActionCard("◇", stringResource(R.string.search_knowledge)) { onNavigate(NavigationDestination.INTELLIGENCE) }
                ActionCard("▦", stringResource(R.string.runtime_center)) { onNavigate(NavigationDestination.LIBRARY) }
            }
        }
        item {
            SectionTitle(stringResource(R.string.system_status))
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                StatusCard(Modifier.weight(1f), stringResource(R.string.runtime_status), stringResource(R.string.not_connected))
                StatusCard(Modifier.weight(1f), stringResource(R.string.storage_status), stringResource(R.string.app_private))
            }
        }
        item {
            SectionTitle(stringResource(R.string.recent_activity))
            Card(colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)) {
                Text(stringResource(R.string.foundation_notice), Modifier.padding(16.dp), style = MaterialTheme.typography.bodyMedium)
            }
        }
    }
}

@Composable
private fun SectionTitle(title: String) {
    Text(title, Modifier.padding(bottom = 10.dp, top = 2.dp), style = MaterialTheme.typography.titleMedium)
}

@Composable
private fun ActionCard(glyph: String, title: String, onClick: () -> Unit) {
    Card(
        onClick = onClick,
        modifier = Modifier.fillMaxWidth(),
        shape = RoundedCornerShape(18.dp),
        colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)
    ) {
        Row(
            Modifier.padding(horizontal = 16.dp, vertical = 15.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            Text(glyph, color = MaterialTheme.colorScheme.primary, fontSize = 20.sp)
            Spacer(Modifier.width(14.dp))
            Text(title, style = MaterialTheme.typography.titleSmall)
            Spacer(Modifier.weight(1f))
            Text("›", color = MaterialTheme.colorScheme.onSurfaceVariant, fontSize = 22.sp)
        }
    }
}

@Composable
private fun StatusCard(modifier: Modifier, title: String, value: String) {
    Card(modifier, colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)) {
        Column(Modifier.padding(14.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            Text(title, style = MaterialTheme.typography.labelMedium)
            Text(value, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.primary)
        }
    }
}

@Composable
private fun StatusScreen(title: String, message: String, status: String, detail: String? = null) {
    Column(
        Modifier.fillMaxSize().padding(horizontal = 20.dp, vertical = 18.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Text(title, style = MaterialTheme.typography.headlineMedium)
        Surface(color = MaterialTheme.colorScheme.primaryContainer, shape = RoundedCornerShape(50)) {
            Text(
                status,
                Modifier.padding(horizontal = 12.dp, vertical = 7.dp),
                color = MaterialTheme.colorScheme.onPrimaryContainer,
                style = MaterialTheme.typography.labelMedium
            )
        }
        Card(colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)) {
            Column(Modifier.padding(18.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                Text(message, style = MaterialTheme.typography.bodyLarge)
                if (detail != null) {
                    Text(
                        detail,
                        style = MaterialTheme.typography.bodyMedium.copy(
                            fontFamily = FontFamily.Monospace,
                            textDirection = TextDirection.Ltr
                        ),
                        color = MaterialTheme.colorScheme.primary
                    )
                }
            }
        }
    }
}
