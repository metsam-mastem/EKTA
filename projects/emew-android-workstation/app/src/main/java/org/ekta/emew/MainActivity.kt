package org.ekta.emew

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.style.TextDirection
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import org.ekta.emew.core.RuntimeInspector
import org.ekta.emew.core.SafeCommandRunner
import org.ekta.emew.core.SafTreeRepository
import org.ekta.emew.core.WorkspaceRepository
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
        BoxWithConstraints(Modifier.fillMaxSize()) {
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
                            NavigationDestination.TERMINAL -> TerminalScreen()
                            NavigationDestination.WORKSPACES -> WorkspacesScreen()
                            NavigationDestination.INTELLIGENCE -> RuntimeScreen()
                            NavigationDestination.LIBRARY -> LibraryScreen()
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
                "V0.2 · LOCAL CORE",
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
                ActionCard("◇", stringResource(R.string.runtime_center)) { onNavigate(NavigationDestination.INTELLIGENCE) }
                ActionCard("▦", stringResource(R.string.open_library)) { onNavigate(NavigationDestination.LIBRARY) }
            }
        }
        item {
            SectionTitle(stringResource(R.string.system_status))
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                StatusCard(Modifier.weight(1f), stringResource(R.string.runtime_status), stringResource(R.string.runtime_local))
                StatusCard(Modifier.weight(1f), stringResource(R.string.storage_status), stringResource(R.string.app_private))
            }
        }
        item {
            SectionTitle(stringResource(R.string.recent_activity))
            Card(colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)) {
                Text(
                    stringResource(R.string.local_core_notice),
                    Modifier.padding(16.dp),
                    style = MaterialTheme.typography.bodyMedium
                )
            }
        }
    }
}

@Composable
private fun TerminalScreen() {
    var command by rememberSaveable { mutableStateOf("pwd") }
    var output by rememberSaveable { mutableStateOf("") }
    var status by rememberSaveable { mutableStateOf("READY") }
    var running by rememberSaveable { mutableStateOf(false) }
    val scope = rememberCoroutineScope()

    LazyColumn(
        Modifier.fillMaxSize(),
        contentPadding = PaddingValues(horizontal = 20.dp, vertical = 12.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp)
    ) {
        item {
            Text(stringResource(R.string.terminal_title), style = MaterialTheme.typography.headlineMedium)
            Text(
                stringResource(R.string.terminal_notice),
                style = MaterialTheme.typography.bodyMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
        item {
            Surface(color = MaterialTheme.colorScheme.primaryContainer, shape = RoundedCornerShape(50)) {
                Text(
                    status,
                    Modifier.padding(horizontal = 12.dp, vertical = 7.dp),
                    color = MaterialTheme.colorScheme.onPrimaryContainer,
                    style = MaterialTheme.typography.labelMedium
                )
            }
        }
        item {
            OutlinedTextField(
                value = command,
                onValueChange = { command = it },
                modifier = Modifier.fillMaxWidth(),
                label = { Text(stringResource(R.string.command_input)) },
                singleLine = true,
                textStyle = MaterialTheme.typography.bodyLarge.copy(fontFamily = FontFamily.Monospace)
            )
            Button(
                onClick = {
                    running = true
                    status = "RUNNING"
                    scope.launch {
                        val result = withContext(Dispatchers.IO) {
                            SafeCommandRunner().execute(command)
                        }
                        output = result.output
                        status = if (result.timedOut) "TIMEOUT"
                        else if (result.exitCode == 0) "EXIT 0"
                        else "EXIT ${result.exitCode ?: "REJECTED"}"
                        running = false
                    }
                },
                enabled = !running && command.isNotBlank(),
                modifier = Modifier.padding(top = 10.dp)
            ) {
                Text(if (running) stringResource(R.string.command_running) else stringResource(R.string.run_command))
            }
        }
        item {
            SectionTitle(stringResource(R.string.command_output))
            Card(colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)) {
                Text(
                    output.ifBlank { stringResource(R.string.command_output_empty) },
                    Modifier.fillMaxWidth().padding(16.dp),
                    style = MaterialTheme.typography.bodySmall.copy(
                        fontFamily = FontFamily.Monospace,
                        textDirection = TextDirection.Ltr
                    )
                )
            }
        }
        item {
            Text(
                stringResource(R.string.allowed_commands) + ": " + SafeCommandRunner.allowedCommands.joinToString(", "),
                style = MaterialTheme.typography.labelSmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
    }
}

@Composable
private fun WorkspacesScreen() {
    val context = LocalContext.current
    val workspaceRepository = remember(context) { WorkspaceRepository(context) }
    val safRepository = remember(context) { SafTreeRepository(context) }
    var workspaceName by rememberSaveable { mutableStateOf("") }
    var workspaces by remember { mutableStateOf(workspaceRepository.list()) }
    var message by rememberSaveable { mutableStateOf("") }
    var selectedTree by remember { mutableStateOf(safRepository.selectedTreeUri()) }
    var entries by remember { mutableStateOf(safRepository.listChildren()) }

    val folderPicker = rememberLauncherForActivityResult(
        contract = ActivityResultContracts.OpenDocumentTree()
    ) { uri ->
        if (uri != null) {
            val saved = runCatching { safRepository.persistTree(uri) }.isSuccess
            if (saved) {
                selectedTree = uri
                entries = safRepository.listChildren()
                message = context.getString(R.string.folder_access_saved)
            } else {
                message = context.getString(R.string.folder_access_failed)
            }
        }
    }

    LazyColumn(
        Modifier.fillMaxSize(),
        contentPadding = PaddingValues(horizontal = 20.dp, vertical = 12.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp)
    ) {
        item {
            Text(stringResource(R.string.workspace_title), style = MaterialTheme.typography.headlineMedium)
            Text(
                stringResource(R.string.workspace_notice),
                style = MaterialTheme.typography.bodyMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
        item {
            SectionTitle(stringResource(R.string.private_workspaces))
            OutlinedTextField(
                value = workspaceName,
                onValueChange = { workspaceName = it },
                modifier = Modifier.fillMaxWidth(),
                label = { Text(stringResource(R.string.workspace_name)) },
                singleLine = true
            )
            Button(
                onClick = {
                    message = runCatching {
                        workspaceRepository.create(workspaceName)
                        workspaceName = ""
                        workspaces = workspaceRepository.list()
                        context.getString(R.string.workspace_created)
                    }.getOrElse { error ->
                        error.message ?: context.getString(R.string.workspace_create_failed)
                    }
                },
                modifier = Modifier.padding(top = 10.dp),
                enabled = workspaceName.isNotBlank()
            ) {
                Text(stringResource(R.string.create_workspace))
            }
            if (message.isNotBlank()) {
                Text(message, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.primary)
            }
        }
        if (workspaces.isEmpty()) {
            item { Text(stringResource(R.string.workspace_empty), color = MaterialTheme.colorScheme.onSurfaceVariant) }
        } else {
            items(workspaces, key = { it.name }) { workspace ->
                Card(colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)) {
                    Column(Modifier.fillMaxWidth().padding(14.dp)) {
                        Text(workspace.name, style = MaterialTheme.typography.titleSmall)
                        Text(
                            workspaceRepository.rootPath,
                            style = MaterialTheme.typography.labelSmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant
                        )
                    }
                }
            }
        }
        item {
            SectionTitle(stringResource(R.string.external_folder_access))
            Text(
                stringResource(R.string.saf_notice),
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
            Button(onClick = { folderPicker.launch(null) }) {
                Text(stringResource(R.string.choose_folder))
            }
            selectedTree?.let {
                Text(
                    stringResource(R.string.selected_folder) + ": " + (it.lastPathSegment ?: it.toString()),
                    style = MaterialTheme.typography.labelSmall
                )
            }
        }
        if (entries.isNotEmpty()) {
            item { SectionTitle(stringResource(R.string.folder_contents)) }
            items(entries, key = { it.documentId }) { entry ->
                Row(
                    Modifier.fillMaxWidth().padding(vertical = 5.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    Text(if (entry.isDirectory) "DIR" else "FILE", color = MaterialTheme.colorScheme.primary)
                    Spacer(Modifier.width(12.dp))
                    Text(entry.displayName, style = MaterialTheme.typography.bodyMedium)
                }
            }
        }
    }
}

@Composable
private fun RuntimeScreen() {
    val context = LocalContext.current
    val runtime = remember(context) { RuntimeInspector.inspect(context) }
    LazyColumn(
        Modifier.fillMaxSize(),
        contentPadding = PaddingValues(horizontal = 20.dp, vertical = 12.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp)
    ) {
        item {
            Text(stringResource(R.string.runtime_title), style = MaterialTheme.typography.headlineMedium)
            Text(
                stringResource(R.string.runtime_notice),
                style = MaterialTheme.typography.bodyMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
        }
        item {
            RuntimeValue(stringResource(R.string.android_version), runtime.androidVersion)
            RuntimeValue(stringResource(R.string.api_level), runtime.apiLevel.toString())
            RuntimeValue(stringResource(R.string.supported_abis), runtime.supportedAbis)
            RuntimeValue(stringResource(R.string.cpu_cores), runtime.cpuCores.toString())
            RuntimeValue(stringResource(R.string.heap_limit), "${runtime.maxHeapMb} MB")
            RuntimeValue(stringResource(R.string.total_memory), "${runtime.totalMemoryMb} MB")
            RuntimeValue(stringResource(R.string.available_memory), "${runtime.availableMemoryMb} MB")
        }
        item {
            SectionTitle(stringResource(R.string.integration_status))
            StatusCard(Modifier.fillMaxWidth(), "MCP / RAG / Git", stringResource(R.string.integration_pending))
        }
    }
}

@Composable
private fun LibraryScreen() {
    Column(
        Modifier.fillMaxSize().padding(horizontal = 20.dp, vertical = 18.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Text(stringResource(R.string.library_title), style = MaterialTheme.typography.headlineMedium)
        Text(
            stringResource(R.string.library_notice),
            style = MaterialTheme.typography.bodyMedium,
            color = MaterialTheme.colorScheme.onSurfaceVariant
        )
        StatusCard(Modifier.fillMaxWidth(), stringResource(R.string.offline_catalog), stringResource(R.string.catalog_pending))
    }
}

@Composable
private fun RuntimeValue(label: String, value: String) {
    Card(colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)) {
        Row(
            Modifier.fillMaxWidth().padding(14.dp),
            horizontalArrangement = Arrangement.SpaceBetween,
            verticalAlignment = Alignment.CenterVertically
        ) {
            Text(label, style = MaterialTheme.typography.labelMedium)
            Text(value, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.primary)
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
