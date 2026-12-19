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
import org.ekta.emew.core.EktaRuntimeClient
import org.ekta.emew.core.RuntimeInspector
import org.ekta.emew.core.SafeCommandRunner
import org.ekta.emew.core.SafTreeRepository
import org.ekta.emew.core.TermuxIntegration
import org.ekta.emew.core.TermuxLaunchResult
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
    val context = LocalContext.current
    val termuxNotInstalledMessage = stringResource(R.string.termux_not_installed)
    val termuxPermissionRequiredMessage = stringResource(R.string.termux_permission_required)
    val termuxLaunchFailedMessage = stringResource(R.string.termux_launch_failed)
    var termuxStatus by rememberSaveable { mutableStateOf("") }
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
            SectionTitle("PTY runtime")
            Text(
                stringResource(R.string.termux_setup_notice),
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
            OutlinedButton(
                onClick = {
                    termuxStatus = when (val result = TermuxIntegration.launchInteractiveShell(context)) {
                        TermuxLaunchResult.Launched -> "Termux terminal session requested."
                        TermuxLaunchResult.NotInstalled -> termuxNotInstalledMessage
                        TermuxLaunchResult.PermissionRequired -> termuxPermissionRequiredMessage
                        is TermuxLaunchResult.Failed -> termuxLaunchFailedMessage + ": " + result.reason
                    }
                },
                modifier = Modifier.fillMaxWidth()
            ) {
                Text(stringResource(R.string.open_termux_pty))
            }
            if (termuxStatus.isNotBlank()) {
                Text(termuxStatus, style = MaterialTheme.typography.bodySmall,
                    color = MaterialTheme.colorScheme.primary)
                if (termuxStatus == termuxPermissionRequiredMessage) {
                    TextButton(onClick = { TermuxIntegration.openPermissionSettings(context) }) {
                        Text("Open EMEW app permissions")
                    }
                }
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
    val folderAccessSavedMessage = stringResource(R.string.folder_access_saved)
    val folderAccessFailedMessage = stringResource(R.string.folder_access_failed)
    val workspaceCreatedMessage = stringResource(R.string.workspace_created)
    val workspaceCreateFailedMessage = stringResource(R.string.workspace_create_failed)
    val workspaceRepository = remember(context) { WorkspaceRepository(context) }
    val safRepository = remember(context) { SafTreeRepository(context) }
    var workspaceName by rememberSaveable { mutableStateOf("") }
    var workspaces by remember { mutableStateOf(workspaceRepository.list()) }
    var message by rememberSaveable { mutableStateOf("") }
    var selectedTree by remember { mutableStateOf(safRepository.selectedTreeUri()) }
    var entries by remember { mutableStateOf(safRepository.listChildren()) }
    var entryName by rememberSaveable { mutableStateOf("") }
    var selectedFileId by rememberSaveable { mutableStateOf("") }
    var selectedFileName by rememberSaveable { mutableStateOf("") }
    var editorText by rememberSaveable { mutableStateOf("") }
    val scope = rememberCoroutineScope()

    val folderPicker = rememberLauncherForActivityResult(
        contract = ActivityResultContracts.OpenDocumentTree()
    ) { uri ->
        if (uri != null) {
            val saved = runCatching { safRepository.persistTree(uri) }.isSuccess
            if (saved) {
                selectedTree = uri
                entries = safRepository.listChildren()
                message = folderAccessSavedMessage
            } else {
                message = folderAccessFailedMessage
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
                        workspaceCreatedMessage
                    }.getOrElse { error ->
                        error.message ?: workspaceCreateFailedMessage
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
        if (selectedTree != null) {
            item {
                SectionTitle(stringResource(R.string.folder_contents))
                OutlinedTextField(
                    value = entryName,
                    onValueChange = { entryName = it },
                    modifier = Modifier.fillMaxWidth(),
                    label = { Text("File or folder name") },
                    singleLine = true
                )
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    Button(
                        enabled = entryName.isNotBlank(),
                        onClick = {
                            scope.launch {
                                message = runCatching {
                                    withContext(Dispatchers.IO) { safRepository.createDirectory(entryName) }
                                    entries = withContext(Dispatchers.IO) { safRepository.listChildren() }
                                    entryName = ""
                                    "Folder created."
                                }.getOrElse { it.message ?: "Folder creation failed." }
                            }
                        }
                    ) { Text("New folder") }
                    Button(
                        enabled = entryName.isNotBlank(),
                        onClick = {
                            scope.launch {
                                message = runCatching {
                                    withContext(Dispatchers.IO) { safRepository.createTextFile(entryName) }
                                    entries = withContext(Dispatchers.IO) { safRepository.listChildren() }
                                    entryName = ""
                                    "Text file created."
                                }.getOrElse { it.message ?: "File creation failed." }
                            }
                        }
                    ) { Text("New text file") }
                }
            }
            if (entries.isEmpty()) {
                item { Text("The selected folder is empty.", color = MaterialTheme.colorScheme.onSurfaceVariant) }
            } else {
                items(entries, key = { it.documentId }) { entry ->
                    Card(
                        onClick = {
                            if (!entry.isDirectory) {
                                selectedFileId = entry.documentId
                                selectedFileName = entry.displayName
                                scope.launch {
                                    message = runCatching {
                                        editorText = withContext(Dispatchers.IO) {
                                            safRepository.readText(entry.documentId)
                                        }
                                        "File opened."
                                    }.getOrElse { it.message ?: "File could not be opened." }
                                }
                            }
                        },
                        colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)
                    ) {
                        Row(
                            Modifier.fillMaxWidth().padding(horizontal = 12.dp, vertical = 8.dp),
                            verticalAlignment = Alignment.CenterVertically
                        ) {
                            Column(Modifier.weight(1f)) {
                                Text(if (entry.isDirectory) "DIR · " + entry.displayName else "FILE · " + entry.displayName)
                                Text(entry.mimeType, style = MaterialTheme.typography.labelSmall,
                                    color = MaterialTheme.colorScheme.onSurfaceVariant)
                            }
                            TextButton(
                                onClick = {
                                    scope.launch {
                                        message = runCatching {
                                            withContext(Dispatchers.IO) { safRepository.delete(entry.documentId) }
                                            entries = withContext(Dispatchers.IO) { safRepository.listChildren() }
                                            if (selectedFileId == entry.documentId) {
                                                selectedFileId = ""
                                                editorText = ""
                                            }
                                            "Item deleted."
                                        }.getOrElse { it.message ?: "Delete failed." }
                                    }
                                }
                            ) { Text("Delete") }
                        }
                    }
                }
            }
        }
        if (selectedFileId.isNotBlank()) {
            item {
                SectionTitle(selectedFileName)
                OutlinedTextField(
                    value = editorText,
                    onValueChange = { editorText = it },
                    modifier = Modifier.fillMaxWidth().heightIn(min = 180.dp),
                    label = { Text("UTF-8 text editor · 1 MiB limit") },
                    textStyle = MaterialTheme.typography.bodySmall.copy(fontFamily = FontFamily.Monospace)
                )
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    Button(
                        onClick = {
                            scope.launch {
                                message = runCatching {
                                    withContext(Dispatchers.IO) { safRepository.writeText(selectedFileId, editorText) }
                                    "File saved."
                                }.getOrElse { it.message ?: "Save failed." }
                            }
                        }
                    ) { Text("Save") }
                    OutlinedButton(
                        enabled = entryName.isNotBlank(),
                        onClick = {
                            scope.launch {
                                message = runCatching {
                                    selectedFileName = withContext(Dispatchers.IO) {
                                        safRepository.rename(selectedFileId, entryName)
                                    }
                                    entries = withContext(Dispatchers.IO) { safRepository.listChildren() }
                                    entryName = ""
                                    "File renamed."
                                }.getOrElse { it.message ?: "Rename failed." }
                            }
                        }
                    ) { Text("Rename") }
                    TextButton(onClick = { selectedFileId = ""; selectedFileName = ""; editorText = "" }) {
                        Text("Close")
                    }
                }
            }
        }
    }
}

@Composable
private fun RuntimeScreen() {
    val context = LocalContext.current
    val runtimeNotConnectedMessage = stringResource(R.string.runtime_not_connected)
    val runtimeConnectedMessage = stringResource(R.string.runtime_connected)
    val runtimeUnavailableMessage = stringResource(R.string.runtime_unavailable)
    val storedClient = remember(context) { EktaRuntimeClient(context) }
    var endpoint by rememberSaveable { mutableStateOf(storedClient.endpoint) }
    var status by rememberSaveable { mutableStateOf(runtimeNotConnectedMessage) }
    var loading by rememberSaveable { mutableStateOf(false) }
    var health by remember { mutableStateOf<org.ekta.emew.core.RuntimeHealth?>(null) }
    var graph by remember { mutableStateOf<org.ekta.emew.core.RuntimeGraphSummary?>(null) }
    var repository by remember { mutableStateOf<org.ekta.emew.core.RuntimeRepositoryActivity?>(null) }
    val scope = rememberCoroutineScope()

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
            OutlinedTextField(
                value = endpoint,
                onValueChange = { endpoint = it },
                modifier = Modifier.fillMaxWidth(),
                label = { Text(stringResource(R.string.runtime_endpoint)) },
                singleLine = true
            )
            Button(
                onClick = {
                    loading = true
                    scope.launch {
                        try {
                            storedClient.saveEndpoint(endpoint)
                            val active = EktaRuntimeClient(context, endpoint)
                            val snapshot = withContext(Dispatchers.IO) {
                                val liveHealth = active.health()
                                val liveGraph = active.graphSummary()
                                val liveRepository = if (org.ekta.emew.core.RuntimeEndpointPolicy.isLoopback(active.endpoint)) {
                                    active.repositoryActivity(".")
                                } else null
                                Triple(liveHealth, liveGraph, liveRepository)
                            }
                            health = snapshot.first
                            graph = snapshot.second
                            repository = snapshot.third
                            status = runtimeConnectedMessage +
                                " · ${snapshot.first.runtime} ${snapshot.first.version}"
                        } catch (error: Exception) {
                            health = null
                            graph = null
                            repository = null
                            status = runtimeUnavailableMessage +
                                ": ${error.message ?: error.javaClass.simpleName}"
                        } finally {
                            loading = false
                        }
                    }
                },
                enabled = !loading && endpoint.isNotBlank()
            ) {
                Text(if (loading) stringResource(R.string.command_running) else stringResource(R.string.connect_runtime))
            }
            Text(status, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.primary)
        }
        item {
            SectionTitle(stringResource(R.string.system_status))
            val runtime = remember(context) { RuntimeInspector.inspect(context) }
            RuntimeValue(stringResource(R.string.android_version), runtime.androidVersion)
            RuntimeValue(stringResource(R.string.api_level), runtime.apiLevel.toString())
            RuntimeValue(stringResource(R.string.supported_abis), runtime.supportedAbis)
            RuntimeValue(stringResource(R.string.cpu_cores), runtime.cpuCores.toString())
            RuntimeValue(stringResource(R.string.heap_limit), "${runtime.maxHeapMb} MB")
            RuntimeValue(stringResource(R.string.total_memory), "${runtime.totalMemoryMb} MB")
            RuntimeValue(stringResource(R.string.available_memory), "${runtime.availableMemoryMb} MB")
        }
        graph?.let { value ->
            item {
                SectionTitle(stringResource(R.string.integration_status))
                RuntimeValue(stringResource(R.string.runtime_graph_nodes), value.nodeCount.toString())
                RuntimeValue(stringResource(R.string.runtime_graph_edges), value.edgeCount.toString())
                RuntimeValue(stringResource(R.string.runtime_resolved_edges), value.resolvedEdgeCount.toString())
                RuntimeValue("Unresolved edges", value.unresolvedEdgeCount.toString())
            }
        }
        repository?.let { value ->
            item {
                SectionTitle(stringResource(R.string.runtime_repo_activity))
                RuntimeValue(stringResource(R.string.runtime_branch), value.branch)
                RuntimeValue(stringResource(R.string.runtime_head), value.head.take(12))
                RuntimeValue(stringResource(R.string.runtime_tracked_files), value.trackedFileCount.toString())
                RuntimeValue(stringResource(R.string.runtime_changes), value.workingTreeChangeCount.toString())
                RuntimeValue(stringResource(R.string.runtime_commits_3d), value.commitCount3d.toString())
                RuntimeValue(stringResource(R.string.runtime_commits_30d), value.commitCount30d.toString())
            }
        }
    }
}

@Composable
private fun LibraryScreen() {
    val context = LocalContext.current
    val docsCountLabel = stringResource(R.string.docs_count)
    val catalogEntriesLabel = stringResource(R.string.catalog_entries)
    val docsEmptyMessage = stringResource(R.string.docs_empty)
    val searchResultsLabel = stringResource(R.string.search_results)
    val runtimeClient = remember(context) { EktaRuntimeClient(context) }
    var selectedTab by rememberSaveable { mutableIntStateOf(0) }
    var documents by remember { mutableStateOf<List<org.ekta.emew.core.RuntimeDocument>>(emptyList()) }
    var catalogItems by remember { mutableStateOf<List<org.ekta.emew.core.RuntimeCatalogEntry>>(emptyList()) }
    var searchQuery by rememberSaveable { mutableStateOf("") }
    var searchResults by remember { mutableStateOf<List<org.ekta.emew.core.RuntimeSearchResult>>(emptyList()) }
    var searchStatus by rememberSaveable { mutableStateOf("") }
    var selectedPath by rememberSaveable { mutableStateOf("") }
    var documentContent by rememberSaveable { mutableStateOf("") }
    var status by rememberSaveable { mutableStateOf("") }
    var loading by rememberSaveable { mutableStateOf(false) }
    val scope = rememberCoroutineScope()

    LaunchedEffect(runtimeClient.endpoint, selectedTab) {
        loading = true
        selectedPath = ""
        documentContent = ""
        try {
            if (selectedTab == 0) {
                val index = withContext(Dispatchers.IO) { runtimeClient.documentationIndex() }
                documents = index.items
                status = "${index.count} · ${docsCountLabel}"
            } else {
                catalogItems = withContext(Dispatchers.IO) {
                    when (selectedTab) {
                        1 -> runtimeClient.pluginCatalog()
                        2 -> runtimeClient.agentCatalog()
                        3 -> runtimeClient.capabilityCatalog()
                        else -> emptyList()
                    }
                }
                status = "${catalogItems.size} · ${catalogEntriesLabel}"
            }
        } catch (error: Exception) {
            status = error.message ?: docsEmptyMessage
        } finally {
            loading = false
        }
    }

    LazyColumn(
        Modifier.fillMaxSize(),
        contentPadding = PaddingValues(horizontal = 20.dp, vertical = 18.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp)
    ) {
        item {
            Text(stringResource(R.string.library_title), style = MaterialTheme.typography.headlineMedium)
            Text(stringResource(R.string.library_notice), style = MaterialTheme.typography.bodyMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant)
            TabRow(selectedTabIndex = selectedTab) {
                listOf(
                    R.string.tab_documents, R.string.tab_plugins, R.string.tab_agents, R.string.tab_capabilities,
                    R.string.tab_search
                ).forEachIndexed { index, label ->
                    Tab(
                        selected = selectedTab == index,
                        onClick = { selectedTab = index },
                        text = { Text(stringResource(label), maxLines = 1) }
                    )
                }
            }
            Text(status, style = MaterialTheme.typography.labelMedium, color = MaterialTheme.colorScheme.primary)
        }
        if (selectedPath.isNotBlank()) {
            item {
                OutlinedButton(onClick = { selectedPath = ""; documentContent = "" }) {
                    Text(stringResource(R.string.docs_back))
                }
                Text(selectedPath, style = MaterialTheme.typography.titleMedium)
                Card(colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)) {
                    Text(documentContent, Modifier.fillMaxWidth().padding(16.dp),
                        style = MaterialTheme.typography.bodySmall)
                }
            }
        } else if (selectedTab == 0) {
            if (documents.isEmpty()) {
                item { Text(if (loading) stringResource(R.string.docs_loading) else stringResource(R.string.docs_empty)) }
            } else {
                items(documents, key = { it.path }) { document ->
                    Card(
                        onClick = {
                            selectedPath = document.path
                            loading = true
                            scope.launch {
                                try {
                                    documentContent = withContext(Dispatchers.IO) {
                                        runtimeClient.documentContent(document.path)
                                    }
                                } catch (error: Exception) {
                                    documentContent = error.message ?: "Document could not be loaded."
                                } finally {
                                    loading = false
                                }
                            }
                        },
                        colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)
                    ) {
                        Column(Modifier.fillMaxWidth().padding(14.dp)) {
                            Text(document.title, style = MaterialTheme.typography.titleSmall)
                            Text(document.path, style = MaterialTheme.typography.labelSmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant)
                        }
                    }
                }
            }
        } else if (selectedTab == 4) {
            item {
                OutlinedTextField(
                    value = searchQuery,
                    onValueChange = { searchQuery = it },
                    modifier = Modifier.fillMaxWidth(),
                    label = { Text(stringResource(R.string.knowledge_search)) },
                    singleLine = true
                )
                Button(
                    enabled = searchQuery.isNotBlank() && !loading,
                    onClick = {
                        loading = true
                        scope.launch {
                            try {
                                searchResults = withContext(Dispatchers.IO) {
                                    runtimeClient.searchKnowledge(searchQuery)
                                }
                                searchStatus = "${searchResults.size} · ${searchResultsLabel}"
                            } catch (error: Exception) {
                                searchStatus = error.message ?: docsEmptyMessage
                            } finally {
                                loading = false
                            }
                        }
                    }
                ) { Text(stringResource(R.string.search_action)) }
                Text(searchStatus, style = MaterialTheme.typography.labelMedium,
                    color = MaterialTheme.colorScheme.primary)
            }
            if (searchResults.isEmpty()) {
                item { Text(if (loading) stringResource(R.string.docs_loading) else stringResource(R.string.search_empty)) }
            } else {
                items(searchResults, key = { it.id }) { result ->
                    Card(colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)) {
                        Column(Modifier.fillMaxWidth().padding(14.dp), verticalArrangement = Arrangement.spacedBy(5.dp)) {
                            Text(result.title, style = MaterialTheme.typography.titleSmall)
                            Text(result.id + " · " + result.kind + " · " + result.score,
                                style = MaterialTheme.typography.labelSmall,
                                color = MaterialTheme.colorScheme.primary)
                            if (result.snippet.isNotBlank()) Text(result.snippet, style = MaterialTheme.typography.bodySmall)
                            if (result.sourceFile.isNotBlank()) Text(result.sourceFile,
                                style = MaterialTheme.typography.labelSmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant)
                        }
                    }
                }
            }
        } else if (catalogItems.isEmpty()) {
            item { Text(if (loading) stringResource(R.string.docs_loading) else stringResource(R.string.docs_empty)) }
        } else {
            items(catalogItems, key = { it.id }) { item ->
                Card(colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface)) {
                    Column(Modifier.fillMaxWidth().padding(14.dp), verticalArrangement = Arrangement.spacedBy(5.dp)) {
                        Text(item.title, style = MaterialTheme.typography.titleSmall)
                        Text(item.id, style = MaterialTheme.typography.labelSmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant)
                        Text(item.status.uppercase(), style = MaterialTheme.typography.labelMedium,
                            color = MaterialTheme.colorScheme.primary)
                        if (item.description.isNotBlank()) Text(item.description, style = MaterialTheme.typography.bodySmall)
                        if (item.details.isNotBlank()) Text(item.details, style = MaterialTheme.typography.labelSmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
            }
        }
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
