package org.ekta.emew.core

import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.net.Uri
import android.provider.Settings

sealed class TermuxLaunchResult {
    data object Launched : TermuxLaunchResult()
    data object NotInstalled : TermuxLaunchResult()
    data object PermissionRequired : TermuxLaunchResult()
    data class Failed(val reason: String) : TermuxLaunchResult()
}

object TermuxIntegration {
    const val PACKAGE_NAME = "com.termux"
    const val RUN_COMMAND_PERMISSION = "com.termux.permission.RUN_COMMAND"
    private const val SERVICE_NAME = "com.termux.app.RunCommandService"
    private const val ACTION_RUN_COMMAND = "com.termux.RUN_COMMAND"
    private const val EXTRA_COMMAND_PATH = "com.termux.RUN_COMMAND_PATH"
    private const val EXTRA_ARGUMENTS = "com.termux.RUN_COMMAND_ARGUMENTS"
    private const val EXTRA_WORKDIR = "com.termux.RUN_COMMAND_WORKDIR"
    private const val EXTRA_BACKGROUND = "com.termux.RUN_COMMAND_BACKGROUND"
    private const val EXTRA_SESSION_ACTION = "com.termux.RUN_COMMAND_SESSION_ACTION"
    private const val EXTRA_COMMAND_LABEL = "com.termux.RUN_COMMAND_COMMAND_LABEL"
    private const val EXTRA_COMMAND_DESCRIPTION = "com.termux.RUN_COMMAND_COMMAND_DESCRIPTION"

    fun isInstalled(context: Context): Boolean = try {
        context.packageManager.getPackageInfo(PACKAGE_NAME, 0)
        true
    } catch (_: PackageManager.NameNotFoundException) {
        false
    } catch (_: Exception) {
        false
    }

    fun launchInteractiveShell(context: Context): TermuxLaunchResult {
        if (!isInstalled(context)) return TermuxLaunchResult.NotInstalled
        if (context.checkSelfPermission(RUN_COMMAND_PERMISSION) != PackageManager.PERMISSION_GRANTED) {
            return TermuxLaunchResult.PermissionRequired
        }
        return try {
            val termuxDataDir = context.packageManager.getApplicationInfo(PACKAGE_NAME, 0).dataDir
            val termuxBash = "$termuxDataDir/files/usr/bin/bash"
            val termuxHome = "$termuxDataDir/files/home"
            val intent = Intent(ACTION_RUN_COMMAND).apply {
                setClassName(PACKAGE_NAME, SERVICE_NAME)
                putExtra(EXTRA_COMMAND_PATH, termuxBash)
                putExtra(EXTRA_ARGUMENTS, arrayOf("--login"))
                putExtra(EXTRA_WORKDIR, termuxHome)
                putExtra(EXTRA_BACKGROUND, false)
                putExtra(EXTRA_SESSION_ACTION, "0")
                putExtra(EXTRA_COMMAND_LABEL, "EMEW interactive terminal")
                putExtra(
                    EXTRA_COMMAND_DESCRIPTION,
                    "Opens a user-controlled interactive Bash session in Termux. EMEW does not inject a command."
                )
            }
            context.startService(intent)
            TermuxLaunchResult.Launched
        } catch (error: SecurityException) {
            TermuxLaunchResult.PermissionRequired
        } catch (error: Exception) {
            TermuxLaunchResult.Failed(error.message ?: "Could not start Termux.")
        }
    }

    fun openPermissionSettings(context: Context) {
        val intent = Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS).apply {
            data = Uri.fromParts("package", context.packageName, null)
            addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
        }
        context.startActivity(intent)
    }

    fun openTermux(context: Context) {
        context.packageManager.getLaunchIntentForPackage(PACKAGE_NAME)?.let { intent ->
            intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            context.startActivity(intent)
        }
    }
}
