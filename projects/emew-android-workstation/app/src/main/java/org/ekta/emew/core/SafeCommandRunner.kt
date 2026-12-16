package org.ekta.emew.core

import java.io.BufferedReader
import java.io.InputStreamReader
import java.util.concurrent.TimeUnit

data class CommandValidation(val allowed: Boolean, val normalizedCommand: String = "", val reason: String = "")
data class CommandResult(val output: String, val exitCode: Int?, val timedOut: Boolean = false)

object CommandPolicy {
    val allowedCommands = listOf("pwd", "id", "uname", "getprop", "date", "df", "ls")
    private val safeToken = Regex("[A-Za-z0-9_./:=+-]+")

    fun validate(input: String): CommandValidation {
        val command = input.trim()
        if (command.isEmpty()) return CommandValidation(false, reason = "Enter a command.")
        if (command.length > 256) return CommandValidation(false, reason = "Command exceeds 256 characters.")
        val tokens = command.split(Regex("\\s+"))
        if (tokens.first() !in allowedCommands) {
            return CommandValidation(false, reason = "This command is not in the read-only allowlist.")
        }
        if (tokens.any { !safeToken.matches(it) }) {
            return CommandValidation(false, reason = "Shell operators, quoting and substitutions are blocked.")
        }
        return CommandValidation(true, tokens.joinToString(" "))
    }
}

class SafeCommandRunner {
    fun execute(input: String, timeoutMillis: Long = 4_000): CommandResult {
        val validation = CommandPolicy.validate(input)
        if (!validation.allowed) return CommandResult(validation.reason, exitCode = null)

        return try {
            val process = ProcessBuilder(*validation.normalizedCommand.split(Regex("\\s+")).toTypedArray())
                .redirectErrorStream(true)
                .start()
            val output = StringBuilder()
            var truncated = false
            val reader = Thread {
                try {
                    BufferedReader(InputStreamReader(process.inputStream)).use { stream ->
                        while (true) {
                            val line = stream.readLine() ?: break
                            synchronized(output) {
                                if (output.length < MAX_OUTPUT_CHARS) output.append(line).append('\n')
                                else truncated = true
                            }
                        }
                    }
                } catch (_: Exception) {
                    // Process termination may close the stream while it is being read.
                }
            }
            reader.name = "emew-command-output"
            reader.isDaemon = true
            reader.start()

            if (!process.waitFor(timeoutMillis, TimeUnit.MILLISECONDS)) {
                process.destroyForcibly()
                reader.join(500)
                return CommandResult("Command timed out after ${timeoutMillis} ms.", null, timedOut = true)
            }
            reader.join(1_000)
            val text = synchronized(output) { output.toString() }
            CommandResult(
                output = text + if (truncated) "\n[output truncated]" else "",
                exitCode = process.exitValue()
            )
        } catch (error: Exception) {
            CommandResult("Execution failed: ${error.message ?: error.javaClass.simpleName}", null)
        }
    }

    companion object {
        private const val MAX_OUTPUT_CHARS = 16_384
        val allowedCommands: List<String> get() = CommandPolicy.allowedCommands
    }
}
