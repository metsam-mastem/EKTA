pluginManagement {
    repositories { google(); mavenCentral(); gradlePluginPortal() }
}

// Apply security version constraints before any project or plugin classpath is resolved.
// This covers AGP-created lint/buildscript configurations as well as app configurations.
gradle.beforeProject {
    val securityPinnedModules = arrayOf(
        "com.google.guava:guava:33.7.2-android",
        "com.google.guava:failureaccess:1.0.3",
        "org.bouncycastle:bcprov-jdk18on:1.87",
        "org.bouncycastle:bcpkix-jdk18on:1.87",
        "org.bouncycastle:bcutil-jdk18on:1.87",
        "org.bitbucket.b_c:jose4j:0.9.6",
        "org.jdom:jdom2:2.0.6.1",
        "org.apache.commons:commons-lang3:3.22.0",
        "org.apache.httpcomponents:httpclient:4.5.13",
        "org.jetbrains.kotlin:kotlin-gradle-plugin:2.5.0"
    )
    buildscript.configurations.configureEach {
        resolutionStrategy.force(*securityPinnedModules)
    }
    configurations.configureEach {
        resolutionStrategy.force(*securityPinnedModules)
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories { google(); mavenCentral() }
}
rootProject.name = "EMEW"
include(":app")
