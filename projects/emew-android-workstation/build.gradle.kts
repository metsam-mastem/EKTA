plugins {
    id("com.android.application") version "9.5.3" apply false
    id("org.jetbrains.kotlin.plugin.compose") version "2.5.0" apply false
}
allprojects {
    dependencyLocking {
        lockAllConfigurations()
        lockMode = LockMode.STRICT
    }

    configurations.configureEach {
        resolutionStrategy.eachDependency {
            when {
                requested.group == "com.google.guava" && requested.name == "guava" ->
                    useVersion("33.7.2-android")
                requested.group == "com.google.guava" && requested.name == "failureaccess" ->
                    useVersion("1.0.3")
                requested.group == "org.bouncycastle" &&
                    requested.name in setOf("bcprov-jdk18on", "bcpkix-jdk18on", "bcutil-jdk18on") ->
                    useVersion("1.87")
                requested.group == "org.bitbucket.b_c" && requested.name == "jose4j" ->
                    useVersion("0.9.6")
                requested.group == "org.jdom" && requested.name == "jdom2" ->
                    useVersion("2.0.6.1")
                requested.group == "org.apache.commons" && requested.name == "commons-lang3" ->
                    useVersion("3.18.0")
                requested.group == "org.apache.httpcomponents" && requested.name == "httpclient" ->
                    useVersion("4.5.13")
                requested.group == "org.jetbrains.kotlin" ->
                    useVersion("2.5.0")
            }
        }
    }
}
