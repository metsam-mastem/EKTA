package org.ekta.emew.core

import android.app.ActivityManager
import android.content.Context
import android.os.Build

data class RuntimeSnapshot(
    val androidVersion: String,
    val apiLevel: Int,
    val supportedAbis: String,
    val cpuCores: Int,
    val maxHeapMb: Long,
    val totalMemoryMb: Long,
    val availableMemoryMb: Long
)

object RuntimeInspector {
    fun inspect(context: Context): RuntimeSnapshot {
        val memory = ActivityManager.MemoryInfo()
        val manager = context.getSystemService(Context.ACTIVITY_SERVICE) as ActivityManager
        manager.getMemoryInfo(memory)
        val runtime = Runtime.getRuntime()
        return RuntimeSnapshot(
            androidVersion = Build.VERSION.RELEASE,
            apiLevel = Build.VERSION.SDK_INT,
            supportedAbis = Build.SUPPORTED_ABIS.joinToString(", "),
            cpuCores = runtime.availableProcessors(),
            maxHeapMb = runtime.maxMemory() / MB,
            totalMemoryMb = memory.totalMem / MB,
            availableMemoryMb = memory.availMem / MB
        )
    }

    private const val MB = 1024L * 1024L
}
